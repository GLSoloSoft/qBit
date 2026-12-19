"""Scarica i plugin di ricerca (.py) dalla Wiki ufficiale dei plugin non ufficiali di qBittorrent.

Versione migliorata a partire dallo script base con `os`, `requests` e `BeautifulSoup`:
1. Risolve eventuali link relativi presenti nella pagina (`urljoin`).
2. Converte automaticamente i link GitHub `/blob/` in link diretti `raw.githubusercontent.com`
   (così scarica il vero codice Python e non la pagina web di GitHub).
3. Usa uno `User-Agent` per evitare blocchi banali da parte dei server.
4. Controlla che il file scaricato non sia una pagina HTML di errore mascherata da `.py`.
5. Evita nomi file non validi su Windows o sovrascritture tra plugin con lo stesso nome.
6. Scrive un riepilogo leggibile col Blocco Note in `report_download.txt`.
"""

from datetime import datetime
import os
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlparse, urlunparse

from bs4 import BeautifulSoup
import requests

# =============================================================================
# IMPOSTAZIONI PER IL TUO PC / AMBIENTE (MODIFICA QUI SE SERVE)
# Puoi aprire questo file col Blocco Note, cambiare i valori tra virgolette
# e salvare con Ctrl + S. Se ti va bene la cartella predefinita, non toccare nulla!
# =============================================================================

# 1) Pagina Wiki da cui leggere l'elenco dei plugin (di solito NON serve cambiarla)
WIKI_URL = "https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins"

# 2) Cartella sul tuo PC dove verranno salvati i file .py scaricati.
#    - Lasciando r"qBittorrent_Plugins_Scraped" verrà creata qui dentro.
#    - Se vuoi salvarli altrove (es. sul Desktop), metti il tuo percorso completo
#      lasciando la lettera r prima delle virgolette, ad esempio:
#      CARTELLA = r"C:\Users\TuoNomeUtente\Desktop\Plugin_qBit"
CARTELLA = r"qBittorrent_Plugins_Scraped"

# 3) File di testo dove salvare il riepilogo finale (scaricati, scartati, errori).
#    Esempio personalizzato: FILE_REPORT = r"C:\Users\TuoNomeUtente\Desktop\report_download.txt"
FILE_REPORT = r"report_download.txt"

# 4) Secondi massimi di attesa per ogni sito prima di passare al successivo.
#    Se hai una connessione internet lenta, puoi cambiarlo da 15 a 30.
TIMEOUT_SECONDI = 15

# 5) "Biglietto da visita" inviato ai siti web durante il download (non serve cambiarlo).
USER_AGENT = "qBittorrent-Plugin-Downloader/1.0 (+https://github.com/qbittorrent/search-plugins)"

# =============================================================================
# FINE IMPOSTAZIONI — NON SERVE MODIFICARE NULLA SOTTO QUESTA RIGA
# =============================================================================

_GITHUB_BLOB_OR_RAW_RE = re.compile(r"^/([^/]+)/([^/]+)/(?:blob|raw)/(.+)$")
_WINDOWS_INVALID_CHARS_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def converti_github_in_raw(url: str) -> str:
    """Se il link è una pagina GitHub `/blob/` o `/raw/`, lo trasforma nel link diretto al file."""
    parsed = urlparse(url)
    if parsed.netloc.lower() not in {"github.com", "www.github.com"}:
        return url

    match = _GITHUB_BLOB_OR_RAW_RE.match(parsed.path)
    if not match:
        return url

    owner, repo, resto = match.groups()
    return urlunparse(("https", "raw.githubusercontent.com", f"/{owner}/{repo}/{resto}", "", "", ""))


def risposta_e_html(response: requests.Response) -> bool:
    """Controlla se il server ha risposto con una pagina web HTML invece di uno script Python."""
    content_type = response.headers.get("Content-Type", "").lower()
    if "text/html" in content_type or "application/xhtml" in content_type:
        return True

    anteprima = response.text[:512].lstrip().lower()
    prefissi_html = ("<!doctype html", "<html", "<head", "<body", "<script", "<title")
    if anteprima.startswith(prefissi_html):
        return True

    if anteprima.startswith("<?xml") and "<html" in anteprima:
        return True

    marker_html = ("<!doctype html", "<html", "<head>", "<body")
    return any(marker in anteprima for marker in marker_html)


def nome_file_sicuro(url: str) -> str:
    """Estrae un nome file `.py` valido su Windows a partire dall'URL."""
    nome_grezzo = Path(unquote(urlparse(url).path)).name
    pulito = _WINDOWS_INVALID_CHARS_RE.sub("_", nome_grezzo).strip(" .")
    if not pulito:
        return "plugin.py"
    if not pulito.lower().endswith(".py"):
        pulito = f"{pulito}.py"
    radice = Path(pulito).stem.strip(" .")
    return f"{radice}.py" if radice else "plugin.py"


def percorso_senza_sovrascrivere(cartella: str, nome_file: str) -> str:
    """Se esiste già un file con lo stesso nome, aggiunge `_2`, `_3`, ecc."""
    candidato = os.path.join(cartella, nome_file)
    if not os.path.exists(candidato):
        return candidato

    radice, estensione = os.path.splitext(nome_file)
    estensione = estensione or ".py"
    contatore = 2
    while True:
        nuovo = os.path.join(cartella, f"{radice}_{contatore}{estensione}")
        if not os.path.exists(nuovo):
            return nuovo
        contatore += 1


def scrivi_report(
    percorso_report: str,
    sorgente: str,
    scaricati: list[tuple[str, str]],
    scartati_html: list[tuple[str, str]],
    errori: list[tuple[str, str]],
) -> None:
    """Salva `report_download.txt` con l'elenco chiaro di cosa è successo."""
    totale = len(scaricati) + len(scartati_html) + len(errori)
    data_ora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    righe = [
        "Report download plugin qBittorrent",
        "=" * 45,
        f"Data e ora: {data_ora}",
        f"Pagina Wiki: {sorgente}",
        f"Cartella salvataggio: {os.path.abspath(CARTELLA)}",
        "",
        "Riepilogo",
        "-" * 45,
        f"Link .py trovati: {totale}",
        f"Scaricati correttamente: {len(scaricati)}",
        f"Scartati (pagine HTML finte .py): {len(scartati_html)}",
        f"Errori di rete o link non più attivi: {len(errori)}",
        "",
        f"Plugin scaricati ({len(scaricati)})",
        "-" * 45,
    ]
    if scaricati:
        for file_salvato, url in scaricati:
            righe.append(f"- {file_salvato} <- {url}")
    else:
        righe.append("- Nessuno")

    righe.extend(["", f"Scartati perché HTML ({len(scartati_html)})", "-" * 45])
    if scartati_html:
        for url, motivo in scartati_html:
            righe.append(f"- {url} | {motivo}")
    else:
        righe.append("- Nessuno")

    righe.extend(["", f"Errori ({len(errori)})", "-" * 45])
    if errori:
        for url, motivo in errori:
            righe.append(f"- {url} | {motivo}")
    else:
        righe.append("- Nessuno")

    righe.append("")
    report_dir = os.path.dirname(os.path.abspath(percorso_report))
    if report_dir:
        os.makedirs(report_dir, exist_ok=True)
    with open(percorso_report, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(righe))


def scarica_plugin_wiki() -> None:
    """Legge la Wiki, trova i link `.py`, scarica quelli validi e crea il report."""
    # Crea la cartella di destinazione se non esiste già
    os.makedirs(CARTELLA, exist_ok=True)

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    print(f"Analisi della pagina Wiki in corso...\n({WIKI_URL})")

    # 1. Recupera l'HTML della pagina Wiki
    try:
        response = session.get(WIKI_URL, timeout=TIMEOUT_SECONDI)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"❌ Errore di connessione alla Wiki: {e}")
        scrivi_report(FILE_REPORT, WIKI_URL, [], [], [(WIKI_URL, f"Errore connessione Wiki: {e}")])
        return

    # 2. Analizza il DOM HTML della pagina
    soup = BeautifulSoup(response.text, "html.parser")
    tutti_i_link = soup.find_all("a", href=True)

    # 3. Filtra, normalizza e deduplica i link ai file .py (mantenendo l'ordine)
    link_python: list[str] = []
    gia_visti: set[str] = set()

    for tag in tutti_i_link:
        href = str(tag["href"]).strip()
        if not href or href.startswith("#"):
            continue

        # Risolve eventuali link relativi rispetto alla pagina Wiki
        url_completo = urljoin(WIKI_URL, href)
        if urlparse(url_completo).scheme.lower() not in {"http", "https"}:
            continue

        # Se è un link GitHub /blob/, lo converte nel link raw diretto al file .py
        url_download = converti_github_in_raw(url_completo)
        if not urlparse(url_download).path.lower().endswith(".py"):
            continue

        if url_download not in gia_visti:
            gia_visti.add(url_download)
            link_python.append(url_download)

    print(f"Trovati {len(link_python)} link .py nella Wiki. Avvio il download...\n")

    scaricati: list[tuple[str, str]] = []
    scartati_html: list[tuple[str, str]] = []
    errori: list[tuple[str, str]] = []

    # 4. Scarica i file uno per uno
    for url in link_python:
        nome_previsto = nome_file_sicuro(url)

        try:
            r = session.get(url, timeout=TIMEOUT_SECONDI, allow_redirects=True)
            r.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"❌ Errore con {nome_previsto}: {e}")
            errori.append((url, str(e)))
            continue

        if not r.content.strip():
            motivo = "File vuoto ricevuto dal server"
            print(f"❌ Errore con {nome_previsto}: {motivo}")
            errori.append((url, motivo))
            continue

        if risposta_e_html(r):
            tipo = r.headers.get("Content-Type", "sconosciuto")
            motivo = f"Pagina HTML mascherata da .py (Content-Type: {tipo})"
            print(f"⚠️ Scartato {nome_previsto}: {motivo}")
            scartati_html.append((url, motivo))
            continue

        nome_finale = nome_file_sicuro(r.url or url)
        percorso_completo = percorso_senza_sovrascrivere(CARTELLA, nome_finale)

        with open(percorso_completo, "wb") as file:
            file.write(r.content)

        nome_salvato = os.path.basename(percorso_completo)
        print(f"✅ {nome_salvato}")
        scaricati.append((percorso_completo, url))

    # 5. Scrive il report finale su file di testo
    scrivi_report(FILE_REPORT, WIKI_URL, scaricati, scartati_html, errori)

    print(
        f"\nOperazione completata! "
        f"Scaricati: {len(scaricati)} | Scartati (HTML): {len(scartati_html)} | Errori: {len(errori)}"
    )
    print(f"I file si trovano nella cartella: {os.path.abspath(CARTELLA)}")
    print(f"Riepilogo salvato in: {os.path.abspath(FILE_REPORT)}")


if __name__ == "__main__":
    scarica_plugin_wiki()

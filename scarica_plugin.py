"""Scarica i plugin di ricerca non ufficiali elencati nella Wiki di qBittorrent.

Lo script legge la pagina Wiki ufficiale dei plugin non ufficiali, estrae i
link che puntano a file `.py`, risolve eventuali URL relativi, converte i link
GitHub `/blob/` in URL raw (`raw.githubusercontent.com`), scarta le risposte
HTML mascherate da script Python, salva i file validi nella cartella
`qBittorrent_Plugins_Scraped/` e genera un riepilogo in `report_download.txt`.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlparse, urlunparse

from bs4 import BeautifulSoup
import requests

# =============================================================================
# IMPOSTAZIONI PER IL TUO AMBIENTE (MODIFICA QUI SE SERVE)
# Apri questo file col Blocco Note, modifica solo i valori qui sotto e salva.
# =============================================================================
# Indirizzo della pagina Wiki ufficiale da cui leggere i link ai plugin .py.
# Di solito NON serve cambiarlo.
WIKI_URL = "https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins"

# Cartella dove salvare i file .py scaricati.
# Esempio percorso personalizzato su Windows (lascia la lettera r prima delle virgolette):
# OUTPUT_DIR = Path(r"C:\Users\TuoNome\Desktop\Plugin_qBit")
OUTPUT_DIR = Path("qBittorrent_Plugins_Scraped")

# Nome (o percorso completo) del file di riepilogo che lo script crea alla fine.
REPORT_FILE = Path("report_download.txt")

# "Etichetta" con cui lo script si presenta ai siti web (di solito non serve cambiarla).
USER_AGENT = "qBittorrent-Plugin-Downloader/1.0 (+https://github.com/qbittorrent/search-plugins)"

# Secondi massimi di attesa per ogni sito prima di passare al successivo.
# Se hai una connessione lenta, puoi alzarlo a 30 o 40.
REQUEST_TIMEOUT = 20
# =============================================================================
# FINE IMPOSTAZIONI — NON SERVE MODIFICARE NULLA SOTTO QUESTA RIGA
# =============================================================================

_GITHUB_BLOB_OR_RAW_RE = re.compile(r"^/([^/]+)/([^/]+)/(?:blob|raw)/(.+)$")
_WINDOWS_INVALID_CHARS_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def convert_github_blob_to_raw(url: str) -> str:
    """Converte un link GitHub `/blob/` o `/raw/` nel corrispondente URL raw."""
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    if host not in {"github.com", "www.github.com"}:
        return url

    match = _GITHUB_BLOB_OR_RAW_RE.match(parsed.path)
    if not match:
        return url

    owner, repo, rest = match.groups()
    raw_path = f"/{owner}/{repo}/{rest}"
    return urlunparse(("https", "raw.githubusercontent.com", raw_path, "", "", ""))


def extract_plugin_urls(html: str, base_url: str) -> list[tuple[str, str]]:
    """Estrae e deduplica i link `.py` dalla pagina HTML della Wiki.

    Restituisce una lista di coppie `(url_originale, url_download)`.
    """
    soup = BeautifulSoup(html, "html.parser")
    seen_download_urls: set[str] = set()
    results: list[tuple[str, str]] = []

    for anchor in soup.find_all("a", href=True):
        href = str(anchor["href"]).strip()
        if not href or href.startswith("#"):
            continue

        resolved_url = urljoin(base_url, href)
        parsed_resolved = urlparse(resolved_url)
        if parsed_resolved.scheme.lower() not in {"http", "https"}:
            continue

        download_url = convert_github_blob_to_raw(resolved_url)
        parsed_download = urlparse(download_url)
        if not parsed_download.path.lower().endswith(".py"):
            continue

        if download_url in seen_download_urls:
            continue

        seen_download_urls.add(download_url)
        results.append((resolved_url, download_url))

    return results


def is_html_response(response: requests.Response, text_sample: str) -> bool:
    """Restituisce True se la risposta sembra HTML invece di codice Python."""
    content_type = response.headers.get("Content-Type", "").lower()
    if "text/html" in content_type or "application/xhtml" in content_type:
        return True

    sample = text_sample[:512].lstrip().lower()
    html_prefixes = (
        "<!doctype html",
        "<html",
        "<head",
        "<body",
        "<script",
        "<title",
    )
    if sample.startswith(html_prefixes):
        return True

    if sample.startswith("<?xml") and "<html" in sample:
        return True

    html_markers = ("<!doctype html", "<html", "<head>", "<body")
    return any(marker in sample for marker in html_markers)


def sanitize_filename(url: str) -> str:
    """Ricava un nome file `.py` sicuro per Windows dall'URL."""
    raw_name = Path(unquote(urlparse(url).path)).name
    cleaned = _WINDOWS_INVALID_CHARS_RE.sub("_", raw_name).strip(" .")

    if not cleaned:
        return "plugin.py"

    if not cleaned.lower().endswith(".py"):
        cleaned = f"{cleaned}.py"

    stem = Path(cleaned).stem.strip(" .")
    if not stem:
        return "plugin.py"

    return f"{stem}.py"


def get_unique_filepath(output_dir: Path, filename: str) -> Path:
    """Evita sovrascritture aggiungendo un suffisso numerico se il file esiste già."""
    candidate = output_dir / filename
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix or ".py"
    counter = 2
    while True:
        numbered = output_dir / f"{stem}_{counter}{suffix}"
        if not numbered.exists():
            return numbered
        counter += 1


def download_plugins(
    session: requests.Session,
    urls: list[tuple[str, str]],
    output_dir: Path,
) -> dict[str, list[dict[str, str]]]:
    """Scarica i plugin `.py` validi e cataloga scarti ed errori."""
    output_dir.mkdir(parents=True, exist_ok=True)
    results: dict[str, list[dict[str, str]]] = {
        "downloaded": [],
        "skipped_html": [],
        "errors": [],
    }

    for original_url, download_url in urls:
        try:
            response = session.get(
                download_url,
                timeout=REQUEST_TIMEOUT,
                allow_redirects=True,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            print(f"[ERRORE] {download_url} -> {exc}")
            results["errors"].append(
                {
                    "original_url": original_url,
                    "download_url": download_url,
                    "reason": str(exc),
                }
            )
            continue

        content = response.text
        if not content.strip():
            reason = "Risposta vuota"
            print(f"[ERRORE] {download_url} -> {reason}")
            results["errors"].append(
                {
                    "original_url": original_url,
                    "download_url": download_url,
                    "reason": reason,
                }
            )
            continue

        if is_html_response(response, content):
            content_type = response.headers.get("Content-Type", "sconosciuto")
            reason = f"Risposta HTML mascherata da .py (Content-Type: {content_type})"
            print(f"[SCARTATO] {download_url} -> {reason}")
            results["skipped_html"].append(
                {
                    "original_url": original_url,
                    "download_url": download_url,
                    "reason": reason,
                }
            )
            continue

        filename = sanitize_filename(response.url or download_url)
        target_path = get_unique_filepath(output_dir, filename)
        target_path.write_text(content, encoding="utf-8", newline="\n")

        print(f"[OK] Salvato: {target_path}")
        results["downloaded"].append(
            {
                "original_url": original_url,
                "download_url": download_url,
                "file": str(target_path),
            }
        )

    return results


def write_report(
    report_path: Path,
    source_url: str,
    results: dict[str, list[dict[str, str]]],
) -> None:
    """Scrive il report testuale finale del download."""
    downloaded = results["downloaded"]
    skipped_html = results["skipped_html"]
    errors = results["errors"]
    total_found = len(downloaded) + len(skipped_html) + len(errors)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "Report download plugin qBittorrent",
        "=" * 40,
        f"Data/ora: {timestamp}",
        f"Sorgente: {source_url}",
        "",
        "Riepilogo",
        "-" * 40,
        f"Link .py trovati: {total_found}",
        f"Scaricati correttamente: {len(downloaded)}",
        f"Scartati (HTML mascherato da .py): {len(skipped_html)}",
        f"Errori: {len(errors)}",
        "",
    ]

    lines.append(f"Plugin scaricati ({len(downloaded)})")
    lines.append("-" * 40)
    if downloaded:
        for item in downloaded:
            lines.append(f"- {item['file']} <- {item['download_url']}")
    else:
        lines.append("- Nessuno")

    lines.extend(["", f"Risposte scartate - HTML ({len(skipped_html)})", "-" * 40])
    if skipped_html:
        for item in skipped_html:
            lines.append(f"- {item['download_url']} | {item['reason']}")
    else:
        lines.append("- Nessuna")

    lines.extend(["", f"Errori ({len(errors)})", "-" * 40])
    if errors:
        for item in errors:
            lines.append(f"- {item['download_url']} | {item['reason']}")
    else:
        lines.append("- Nessuno")

    lines.append("")
    report_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> None:
    """Punto di ingresso principale dello script."""
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    print(f"Lettura della Wiki: {WIKI_URL}")
    try:
        wiki_response = session.get(WIKI_URL, timeout=REQUEST_TIMEOUT)
        wiki_response.raise_for_status()
    except requests.RequestException as exc:
        print(f"[ERRORE] Impossibile scaricare la Wiki: {exc}")
        write_report(
            REPORT_FILE,
            WIKI_URL,
            {
                "downloaded": [],
                "skipped_html": [],
                "errors": [
                    {
                        "original_url": WIKI_URL,
                        "download_url": WIKI_URL,
                        "reason": f"Errore lettura Wiki: {exc}",
                    }
                ],
            },
        )
        return

    plugin_urls = extract_plugin_urls(wiki_response.text, WIKI_URL)
    print(f"Link .py trovati nella pagina: {len(plugin_urls)}")

    results = download_plugins(session, plugin_urls, OUTPUT_DIR)
    write_report(REPORT_FILE, WIKI_URL, results)

    print(
        "Operazione completata: "
        f"{len(results['downloaded'])} scaricati, "
        f"{len(results['skipped_html'])} scartati (HTML), "
        f"{len(results['errors'])} errori."
    )
    print(f"Report salvato in: {REPORT_FILE}")


if __name__ == "__main__":
    main()

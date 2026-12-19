"""Ispeziona staticamente i file `.py` in `qBittorrent_Plugins_Scraped/`.

Lo script legge i file come semplice testo (e usa `ast.parse` per leggere gli
`import`) senza MAI importarli né eseguirli. Per ogni file `.py` mostra:
- dimensione (byte e KB),
- prime righe di anteprima,
- eventuali tag HTML sospetti,
- eventuali errori di sintassi Python,
- eventuali import di rete o di sistema da controllare a mano.
"""

from __future__ import annotations

import ast
from pathlib import Path
import re
import sys

# =============================================================================
# IMPOSTAZIONI PER IL TUO AMBIENTE (MODIFICA QUI SE SERVE)
# Apri questo file col Blocco Note, modifica solo i valori qui sotto e salva.
# =============================================================================
# Cartella che contiene i file .py da controllare.
# Se hai cambiato OUTPUT_DIR in scarica_plugin.py, metti qui lo STESSO percorso!
# Esempio Windows: DEFAULT_DIR = Path(r"C:\Users\TuoNome\Desktop\Plugin_qBit")
DEFAULT_DIR = Path("qBittorrent_Plugins_Scraped")

# Quante prime righe mostrare come anteprima per ogni file .py.
PREVIEW_LINES = 5

# Lunghezza massima (in caratteri) di ogni riga stampata nell'anteprima.
MAX_LINE_LEN = 120
# =============================================================================
# FINE IMPOSTAZIONI — NON SERVE MODIFICARE NULLA SOTTO QUESTA RIGA
# =============================================================================

NETWORK_MODULES = {
    "urllib",
    "urllib2",
    "urllib3",
    "requests",
    "httpx",
    "http",
    "socket",
    "ftplib",
    "smtplib",
    "ssl",
    "aiohttp",
    "websockets",
    "cloudscraper",
    "curl_cffi",
    "selenium",
    "playwright",
}

SYSTEM_MODULES = {
    "os",
    "sys",
    "subprocess",
    "shutil",
    "ctypes",
    "winreg",
    "platform",
    "importlib",
    "runpy",
    "tempfile",
    "signal",
    "multiprocessing",
    "pty",
}

_HTML_TAG_RE = re.compile(
    r"<!doctype\s+html|<html\b|<head\b|<body\b|<script\b|<title\b|<div\b|</html>",
    re.IGNORECASE,
)
_IMPORT_FALLBACK_RE = re.compile(
    r"^\s*(?:import|from)\s+([A-Za-z_][\w]*)",
    re.MULTILINE,
)


def find_html_tags(text: str) -> list[str]:
    """Restituisce i tag HTML evidenti trovati nel testo (deduplicati, lowercase)."""
    found: list[str] = []
    seen: set[str] = set()
    for match in _HTML_TAG_RE.finditer(text):
        tag = " ".join(match.group(0).lower().split())
        if tag not in seen:
            seen.add(tag)
            found.append(tag)
    return found


def extract_imports(text: str) -> tuple[set[str], bool]:
    """Estrae i moduli top-level importati dal codice senza eseguirlo.

    Restituisce `(moduli, sintassi_valida)`. Se `ast.parse` solleva
    `SyntaxError`, usa una regex di fallback e segnala `sintassi_valida=False`.
    """
    modules: set[str] = set()
    try:
        tree = ast.parse(text)
    except SyntaxError:
        for match in _IMPORT_FALLBACK_RE.finditer(text):
            modules.add(match.group(1))
        return modules, False

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name.split(".", 1)[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module.split(".", 1)[0])

    return modules, True


def inspect_file(path: Path) -> dict[str, object]:
    """Esegue un'ispezione esclusivamente statica di un singolo file `.py`."""
    size_bytes = path.stat().st_size
    content = path.read_text(encoding="utf-8", errors="replace")

    preview: list[str] = []
    for line in content.splitlines()[:PREVIEW_LINES]:
        trimmed = line if len(line) <= MAX_LINE_LEN else f"{line[:MAX_LINE_LEN - 3]}..."
        preview.append(trimmed)

    html_tags = find_html_tags(content)
    imports, syntax_ok = extract_imports(content)

    network_imports = sorted(imports & NETWORK_MODULES)
    system_imports = sorted(imports & SYSTEM_MODULES)

    return {
        "name": path.name,
        "path": path,
        "size_bytes": size_bytes,
        "preview": preview,
        "html_tags": html_tags,
        "syntax_ok": syntax_ok,
        "network_imports": network_imports,
        "system_imports": system_imports,
    }


def print_file_report(info: dict[str, object]) -> None:
    """Stampa in console il riepilogo leggibile di un file ispezionato."""
    size_bytes = int(info["size_bytes"])  # type: ignore[arg-type]
    size_kb = size_bytes / 1024
    preview = info["preview"]  # type: ignore[assignment]
    html_tags = info["html_tags"]  # type: ignore[assignment]
    syntax_ok = bool(info["syntax_ok"])
    network_imports = info["network_imports"]  # type: ignore[assignment]
    system_imports = info["system_imports"]  # type: ignore[assignment]

    print(f"=== {info['name']} ({size_bytes} B / {size_kb:.1f} KB) ===")
    print("Prime righe:")
    if preview:
        for idx, line in enumerate(preview, start=1):
            print(f"  {idx:>2}: {line}")
    else:
        print("  (file vuoto)")

    warnings: list[str] = []
    if not syntax_ok:
        warnings.append("Possibile errore di sintassi Python (controllo AST fallito)")
    if html_tags:
        warnings.append(f"Tag HTML trovati: {', '.join(html_tags)}")
    if network_imports:
        warnings.append(f"Import di rete: {', '.join(network_imports)}")
    if system_imports:
        warnings.append(f"Import di sistema: {', '.join(system_imports)}")

    if warnings:
        print("Segnalazioni da controllare a mano:")
        for warning in warnings:
            print(f"  - {warning}")
    else:
        print("Segnalazioni: nessuna.")
    print()


def main() -> None:
    """Punto di ingresso CLI."""
    target_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DIR
    if not target_dir.exists() or not target_dir.is_dir():
        print(
            f"Cartella non trovata: {target_dir}\n"
            "Esegui prima scarica_plugin.py oppure passa il percorso come argomento."
        )
        return

    py_files = sorted(p for p in target_dir.glob("*.py") if p.is_file())
    if not py_files:
        print(f"Nessun file .py trovato in: {target_dir}")
        return

    print(f"Ispezione statica di {len(py_files)} file .py in {target_dir}/")
    print("(Nessun file viene importato o eseguito.)\n")

    flagged_html = 0
    flagged_syntax = 0
    flagged_imports = 0

    for path in py_files:
        info = inspect_file(path)
        print_file_report(info)
        if info["html_tags"]:
            flagged_html += 1
        if not info["syntax_ok"]:
            flagged_syntax += 1
        if info["network_imports"] or info["system_imports"]:
            flagged_imports += 1

    print("-" * 50)
    print(
        f"Riepilogo: {len(py_files)} file analizzati | "
        f"{flagged_html} con tag HTML | "
        f"{flagged_syntax} con errori sintassi | "
        f"{flagged_imports} con import di rete/sistema."
    )


if __name__ == "__main__":
    main()

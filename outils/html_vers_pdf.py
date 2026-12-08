"""Convertit une fiche HTML (outils/modele_fiche.html) en PDF A4.

usage : python outils/html_vers_pdf.py "matieres/01 - Mathématiques/fiches/suites.html" [sortie.pdf]

1. Playwright (Chromium) : attend que KaTeX, Mermaid et les images soient rendus (window.__ficheReady).
2. Sinon, Chrome / Edge / Chromium en mode headless (--print-to-pdf).
Installer Playwright une fois par session : bash outils/installer_outils.sh
"""
import pathlib
import shutil
import subprocess
import sys

src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else src.with_suffix(".pdf")


def with_playwright():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(src.as_uri(), wait_until="load")
        try:
            page.wait_for_function("window.__ficheReady === true", timeout=30000)
        except Exception:
            print("attention : rendu incomplet (KaTeX/Mermaid non chargés ?)", file=sys.stderr)
        page.emulate_media(media="print")
        page.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True)
        browser.close()


def with_headless_browser():
    candidates = [
        shutil.which("chromium"), shutil.which("chromium-browser"), shutil.which("google-chrome"),
        shutil.which("chrome"), shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    exe = next((c for c in candidates if c and pathlib.Path(c).exists()), None)
    if not exe:
        raise SystemExit("Aucun navigateur trouvé : lancer bash outils/installer_outils.sh")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=15000", "--run-all-compositor-stages-before-draw",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True, timeout=120)


try:
    with_playwright()
except ImportError:
    with_headless_browser()

print(f"PDF : {out} ({out.stat().st_size // 1024} Ko)")

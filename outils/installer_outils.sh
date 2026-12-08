#!/usr/bin/env bash
# Outils pour générer les fiches PDF (à lancer une fois au début d'une session cloud si besoin).
set -e
python3 -m pip install --quiet matplotlib playwright
python3 -m playwright install --with-deps chromium
echo "OK : matplotlib + Playwright (Chromium) installés."

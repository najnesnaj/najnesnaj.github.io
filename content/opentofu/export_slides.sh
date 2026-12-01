#!/usr/bin/env bash
# Zet de presentatie om naar PDF en genummerde PNG's voor Kdenlive.
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p slides_png

LO_EXTRA=()
if ! command -v libreoffice >/dev/null 2>&1 && [ -x /tmp/opencode/tools/usr/bin/libreoffice ]; then
  # Fallback voor deze omgeving: LibreOffice/Poppler lokaal uitgepakt (geen root nodig).
  export PATH=/tmp/opencode/tools/usr/bin:$PATH
  export LD_LIBRARY_PATH=/tmp/opencode/tools/usr/lib/libreoffice/program:/tmp/opencode/tools/usr/lib/x86_64-linux-gnu:/tmp/opencode/tools/usr/lib:/tmp/opencode/tools/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}
  LO_EXTRA=(-env:UserInstallation=file:///tmp/opencode/lohome/final)
fi

libreoffice "${LO_EXTRA[@]}" --headless --convert-to pdf --outdir . management_demo_architectuur.pptx
pdftoppm -png -r 150 management_demo_architectuur.pdf slides_png/slide

echo "Klaar: slides_png/slide-1.png ... slide-6.png"

#!/usr/bin/env bash
# Renders report/report.html to report/EV_Market_Entry_Study.pdf with headless Chrome.
set -euo pipefail
cd "$(dirname "$0")/.."
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --print-to-pdf="$PWD/report/EV_Market_Entry_Study.pdf" "file://$PWD/report/report.html" 2>/dev/null
echo "wrote report/EV_Market_Entry_Study.pdf"

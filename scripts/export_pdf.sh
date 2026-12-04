#!/usr/bin/env bash
# Export the CV page to PDF using headless Chrome.
#
# The PDF is rendered from index.html itself, so it is pixel-identical to
# what a visitor sees and to what the browser's own Print action produces.
# Chrome's PDF writer omits the date/title header, so the output carries no
# browser chrome.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO/index.html"
OUT="$REPO/exports/Loh-Jyh-Yeong-CV.pdf"

CHROME="${CHROME:-}"
if [[ -z "$CHROME" ]]; then
  for candidate in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
  do
    if [[ -x "$candidate" ]]; then
      CHROME="$candidate"
      break
    fi
  done
fi

if [[ -z "$CHROME" ]]; then
  echo "Chrome not found. Set CHROME=/path/to/chrome or install it with:" >&2
  echo "  brew install --cask google-chrome" >&2
  exit 1
fi

if [[ ! -f "$SRC" ]]; then
  echo "Source not found: $SRC" >&2
  exit 1
fi

mkdir -p "$REPO/exports"

# Render to a temp file so a failed run never leaves a truncated PDF in place.
TMP_OUT="$(mktemp -d)/Loh-Jyh-Yeong-CV.pdf"
trap 'rm -rf "$(dirname "$TMP_OUT")"' EXIT

"$CHROME" \
  --headless=new \
  --disable-gpu \
  --no-pdf-header-footer \
  --print-to-pdf="$TMP_OUT" \
  "file://$SRC" 2>/dev/null

if [[ ! -s "$TMP_OUT" ]]; then
  echo "PDF generation failed: no output produced." >&2
  exit 1
fi

mv "$TMP_OUT" "$OUT"
echo "$OUT"

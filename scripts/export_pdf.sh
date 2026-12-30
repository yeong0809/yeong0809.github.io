#!/usr/bin/env bash
# Export the CV page to PDF using headless Chrome.
#
# The PDF is rendered from index.html itself, so it is pixel-identical to
# what a visitor sees and to what the browser's own Print action produces.
# Chrome's PDF writer omits the date/title header, so the output carries no
# browser chrome.
#
# Two variants come out of the same page:
#
#   exports/Loh-Jyh-Yeong-CV.pdf           public — no phone number
#   exports/private/Loh-Jyh-Yeong-CV.pdf   private — phone number spliced in
#
# The phone number is deliberately absent from the repository. It lives in
# scripts/.phone (gitignored) and is injected into a temporary copy of
# index.html that only the private render reads. exports/private/ is
# gitignored too, so the private PDF is never published by GitHub Pages.
#
# Usage: scripts/export_pdf.sh [all|public|private]
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO/index.html"
OUT="$REPO/exports/Loh-Jyh-Yeong-CV.pdf"
PRIVATE_OUT="$REPO/exports/private/Loh-Jyh-Yeong-CV.pdf"
PHONE_FILE="$REPO/scripts/.phone"
MODE="${1:-all}"

case "$MODE" in
  all|public|private) ;;
  *) echo "Usage: $0 [all|public|private]" >&2; exit 2 ;;
esac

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

TMP_DIR="$(mktemp -d)"
PRIVATE_PAGE=""
cleanup() {
  rm -rf "$TMP_DIR"
  [[ -n "$PRIVATE_PAGE" ]] && rm -f "$PRIVATE_PAGE"
}
trap cleanup EXIT

# Render to a temp file so a failed run never leaves a truncated PDF in place.
render() {
  local page="$1" out="$2"
  local tmp="$TMP_DIR/$(basename "$out")"
  mkdir -p "$(dirname "$out")"
  "$CHROME" \
    --headless=new \
    --disable-gpu \
    --no-pdf-header-footer \
    --print-to-pdf="$tmp" \
    "file://$page" 2>/dev/null
  if [[ ! -s "$tmp" ]]; then
    echo "PDF generation failed: $out" >&2
    exit 1
  fi
  mv "$tmp" "$out"
  echo "$out"
}

# Copy index.html and splice the phone row back into the contact list and the
# JSON-LD block. The copy lives in the repo root so relative asset paths and
# the stylesheet still resolve.
build_private_page() {
  local page="$1"
  cp "$SRC" "$page"
  python3 - "$page" "$PHONE_FILE" <<'PY'
import re
import sys

page, phone_file = sys.argv[1], sys.argv[2]
phone = open(phone_file, encoding="utf-8").read().strip()
digits = re.sub(r"\D", "", phone)
html = open(page, encoding="utf-8").read()

row = (
    '          <li>\n'
    '            <span class="contact-icon" aria-hidden="true">'
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6'
    'A19.79 19.79 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81'
    'a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45'
    'c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg></span>\n'
    f'            <a href="tel:+{digits}">{phone}</a>\n'
    '          </li>\n'
)

anchor = '<ul class="contact" aria-label="Contact information">\n'
if anchor not in html:
    sys.exit("contact list not found in index.html")
html = html.replace(anchor, anchor + row, 1)

email = '    "email": "mailto:yeong-0809@hotmail.com",\n'
if email not in html:
    sys.exit("JSON-LD email line not found in index.html")
html = html.replace(email, email + f'    "telephone": "+{digits}",\n', 1)

open(page, "w", encoding="utf-8").write(html)
PY
}

if [[ "$MODE" == "all" || "$MODE" == "public" ]]; then
  render "$SRC" "$OUT"
fi

if [[ "$MODE" == "all" || "$MODE" == "private" ]]; then
  if [[ ! -f "$PHONE_FILE" ]]; then
    echo "Skipping private export: $PHONE_FILE not found." >&2
  else
    PRIVATE_PAGE="$REPO/.cv-private-$$.html"
    build_private_page "$PRIVATE_PAGE"
    render "$PRIVATE_PAGE" "$PRIVATE_OUT"
  fi
fi

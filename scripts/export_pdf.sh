#!/usr/bin/env bash
# Export the generated DOCX to PDF headlessly with Spire.Doc.Free.
#
# Requires the x86_64 venv from scripts/setup_pdf_venv.sh (the Spire macOS
# wheel is a legacy universal build that pip will not install for arm64).
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
VENV="${CV_PDF_VENV:-/tmp/cv-pdf-venv}"
DOCX="$REPO/docx/Loh-Jyh-Yeong-CV.docx"

if [[ ! -f "$DOCX" ]]; then
  echo "DOCX not found: $DOCX" >&2
  echo "Run scripts/build_cv.py first." >&2
  exit 1
fi

if [[ ! -x "$VENV/bin/python" ]]; then
  echo "PDF venv not found at $VENV" >&2
  echo "Run scripts/setup_pdf_venv.sh once to create it." >&2
  exit 1
fi

# The venv interpreter is a fat binary; without arch -x86_64 it resolves to
# arm64 and Spire's x86_64 native library fails to load.
exec arch -x86_64 "$VENV/bin/python" "$REPO/scripts/export_pdf.py" "$@"

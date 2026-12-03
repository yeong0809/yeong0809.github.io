#!/usr/bin/env bash
# Create an x86_64 Python venv with Spire.Doc.Free for headless DOCX -> PDF.
#
# Why x86_64? Spire.Doc.Free only ships a macOS "universal" (i386/x86_64) wheel.
# pip's platform-tag logic accepts that tag for x86_64/i386/ppc but NOT arm64,
# so on Apple Silicon the install must run under Rosetta as an x86_64 process.
set -euo pipefail

VENV="${CV_PDF_VENV:-/tmp/cv-pdf-venv}"
PYTHON_BIN="${CV_PDF_PYTHON:-/usr/bin/python3}"

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "Python not found: $PYTHON_BIN" >&2
  exit 1
fi

# The venv interpreter is a fat binary: run directly it resolves to arm64 and
# pip then rejects the universal wheel. Always go through arch -x86_64.
arch -x86_64 /usr/bin/true 2>/dev/null || {
  echo "Rosetta 2 is required to run the x86_64 Spire wheel." >&2
  echo "Install it with: softwareupdate --install-rosetta --agree-to-license" >&2
  exit 1
}

if [[ ! -x "$VENV/bin/python" ]]; then
  echo "Creating x86_64 venv at $VENV"
  arch -x86_64 "$PYTHON_BIN" -m venv "$VENV"
fi

echo "Upgrading pip"
arch -x86_64 "$VENV/bin/python" -m pip install --quiet --upgrade pip

echo "Installing Spire.Doc.Free"
arch -x86_64 "$VENV/bin/python" -m pip install --quiet --upgrade Spire.Doc.Free

# Verify the interpreter really is x86_64 and the package imports.
arch -x86_64 "$VENV/bin/python" - <<'PY'
import platform
import sys

machine = platform.machine()
if machine != "x86_64":
    sys.exit(f"Expected an x86_64 interpreter, got {machine!r}")

from spire.doc import Document, FileFormat  # noqa: F401

print(f"OK: python {platform.python_version()} on {machine}, Spire.Doc.Free ready")
PY

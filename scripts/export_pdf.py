#!/usr/bin/env python3
"""Export the generated CV DOCX to PDF with Spire.Doc.Free.

Must run under an x86_64 interpreter (see scripts/setup_pdf_venv.sh): the
Spire.Doc.Free macOS wheel is a legacy "universal" build that pip refuses to
install for arm64.

The free tier silently truncates PDF output. `Document.GetPageCount()` reports
the true page count, so the produced PDF is compared against it and the script
fails loudly instead of shipping a short document.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

# Avoid the local ./docx directory shadowing the python-docx / docx packages.
REPO = Path(__file__).resolve().parents[1]
if str(REPO) in sys.path:
    sys.path.remove(str(REPO))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != str(REPO)]

DOCX = REPO / "docx" / "Loh-Jyh-Yeong-CV.docx"
OUT = REPO / "exports" / "Loh-Jyh-Yeong-CV.pdf"


def pdf_page_count(path: Path) -> int | None:
    """Page count of a PDF via poppler's pdfinfo, or None if unavailable."""
    if shutil.which("pdfinfo") is None:
        return None
    try:
        result = subprocess.run(
            ["pdfinfo", str(path)],
            capture_output=True,
            text=True,
            check=True,
        )
    except (subprocess.CalledProcessError, OSError):
        return None
    for line in result.stdout.splitlines():
        if line.lower().startswith("pages:"):
            return int(line.split(":", 1)[1].strip())
    return None


def convert() -> Path:
    try:
        from spire.doc import Document, FileFormat
    except ImportError:
        sys.exit(
            "Spire.Doc.Free is not installed.\n"
            "Run scripts/setup_pdf_venv.sh first, then invoke this script with\n"
            "the x86_64 interpreter:\n"
            "  arch -x86_64 /tmp/cv-pdf-venv/bin/python scripts/export_pdf.py"
        )

    if not DOCX.is_file():
        sys.exit(f"DOCX not found: {DOCX}\nRun scripts/build_cv.py first.")

    OUT.parent.mkdir(parents=True, exist_ok=True)

    # Render to a temporary file so a failed or truncated conversion never
    # clobbers the previously published PDF.
    tmp_out = OUT.with_name(f".{OUT.stem}.tmp{OUT.suffix}")

    doc = Document()
    doc.LoadFromFile(str(DOCX))
    try:
        expected_pages = doc.GetPageCount()
        doc.SaveToFile(str(tmp_out), FileFormat.PDF)
    finally:
        doc.Close()

    actual_pages = pdf_page_count(tmp_out)
    if actual_pages is not None and actual_pages < expected_pages:
        tmp_out.unlink(missing_ok=True)
        sys.exit(
            f"Spire.Doc.Free truncated the PDF: wrote {actual_pages} of "
            f"{expected_pages} pages.\n"
            "The free tier caps PDF output at roughly 4 pages. Shorten the CV, "
            "or switch to LibreOffice / ONLYOFFICE x2t for full-length output.\n"
            f"Existing {OUT.name} was left unchanged."
        )

    os.replace(tmp_out, OUT)
    return OUT


if __name__ == "__main__":
    path = convert()
    print(path)

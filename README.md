# yeong0809.github.io

Personal CV site for **Loh Jyh Yeong**, live at <https://yeong0809.github.io/>.

## What's included

- `index.html` — static CV page (responsive, accessible, print-first).
- `assets/css/cv.css` — styles, design tokens, and screen-matched A4 print rules.
- `assets/favicon.svg`, `assets/og-image.png` — favicon and social preview.
- `assets/og-image.svg` — editable source for the social preview.
- `docx/Loh-Jyh-Yeong-CV.docx` — downloadable Word CV, single column and table-free so it parses cleanly in applicant tracking systems (ATS).
- `exports/Loh-Jyh-Yeong-CV.pdf` — downloadable 2-page A4 PDF.
- `scripts/build_cv.py` — reproducible DOCX generator.
- `scripts/export_pdf.py` — converts the DOCX to PDF with Spire.Doc.Free, with a page-truncation guard.
- `scripts/setup_pdf_venv.sh` — creates the `x86_64` venv that Spire's wheel requires.
- `scripts/export_pdf.sh` — wrapper that runs the exporter in that venv.
- `info.md` — raw source notes used for the CV content.

## Edit content

Content is maintained in two places:

1. **Web CV**: edit `index.html`.
2. **DOCX source**: edit the data/constants in `scripts/build_cv.py`, then regenerate the DOCX.

Keep both in sync when editing.

## Build DOCX

```bash
# one-time
python3 -m venv /tmp/cv-venv
/tmp/cv-venv/bin/pip install python-docx

# build
/tmp/cv-venv/bin/python scripts/build_cv.py
```

Output: `docx/Loh-Jyh-Yeong-CV.docx`

The document is deliberately ATS-first: a single-column header (name, then
contacts) and no tables, so parsers read the name first and keep each skill
label attached to its values. Keep it that way when editing.

`build_cv.py` removes the repo root from `sys.path` itself, so it can be run from anywhere — including the repo root, despite the local `./docx` directory sharing a name with the `python-docx` package.

## Export PDF

The PDF is exported **from the DOCX** with [Spire.Doc.Free](https://pypi.org/project/Spire.Doc.Free/), a pure-Python library — no LibreOffice or Word install required.

Spire's macOS wheel is a legacy `universal` (i386/x86_64) build, which pip refuses to install for `arm64`. On Apple Silicon the converter therefore runs under Rosetta as an `x86_64` process, set up once:

```bash
/Users/loh/yeong0809.github.io/scripts/setup_pdf_venv.sh
```

This creates `/tmp/cv-pdf-venv` with Spire.Doc.Free and verifies it runs as `x86_64`. Then build the DOCX and export it:

```bash
/tmp/cv-venv/bin/python scripts/build_cv.py
scripts/export_pdf.sh
```

Output: `exports/Loh-Jyh-Yeong-CV.pdf`

Override the venv location with `CV_PDF_VENV=/path/to/venv`.

> **Free-tier limits.** Spire.Doc.Free allows 500 paragraphs and 25 tables, and caps PDF output at roughly **4 pages**. `export_pdf.py` compares the rendered page count against the document's true page count and exits non-zero rather than shipping a truncated PDF, leaving the previous `exports/Loh-Jyh-Yeong-CV.pdf` untouched. If the CV outgrows the cap, switch to LibreOffice or ONLYOFFICE.

The web page also includes a **Print / Save PDF** button for a browser-generated copy. That path uses the HTML print styles and is separate from the downloadable PDF.

## Preview locally

```bash
cd /Users/loh/yeong0809.github.io
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy

This repo is wired for GitHub Pages on the `main` branch.

```bash
cd /Users/loh/yeong0809.github.io
git add .
git commit -m "Update CV"
git push origin main
```

GitHub Pages serves `index.html` at <https://yeong0809.github.io/>.

## Quality checklist

- [x] Summary, metrics, and merged experience/projects content.
- [x] No placeholder text remains.
- [x] 2-page A4 PDF.
- [ ] Verify contact links, dates, and company names.
- [ ] Check mobile and print preview after any edit.
- [ ] Regenerate DOCX and PDF after content changes.

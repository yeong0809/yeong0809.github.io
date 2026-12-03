# yeong0809.github.io

Personal CV site for **Loh Jyh Yeong**, live at <https://yeong0809.github.io/>.

## What's included

- `index.html` — static CV page (responsive, accessible, print-first).
- `assets/css/cv.css` — styles, design tokens, and screen-matched A4 print rules.
- `assets/favicon.svg`, `assets/og-image.png` — favicon and social preview.
- `assets/og-image.svg` — editable source for the social preview.
- `docx/Loh-Jyh-Yeong-CV.docx` — downloadable Word CV with the same two-column header, green skills cards, and section rhythm as the web page.
- `exports/Loh-Jyh-Yeong-CV.pdf` — downloadable 2-page A4 PDF.
- `scripts/build_cv.py` — reproducible DOCX generator.
- `info.md` — raw source notes used for the CV content.

## Edit content

Content is maintained in two places:

1. **Web CV**: edit `index.html`.
2. **DOCX source**: edit the data/constants in `scripts/build_cv.py`, then regenerate the DOCX.

Keep both in sync when editing.

## Build DOCX

The local `./docx` directory shadows the `python-docx` package when running from the repo root. Build from outside the repo root:

```bash
# one-time
python3 -m venv /tmp/cv-venv
/tmp/cv-venv/bin/pip install python-docx

# build
cd /tmp
/tmp/cv-venv/bin/python /Users/loh/yeong0809.github.io/scripts/build_cv.py
```

Output: `docx/Loh-Jyh-Yeong-CV.docx`

## Export PDF

The PDF is exported from the HTML print layout for visual parity. With Google Chrome installed:

```bash
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf=/Users/loh/yeong0809.github.io/exports/Loh-Jyh-Yeong-CV.pdf \
  file:///Users/loh/yeong0809.github.io/index.html
```

The web page also includes a **Print / Save PDF** button. Print styles are tuned to produce **2 A4 pages**.

## Preview locally

```bash
cd /Users/loh/yeong0809.github.io
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy

This repo is already wired for GitHub Pages on the `master` branch.

```bash
cd /Users/loh/yeong0809.github.io
git add .
git commit -m "Redesign CV site"
git push origin master
```

GitHub Pages will serve `index.html` at <https://yeong0809.github.io/>.

## Quality checklist

- [x] Summary, metrics, and merged experience/projects content.
- [x] No placeholder text remains.
- [x] 2-page A4 PDF.
- [ ] Verify contact links, dates, and company names.
- [ ] Check mobile and print preview after any edit.
- [ ] Regenerate DOCX and PDF after content changes.

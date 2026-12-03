# AGENTS.md

Working notes for anyone (human or AI agent) maintaining this repo. The README
is the CV owner's cover letter; this file holds the engineering detail.

## What this repo is

A GitHub Pages site serving **Loh Jyh Yeong's** CV, plus the DOCX and PDF
artefacts generated from the same content.

Live at <https://yeong0809.github.io/>.

## File map

| Path | Purpose |
|---|---|
| `index.html` | The CV page. Single file, no build step, no JS framework. |
| `assets/css/cv.css` | All styles, design tokens, and print rules. |
| `assets/favicon.svg`, `assets/og-image.png` | Favicon and social preview. |
| `assets/og-image.svg` | Editable source for the social preview (1200×630). |
| `docx/Loh-Jyh-Yeong-CV.docx` | Generated Word CV. Do not hand-edit. |
| `exports/Loh-Jyh-Yeong-CV.pdf` | Generated PDF. Do not hand-edit. |
| `scripts/build_cv.py` | DOCX generator. **This is the DOCX source of truth.** |
| `scripts/export_pdf.py` | DOCX → PDF conversion plus truncation guard. |
| `scripts/setup_pdf_venv.sh` | Creates the `x86_64` venv Spire requires. |
| `scripts/export_pdf.sh` | Wrapper that runs the exporter through that venv. |
| `info.md` | Raw original notes the CV content was derived from. |

## Content lives in two places — keep them in sync

1. **Web CV** — edit `index.html`.
2. **DOCX** — edit the constants at the top of `scripts/build_cv.py`, then
   rebuild. Never edit the `.docx` directly; it is overwritten on every build.

Then regenerate the PDF so all three outputs match. A change is only complete
when `index.html`, the DOCX, and the PDF all say the same thing.

## Build and export

One-time setup, both venvs live in `/tmp` and are lost on reboot:

```bash
python3 -m venv /tmp/cv-venv && /tmp/cv-venv/bin/pip install python-docx
scripts/setup_pdf_venv.sh          # Spire, see "Rosetta" below
```

Every content change:

```bash
/tmp/cv-venv/bin/python scripts/build_cv.py   # writes docx/
scripts/export_pdf.sh                          # writes exports/
```

Commit the regenerated `docx/` and `exports/` alongside the source change.

## Constraints that must not regress

### 1. The DOCX must stay ATS-safe

The document is deliberately **single column with zero tables**. This is not a
styling preference; it was chosen after testing real extraction:

- A two-column header made PDF engines emit the phone and email **before** the
  candidate's name. Most parsers assume line 1 is the name.
- A multi-column skills table made engines emit all four labels first and all
  four values afterwards, detaching `AWS` from `Cloud / DevOps`.

Verify after any layout change:

```bash
/tmp/cv-venv/bin/python -c "
import docx2txt; t=docx2txt.process('docx/Loh-Jyh-Yeong-CV.docx')
print([l for l in t.splitlines() if l.strip()][0])"
```

The first non-empty line must be `Loh Jyh Yeong`. `python-docx`'s
`doc.paragraphs` **skips table contents entirely**, so do not use it to check
this — it will look like the skills section vanished.

### 2. Print CSS is scoped to `@media screen`

At A4 with 12 mm side margins the content box is 186 mm ≈ **703 px**, which is
*below* the 760 px breakpoint. Unscoped mobile rules therefore fired during
printing and collapsed the layout to stacked/2×2. Both breakpoints must keep
their `screen and` prefix, or `Print / Save PDF` diverges from the DOCX.

### 3. Spire runs under Rosetta

`Spire.Doc.Free` ships only `macosx_10_7_universal` (i386/x86_64). pip accepts
the `universal` tag for `x86_64`/`i386`/`ppc`/`intel` but **never `arm64`**, so
a normal install on Apple Silicon fails. The venv is created with
`arch -x86_64 /usr/bin/python3` and **every** invocation goes through
`arch -x86_64` — the venv interpreter is a fat binary that otherwise resolves
to arm64 and fails to load the native library.

### 4. The free tier truncates silently

Spire.Doc.Free caps PDF output at roughly **4 pages** (measured: a 5-page doc
renders as 4) and adds no watermark. `Document.GetPageCount()` reports the
*true* count, so `export_pdf.py` compares it against the rendered PDF and
exits non-zero on a short result. It renders to a temp file and only
`os.replace()`s on success, so a failed run leaves the previous PDF intact —
do not "simplify" that away.

Current CV is 2 pages, so there is headroom, but a large content addition will
trip the guard. That is intended: fail loudly rather than publish a truncated CV.

## Deploy

GitHub Pages, `main` branch, repo root. Push and it rebuilds automatically.

```bash
git add -A && git commit -m "..." && git push origin main
```

### Known state: Pages may still point at `master`

The branch was renamed `master` → `main`. If Pages is still configured for
`master`, the live site serves stale content and **the download links 404**.
Fix in Settings → Pages → Source, then Settings → General → Default branch,
and only then delete the old branch:

```bash
git push origin --delete master
```

Deleting `master` while Pages still points at it takes the site down.

### Tooling access quirk

`git push` authenticates over SSH as **`yeong0809`** (repo owner, write access),
but the `gh` CLI is logged in as **`Loh0809`**, which has **read-only** access.
So `git push` works while `gh api` write calls return 404. Settings changes
that need admin must be done in the browser or after `gh auth login` as the
owner.

## Content rules

- **Never invent metrics.** Every number in the CV was supplied by the owner.
  If a bullet needs a figure, ask — do not estimate.
- Dates, company names, and contact details are duplicated across
  `index.html` and `build_cv.py`; grep both when changing any of them.
- The CV targets ATS screening: standard section names, no images or icons in
  the DOCX, real hyperlinks (`tel:`, `mailto:`) in the PDF.

# AGENTS.md

Working notes for anyone (human or AI agent) maintaining this repo. The README
is the CV owner's cover letter; this file holds the engineering detail.

## What this repo is

A GitHub Pages site serving **Loh Jyh Yeong's** CV, plus a downloadable PDF
generated from that same page.

Live at <https://yeong0809.github.io/>.

There is no build step and no framework. `index.html` is the single source of
truth for the content.

## File map

| Path | Purpose |
|---|---|
| `index.html` | The CV page and **the content source of truth**. |
| `assets/css/cv.css` | All styles, design tokens, and print rules. |
| `assets/favicon.svg`, `assets/og-image.png` | Favicon and social preview. |
| `assets/og-image.svg` | Editable source for the social preview (1200×630). |
| `exports/Loh-Jyh-Yeong-CV.pdf` | Generated public PDF (no phone number). Do not hand-edit. |
| `scripts/export_pdf.sh` | Renders the public and private PDFs with headless Chrome. |
| `scripts/.phone` | The phone number, untracked. Required for the private export only. |
| `info.md` | Raw original notes the CV content was derived from. |

## Editing content

Edit `index.html`, then regenerate the PDF:

```bash
scripts/export_pdf.sh
```

Commit the regenerated `exports/` file alongside the source change. The page
and the PDF are the same document, so a change is only complete when both say
the same thing.

## The PDF is generated from the page

`scripts/export_pdf.sh` runs headless Chrome against `index.html` and writes
`exports/Loh-Jyh-Yeong-CV.pdf`. Consequences worth knowing:

- **The PDF is pixel-identical to the browser's own Print action**, because it
  is the same renderer on the same markup. There is no second layout to keep
  in sync.
- `--no-pdf-header-footer` suppresses Chrome's default date/title header, so
  the output carries no browser chrome.
- Chrome is the only dependency. Override the binary with `CHROME=/path/to/chrome`.
- The script renders to a temp file and only moves it into place on success,
  so a failed run never leaves a truncated PDF published.
- The **Print** button in the toolbar uses `window.print()`, which is the same
  output. Use it if a recruiter wants to print from the browser.

### Two exports: public and private

`scripts/export_pdf.sh` writes both variants from the same page:

- `exports/Loh-Jyh-Yeong-CV.pdf` — the tracked, publicly served copy. No phone.
- `exports/private/Loh-Jyh-Yeong-CV.pdf` — the copy to send after a recruiter
  makes contact. Carries the phone row and the JSON-LD `telephone`, spliced
  into a temporary copy of `index.html` at render time.

The phone number must never enter a tracked file. It lives in `scripts/.phone`
(one line, gitignored) and `exports/private/` is gitignored too, so neither
the number nor the private PDF can be pushed or served by GitHub Pages.
If `scripts/.phone` is missing the script still writes the public PDF and
skips the private one. `scripts/export_pdf.sh public` and `... private` render
just one variant. After editing content, check the public PDF carries no
number:

```bash
pdftotext exports/Loh-Jyh-Yeong-CV.pdf - | grep -F -f scripts/.phone -c   # must print 0
```

## Constraints that must not regress

### 1. ATS extraction order

The PDF's text layer is what an applicant tracking system reads, so the order
and the words matter more than the styling. Verify after any layout change:

```bash
pdftotext -raw exports/Loh-Jyh-Yeong-CV.pdf - | head -8
```

The first lines must be the name, then title, then location, then contacts —
recruiters' parsers assume the name leads. Use `-raw` to read the PDF's text
stream order: plain `pdftotext` applies a spatial heuristic that merges the
two-column masthead and reports contacts before the title even when the stream
is correct. Section headings must be real text
(not CSS pseudo-elements), and the skill labels must stay attached to their
values.

Three Chrome-specific traps, all hit before:

- **`position: absolute` on a pseudo-element reorders the text stream.**
  Chrome paints such elements in a later layer, so bullets appeared after the
  lines that followed them. The bullet square is drawn with
  `background-image` for this reason — do not switch it back to `::before`.
- **Letter-spacing splits words in the text layer** ("S U M M A RY",
  "LohJyhYeong"), which breaks ATS name detection. The screen design keeps
  it on `h1`/`h2`; print zeroes it. Keep that override.
- **Arial Unicode MS has no usable space glyph in Chrome's PDF writer**, which
  merges words. Stay on plain Arial — the web PDF never needs the DOCX
  engine's font substitution again.

### 2. Print CSS is scoped to `@media screen`

At A4 with 12 mm side margins the content box is 186 mm ≈ **703 px**, which is
*below* the 760 px breakpoint. Unscoped mobile rules therefore fired during
printing and collapsed the layout to a stacked, 2×2 grid. Both breakpoints must
keep their `screen and` prefix.

### 3. Page count must stay at 2

The PDF is 2 A4 pages. A third page is a bad signal for a CV of this length.
If content grows, tighten spacing rather than adding pages.

## Deploy

GitHub Pages, `main` branch, repo root. Push and it rebuilds automatically.

```bash
git add -A && git commit -m "..." && git push origin main
```

### Branch layout

GitHub Pages serves `main` (repo root); the default branch is `main` and the
old `master` branch has been deleted. If the live site ever goes stale or the
download link 404s, check Settings → Pages → Source first — it must be
`main` / `/`.

### Tooling access quirk

`git push` authenticates over SSH as **`yeong0809`** (repo owner, write access),
but the `gh` CLI is logged in as **`Loh0809`**, which has **read-only** access.
So `git push` works while `gh api` write calls return 404. Settings changes
that need admin must be done in the browser or after `gh auth login` as the
owner.

## Content rules

- **Never invent metrics.** Every number in the CV was supplied by the owner.
  If a bullet needs a figure, ask — do not estimate.
- Dates, company names, and contact details appear in both `index.html` and
  the JSON-LD block in its `<head>`; grep both when changing any of them.
- The CV targets ATS screening: standard section names, no images in the
  document body, real `tel:` and `mailto:` links.
- Owner-confirmed figures (do not change without asking): CIS apps = ~RM 500k
  combined monthly sales across 3 apps; GHL 1,000+ merchants via
  SDKs/plugins; CIS stress test = 1,000 requests/min; notifications = 10,000+
  pushes with >50% open rate and support response 2–3 days → hourly; GHL L3
  response/resolution/escalation weekly → daily; RoboWealth team 0–1 → 6 with
  3+ engineers mentored from junior to senior at 100–200 users and
  ~100 requests/min; RoboWealth releases are bi-weekly (weekly only for
  emergency fixes) at 99.9% annual uptime, with no planned-work MTTR claim;
  new engineers onboard in under a month; the stress test used flood.io against
  a 1,000 requests/min target (not a measured ceiling); the owner is the vendor
  passing VAPT, so no findings-count claim; Java used at GHL (native mobile
  SDK) and RoboWealth (Spring Boot APIs); Playwright/Detox/Jest used for
  testing (Playwright is omitted from the GHL entry because it was released in
  2020, after GHL ended).

#!/usr/bin/env python3
"""Build Loh Jyh Yeong CV as a styled, ATS-friendly DOCX.

Run with the project venv or any environment where python-docx is installed.
If run from the repo root, this script avoids the local ./docx directory
shadowing the python-docx package.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

# Avoid local ./docx directory shadowing python-docx package.
REPO = Path(__file__).resolve().parents[1]
if str(REPO) in sys.path:
    sys.path.remove(str(REPO))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != str(REPO)]

from docx import Document  # noqa: E402
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Cm, Pt, RGBColor  # noqa: E402

OUT = REPO / "docx" / "Loh-Jyh-Yeong-CV.docx"
SANS = "Arial"
INK = "11161A"
MUTED = "5B6570"
BODY = "242B31"
GREEN = "06B64E"
GREEN_TEXT = "046B2F"
TINT = "E9FAEF"
CHIP_BORDER = "CDEED9"
RULE = "DFE7E1"
ENTRY_RULE = "EDF1EE"
CARD = "FBFEFD"
CONTENT_CM = 17.0

NAME = "Loh Jyh Yeong"
ROLE = "Technology Lead"
LOCATION = "Kuala Lumpur, Malaysia"
CONTACTS = [
    ("[phone removed]", "tel:[phone removed]"),
    ("yeong-0809@hotmail.com", "mailto:yeong-0809@hotmail.com"),
    ("linkedin.com/in/jyhyeong", "https://my.linkedin.com/in/jyhyeong"),
    ("github.com/yeong0809", "https://github.com/yeong0809"),
]
SUMMARY = (
    "Technology Lead with 8+ years in fintech and payments. Leads a 6-person team at 99.9% annual uptime "
    "with weekly releases and sub-1-hour MTTR; delivered 1,000+ merchant integrations and 500k in monthly sales. "
    "Hands-on in React Native, Next.js, Laravel, Go, and AWS, with VAPT/ISO27001/OWASP and AI-assisted delivery."
)
SKILL_GROUPS = [
    ("Frontend / Mobile", "React Native, Next.js / React.js, TypeScript"),
    ("Backend", "Laravel, PHP, Go, Java, MySQL, Redis"),
    ("Cloud / DevOps", "AWS (ECS, ECR, EC2, S3, RDS), Docker, Git, Bash Script, GitHub Actions"),
    ("Quality / Observability", "Jest, Detox, Playwright, CloudWatch, Prometheus, Grafana"),
]
# (language, proficiency). Confirm wording with the CV owner before publishing.
LANGUAGES = [
    ("English", "Professional"),
    ("Malay", "Professional"),
    ("Mandarin", "Native"),
]
JOBS = [
    {
        "title": "Technology Lead",
        "org": "RoboWealth Sdn Bhd / AutoWealth Pvt Ltd",
        "location": "Tun Razak Exchange, Kuala Lumpur",
        "date": "Aug 2022 – Present",
        "bullets": [
            "Designed and documented technical architectures, including system diagrams and external integrations across agent-assisted platforms and bank systems (Wealth Management Module, Customer Information System, Notification Management Platform).",
            "Led a 6-person team across mobile, web, and backend, running architecture design reviews, mentoring junior engineers, and holding 99.9% annual uptime on a weekly Monday release cadence.",
            "Reviewed codebases to identify technical risks and enforce code quality and security standards through VAPT, aligned with ISO27001 and OWASP Top 10 practices.",
            "Developed client, agent, and staff-facing platforms using Next.js and TypeScript and built the mobile app from scratch in React Native, serving 100–200 users at ~100 requests/min across B2C and B2B; deployed web and backend on AWS (EC2, S3, RDS/MySQL, ElastiCache Redis) and on-premise bank servers with secure LDAP and legacy (EOL) support.",
            "Fine-tuned deployment and release cycles for web and mobile using Docker, Bash scripts, Amazon ECS/ECR, and GitHub Actions; implemented CI/CD to automate delivery and shorten release cycles.",
            "Instrumented the platform with CloudWatch, Prometheus, and Grafana for metrics, logs, and alerting, improving visibility into production health alongside Sentry error tracking.",
            "Sustained incident response of under 1 hour MTTR for planned work and same-day recovery for unplanned incidents; participated in disaster recovery planning and periodic recovery drills to maintain business continuity.",
            "Estimated development effort and evaluated emerging technologies; coordinated with external service providers to scope and manage outsourced delivery, aligning daily Agile stand-ups with product and business goals.",
            "Leveraged AI-assisted development tools (OpenAI Codex, Claude Code, Cursor) to accelerate development, refactoring, debugging, documentation, and code reviews, with GitHub orchestration to automate bug fixes and feature requests while maintaining quality through human validation.",
        ],
        "tech": "Next.js, TypeScript, React.js, React Native, Laravel, Go, Docker, MySQL, Redis, AWS (ECS, ECR, EC2, S3, RDS)",
    },
    {
        "title": "Mobile Developer",
        "org": "CIS IT Solutions Sdn Bhd",
        "location": "Bangsar South, Kuala Lumpur",
        "date": "Aug 2019 – Jul 2022",
        "bullets": [
            "Developed and maintained cross-platform mobile apps for iOS and Android using React Native, supporting around 100 users.",
            "Built and deployed 3 React Native e-commerce apps with tiered commissions, PWP, notifications, and local payment gateways, contributing to roughly 500k in monthly sales.",
            "Collaborated with cross-functional teams and integrated external APIs and third-party data sources to define, design, and deliver new features.",
            "Investigated user-reported issues via Play Store/App Store reviews, customer service emails, and Sentry logs, implementing long-term fixes and ensuring compliant App Store/Play Store releases.",
        ],
        "tech": "React Native, REST APIs, Firebase Notification, App Store / Play Store deployment tools",
    },
    {
        "title": "Intern / Mobile Analyst",
        "org": "GHL ePayments Sdn Bhd",
        "location": "Bandar Sri Damansara, Kuala Lumpur",
        "date": "Feb 2018 – Aug 2019",
        "bullets": [
            "Developed merchant-facing mobile front-ends using React Native and built functional prototypes to validate feasibility during technical scoping.",
            "Designed and implemented RESTful API endpoints in PHP for internal tools and external integrations.",
            "Developed custom SDKs/plugins (React Native, Cordova, Ionic) that exposed only necessary information, cutting merchant onboarding from months to days across 1,000+ merchants.",
            "Delivered Level 3 support with advanced troubleshooting and root cause analysis for critical issues.",
        ],
        "tech": "React Native, PHP, REST APIs, Git, Postman",
    },
]
EDUCATION = {
    "degree": "Bachelor Degree of Computer Science in Software Engineering with Honors",
    "school": "Universiti Malaysia Pahang, Pahang",
    "date": "2014 – 2018",
}


def set_font(run, name=SANS, size=10, color=INK, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)


def set_character_spacing(run, twips):
    rpr = run._element.get_or_add_rPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), str(twips))
    rpr.append(spacing)


def style_para(paragraph, before=0, after=0, line=1.15, align=None, keep=False, keep_next=False, font_pt=None):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    # Word's multiplier is relative to its own font metrics, which are taller
    # than Chrome's line-height. Convert to an exact point height so the DOCX
    # and the HTML render at the same vertical rhythm.
    if font_pt:
        pf.line_spacing = Pt(round(font_pt * line, 2))
    else:
        pf.line_spacing = line
    pf.keep_together = keep
    pf.keep_with_next = keep_next
    if align is not None:
        paragraph.alignment = align


def add_para(doc, text="", size=10, color=INK, bold=False, italic=False, before=0, after=0, line=1.15, align=None, keep=False, keep_next=False, exact=False):
    p = doc.add_paragraph()
    style_para(p, before=before, after=after, line=line, align=align, keep=keep,
               keep_next=keep_next, font_pt=(size if exact else None))
    if text:
        r = p.add_run(text)
        set_font(r, size=size, color=color, bold=bold, italic=italic)
    return p


def add_hyperlink(paragraph, text, url, size=9, color=MUTED, bold=False):
    part = paragraph.part
    rid = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    rfonts = OxmlElement("w:rFonts")
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), SANS)
    rpr.append(rfonts)
    if bold:
        rpr.append(OxmlElement("w:b"))
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rpr.append(sz)
    szcs = OxmlElement("w:szCs")
    szcs.set(qn("w:val"), str(int(size * 2)))
    rpr.append(szcs)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rpr.append(c)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def _get_pbdr(paragraph):
    """Reuse one w:pBdr per paragraph so multiple edges can coexist."""
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = ppr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        ppr.append(pbdr)
    return pbdr


def add_bottom_border(paragraph, color=GREEN, size=12, space=2):
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    _get_pbdr(paragraph).append(bottom)


def add_left_border(paragraph, color=GREEN, size=12, space=6):
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), str(size))
    left.set(qn("w:space"), str(space))
    left.set(qn("w:color"), color)
    _get_pbdr(paragraph).append(left)


def shade_para(paragraph, fill):
    """Tint a paragraph background. Pure presentation: no text is added,
    so ATS extraction order is unchanged."""
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def set_table_borders(table, color=RULE, size=4, **edges):
    """Set table borders. Pass e.g. top='nil', bottom=(GREEN, 12), insideV=(RULE, 4)."""
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    defaults = {"top": "nil", "left": "nil", "bottom": "nil", "right": "nil", "insideH": "nil", "insideV": "nil"}
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        value = edges.get(edge, defaults[edge])
        el = OxmlElement(f"w:{edge}")
        if value == "nil" or value is None:
            el.set(qn("w:val"), "nil")
        else:
            edge_color, edge_size = value if isinstance(value, tuple) else (color, size)
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), str(edge_size))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), edge_color)
        borders.append(el)
    tbl_pr.insert_element_before(
        borders,
        "w:shd",
        "w:tblLayout",
        "w:tblCellMar",
        "w:tblLook",
        "w:tblCaption",
        "w:tblDescription",
    )


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=0.0, start=0.0, bottom=0.0, end=0.0):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for tag, cm in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(int(round(cm * 567))))
        el.set(qn("w:type"), "dxa")
        tc_mar.append(el)
    tc_pr.append(tc_mar)


def set_col_widths(table, widths):
    table.autofit = False
    for idx, width in enumerate(widths):
        table.columns[idx].width = width
    for row in table.rows:
        for idx, width in enumerate(widths):
            row.cells[idx].width = width
            tc_pr = row.cells[idx]._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(int(round(width.cm * 567))))
            tc_w.set(qn("w:type"), "dxa")

    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.insert(0, tbl_w)
    tbl_w.set(qn("w:w"), str(int(round(sum(width.cm for width in widths) * 567))))
    tbl_w.set(qn("w:type"), "dxa")


def set_outline(paragraph, level):
    ppr = paragraph._p.get_or_add_pPr()
    out = OxmlElement("w:outlineLvl")
    out.set(qn("w:val"), str(level))
    ppr.append(out)


def cell_para(cell, first=False, before=0, after=0, line=1.1, align=None):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    style_para(p, before=before, after=after, line=line, align=align)
    return p


def heading(doc, text, before=11, after=5):
    p = add_para(doc, before=before, after=after, line=1.0, keep_next=True)
    label = p.add_run(text)
    set_font(label, size=11, color=GREEN_TEXT, bold=True)
    set_character_spacing(label, 20)
    add_bottom_border(p, color=GREEN, size=8, space=4)
    set_outline(p, 1)
    return p


def bullet(doc, text):
    # No marker run: the web uses a CSS square, which is invisible to text
    # extraction. Keeping the DOCX text-only makes all formats extract
    # identically; a hanging indent preserves the visual bullet structure.
    p = doc.add_paragraph()
    style_para(p, before=0, after=0, line=1.18, font_pt=9.6)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.42)
    pf.first_line_indent = Cm(-0.32)
    set_font(p.add_run(text), size=9.6, color=BODY)
    return p


def build_header(doc):
    """Single-column header: name first, then role, location, contacts.

    Everything is in body paragraphs rather than a table so parsers read it
    in a predictable order (name, then contacts).
    """
    p = add_para(doc, before=0, after=0, line=1.0, exact=True, size=25)
    set_font(p.add_run(NAME), size=25, color=INK, bold=True)
    set_character_spacing(p.runs[0], 12)

    p = add_para(doc, before=3, after=0, line=1.0, exact=True, size=12.5)
    set_font(p.add_run(ROLE), size=12.5, color=GREEN_TEXT, bold=True)

    p = add_para(doc, before=3, after=0, line=1.0, exact=True, size=9.4)
    set_font(p.add_run(LOCATION), size=9.4, color=MUTED)

    p = add_para(doc, before=2, after=4, line=1.0)
    for i, (text, url) in enumerate(CONTACTS):
        if i:
            set_font(p.add_run("  |  "), size=9, color=MUTED)
        add_hyperlink(p, text, url, size=9, color=MUTED)

    add_bottom_border(p, color=GREEN, size=12, space=4)
    return p


def build_skills(doc):
    """One 'Label: values' paragraph per group.

    Paragraphs rather than a table: a multi-column table makes PDF engines
    emit every label first and every value after, detaching labels from
    their skills.
    """
    for idx, (label, items) in enumerate(SKILL_GROUPS):
        p = add_para(doc, before=(1 if idx == 0 else 0), after=0, line=1.15, exact=True, size=9.4)
        run = p.add_run(f"{label}: ")
        set_font(run, size=9.2, color=GREEN_TEXT, bold=True)
        set_font(p.add_run(items), size=9.4, color=BODY)
        shade_para(p, CARD)
        add_bottom_border(p, color=RULE, size=4, space=3)

    langs = "  |  ".join(f"{lang} ({level})" for lang, level in LANGUAGES)
    p = add_para(doc, before=1, after=0, line=1.15, exact=True, size=9.4)
    set_font(p.add_run("Languages: "), size=9.2, color=GREEN_TEXT, bold=True)
    set_font(p.add_run(langs), size=9.4, color=BODY)
    shade_para(p, CARD)
    add_bottom_border(p, color=RULE, size=4, space=3)
    return doc


def add_job(doc, job):
    title_p = add_para(doc, before=4, after=0, line=1.0, keep_next=True, exact=True, size=11.2)
    set_font(title_p.add_run(job["title"]), size=11.2, color=INK, bold=True)
    add_left_border(title_p, color=GREEN, size=10, space=5)
    title_p.paragraph_format.left_indent = Cm(0.2)

    org_p = add_para(doc, before=1, after=0, line=1.0, keep_next=True, exact=True, size=9.8)
    set_font(org_p.add_run(job["org"]), size=9.8, color=GREEN_TEXT, bold=True)

    loc_p = add_para(doc, before=0, after=0, line=1.0, keep_next=True, exact=True, size=8.8)
    set_font(loc_p.add_run(job["location"]), size=8.8, color=MUTED)

    # Date on its own line after the location, matching the web page's DOM order.
    date_p = add_para(doc, before=0, after=0, line=1.0, keep_next=True, exact=True, size=9)
    set_font(date_p.add_run(job["date"]), size=9, color=MUTED)

    for b in job["bullets"]:
        bullet(doc, b)

    tech_p = add_para(doc, before=3, after=3, line=1.0, exact=True, size=8.6)
    set_font(tech_p.add_run("Tech Stack: "), size=8.6, color=GREEN_TEXT, bold=True)
    set_font(tech_p.add_run(job["tech"]), size=8.6, color=MUTED)
    add_bottom_border(tech_p, color=ENTRY_RULE, size=4, space=5)
    return tech_p


def build(out: Path | None = None):
    """Build the CV as a single-column, table-free document that parses
    cleanly in applicant tracking systems."""
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = SANS
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor.from_string(INK)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), SANS)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.15

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.55)
    sec.bottom_margin = Cm(1.55)
    sec.left_margin = Cm(1.8)
    sec.right_margin = Cm(1.8)

    build_header(doc)

    heading(doc, "Summary", before=6, after=3)
    summary_p = add_para(doc, SUMMARY, size=9.6, color=BODY, before=0, after=2, line=1.3, exact=True)
    shade_para(summary_p, CARD)
    add_left_border(summary_p, color=GREEN, size=14, space=6)
    summary_p.paragraph_format.left_indent = Cm(0.25)

    heading(doc, "Skills", before=6, after=3)
    build_skills(doc)

    heading(doc, "Experience", before=6, after=2)
    for job in JOBS:
        add_job(doc, job)

    heading(doc, "Education", before=6, after=2)
    edu_p = add_para(doc, before=0, after=0, line=1.0, keep_next=True, exact=True, size=10)
    set_font(edu_p.add_run(EDUCATION["degree"]), size=10, color=INK, bold=True)
    school_p = add_para(doc, before=0, after=0, line=1.0, keep_next=True, exact=True, size=9.2)
    set_font(school_p.add_run(EDUCATION["school"]), size=9.2, color=MUTED)
    edu_date_p = add_para(doc, before=0, after=0, line=1.0, exact=True, size=9)
    set_font(edu_date_p.add_run(EDUCATION["date"]), size=9, color=MUTED)

    doc.core_properties.title = f"{NAME} — CV"
    doc.core_properties.author = NAME
    doc.core_properties.subject = "Curriculum Vitae"
    doc.core_properties.keywords = "Technology Lead, React Native, Next.js, Laravel, Go, AWS"
    target = out or OUT
    target.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(target))
    return target


if __name__ == "__main__":
    print(build())

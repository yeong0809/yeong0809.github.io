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
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Cm, Pt, RGBColor  # noqa: E402

OUT = REPO / "docx" / "Loh-Jyh-Yeong-CV.docx"
SANS = "Arial"
INK = "11161A"
MUTED = "5B6570"
GREEN = "06B64E"
GREEN_TEXT = "046B2F"
TINT = "E9FAEF"
CHIP_BORDER = "CDEED9"
RULE = "DCE6DF"
CONTENT_CM = 17.0

NAME = "Loh Jyh Yeong"
ROLE = "Technology Lead"
CONTACTS = [
    ("[phone removed]", "tel:[phone removed]"),
    ("yeong-0809@hotmail.com", "mailto:yeong-0809@hotmail.com"),
    ("linkedin.com/in/jyhyeong", "https://my.linkedin.com/in/jyhyeong"),
    ("github.com/yeong0809", "https://github.com/yeong0809"),
]
SUMMARY = (
    "Technology Lead with 8+ years delivering web and mobile products across fintech and payments. "
    "Hands-on in React Native, Next.js/React, Laravel, Go, and AWS, with strengths in architecture, secure delivery, "
    "CI/CD, and mentoring; experienced in VAPT/ISO27001/OWASP practices and AI-assisted delivery workflows."
)
SKILL_GROUPS = [
    ("Frontend / Mobile", "React Native, Next.js / React.js"),
    ("Backend", "Laravel, PHP, Go, SQL, Java"),
    ("Cloud / DevOps", "AWS Services, Git, Bash Script"),
    ("Testing / Quality", "Jest, Detox"),
]
JOBS = [
    {
        "title": "Technology Lead",
        "org": "RoboWealth Sdn Bhd / AutoWealth Pvt Ltd",
        "location": "Tun Razak Exchange, Kuala Lumpur",
        "date": "Aug 2022 — Present",
        "bullets": [
            "Designed and documented technical architectures, including system diagrams and external integrations across agent-assisted platforms and bank systems (Wealth Management Module, Customer Information System, Notification Management Platform).",
            "Led engineering best practices and architecture design reviews for a 6-person team across mobile, web, and backend, ensuring scalable and maintainable solutions.",
            "Reviewed codebases to enforce code quality and security standards through VAPT, aligned with ISO27001 and OWASP Top 10 practices.",
            "Fine-tuned deployment and release cycles for web and mobile using Bash scripts, Amazon ECS/ECR, and GitHub Actions; implemented CI/CD and interim fixes to maintain business continuity during production issues.",
            "Leveraged AI-assisted development tools (OpenAI Codex, Claude Code, Cursor) to accelerate development, refactoring, debugging, documentation, and code reviews, with GitHub orchestration to automate bug fixes and feature requests while maintaining quality through human validation.",
            "Developed client, agent, and staff-facing platforms using Next.js and built the mobile app from scratch in React Native, improving UX and workflow across B2C and B2B; deployed web and backend on AWS and on-premise bank servers with secure LDAP and legacy (EOL) support.",
        ],
        "tech": "Next.js, React.js, React Native, Laravel, Go, AWS (EC2, S3, RDS, etc.)",
    },
    {
        "title": "Mobile Developer",
        "org": "CIS IT Solutions Sdn Bhd",
        "location": "Bangsar South, Kuala Lumpur",
        "date": "Aug 2019 — Jul 2022",
        "bullets": [
            "Developed and maintained cross-platform mobile apps for iOS and Android using React Native, supporting 100–200 users.",
            "Built and deployed 3 React Native e-commerce apps with tiered commissions, PWP, notifications, and local payment gateways, contributing to roughly 500k increase in monthly sales.",
            "Collaborated with cross-functional teams and integrated external APIs and third-party data sources to define, design, and deliver new features.",
            "Investigated user-reported issues via Play Store/App Store reviews, customer service emails, and Sentry logs, implementing long-term fixes and ensuring compliant App Store/Play Store releases.",
        ],
        "tech": "React Native, REST APIs, Firebase Notification, App Store / Play Store deployment tools",
    },
    {
        "title": "Intern / Mobile Analyst",
        "org": "GHL ePayments Sdn Bhd",
        "location": "Bandar Sri Damansara, Kuala Lumpur",
        "date": "Feb 2018 — Aug 2019",
        "bullets": [
            "Developed merchant-facing mobile front-ends using React Native and built functional prototypes to validate feasibility during technical scoping.",
            "Designed and implemented RESTful API endpoints in PHP for internal tools and external integrations.",
            "Developed custom SDKs/plugins (React Native, Cordova, Ionic) that exposed only necessary information, reducing merchant onboarding complexity and improving developer efficiency.",
            "Delivered Level 3 support with advanced troubleshooting and root cause analysis for critical issues.",
        ],
        "tech": "React Native, PHP, REST APIs, Git, Postman",
    },
]
EDUCATION = {
    "degree": "Bachelor Degree of Computer Science in Software Engineering with Honors",
    "school": "Universiti Malaysia Pahang, Pahang",
    "date": "2014 — 2018",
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


def style_para(paragraph, before=0, after=0, line=1.15, align=None, keep=False, keep_next=False):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.keep_together = keep
    pf.keep_with_next = keep_next
    if align is not None:
        paragraph.alignment = align


def add_para(doc, text="", size=10, color=INK, bold=False, italic=False, before=0, after=0, line=1.15, align=None, keep=False, keep_next=False):
    p = doc.add_paragraph()
    style_para(p, before=before, after=after, line=line, align=align, keep=keep, keep_next=keep_next)
    if text:
        r = p.add_run(text)
        set_font(r, size=size, color=color, bold=bold, italic=italic)
    return p


def add_hyperlink(paragraph, text, url, size=9.5, color=MUTED):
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
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rpr.append(sz)
    szcs = OxmlElement("w:szCs"); szcs.set(qn("w:val"), str(int(size * 2))); rpr.append(szcs)
    c = OxmlElement("w:color"); c.set(qn("w:val"), color); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_bottom_border(paragraph, color=GREEN, size=12, space=2):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    ppr.append(pbdr)


def set_outline(paragraph, level):
    ppr = paragraph._p.get_or_add_pPr()
    out = OxmlElement("w:outlineLvl")
    out.set(qn("w:val"), str(level))
    ppr.append(out)


def heading(doc, text):
    p = add_para(doc, before=10, after=4, line=1.15, keep_next=True)
    marker = p.add_run("■  ")
    set_font(marker, size=8.5, color=GREEN, bold=True)
    label = p.add_run(text.upper())
    set_font(label, size=9.5, color=GREEN_TEXT, bold=True)
    rpr = label._element.get_or_add_rPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), "30")
    rpr.append(spacing)
    add_bottom_border(p, color=RULE, size=6, space=4)
    set_outline(p, 1)
    return p


def bullet(doc, text):
    p = doc.add_paragraph()
    style_para(p, before=0, after=2, line=1.2)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.42)
    pf.first_line_indent = Cm(-0.32)
    marker = p.add_run("▪  ")
    set_font(marker, size=8.5, color=GREEN)
    body = p.add_run(text)
    set_font(body, size=9.5, color="242B31")
    return p


def add_skill_row(doc):
    p = add_para(doc, before=0, after=2, line=1.25)
    for i, (label, items) in enumerate(SKILL_GROUPS):
        lab = p.add_run(f"{label}: ")
        set_font(lab, size=9.3, color=GREEN_TEXT, bold=True)
        val = p.add_run(items)
        set_font(val, size=9.3, color="242B31")
        if i < len(SKILL_GROUPS) - 1:
            sep = p.add_run("  •  ")
            set_font(sep, size=9.3, color=MUTED)


def build():
    doc = Document()
    normal = doc.styles["Normal"]
    set_font(normal.font._element.rPr and normal.font, size=10, color=INK) if False else None
    normal.font.name = SANS
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor.from_string(INK)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts"); rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), SANS)

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.5)
    sec.bottom_margin = Cm(1.5)
    sec.left_margin = Cm(1.8)
    sec.right_margin = Cm(1.8)

    name_p = add_para(doc, before=0, after=0, line=1.0)
    set_font(name_p.add_run(NAME), size=25, color=INK, bold=True)
    role_p = add_para(doc, before=4, after=2, line=1.1)
    set_font(role_p.add_run(ROLE), size=13, color=GREEN_TEXT, bold=True)

    contact_p = add_para(doc, before=0, after=8, line=1.2)
    for i, (text, url) in enumerate(CONTACTS):
        if i:
            sep = contact_p.add_run("  •  ")
            set_font(sep, size=9, color=GREEN, bold=True)
        add_hyperlink(contact_p, text, url, size=9, color=MUTED)
    add_bottom_border(contact_p, color=GREEN, size=12, space=6)

    heading(doc, "Summary")
    add_para(doc, SUMMARY, size=9.5, color="242B31", before=0, after=2, line=1.25)

    heading(doc, "Skills")
    add_skill_row(doc)

    heading(doc, "Experience")
    for job in JOBS:
        title_p = add_para(doc, before=8, after=0, line=1.15, keep_next=True)
        title_p.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_CM), WD_TAB_ALIGNMENT.RIGHT)
        set_font(title_p.add_run(job["title"]), size=11, color=INK, bold=True)
        date_run = title_p.add_run("\t" + job["date"])
        set_font(date_run, size=9, color=MUTED)
        org_p = add_para(doc, before=1, after=0, line=1.15, keep_next=True)
        set_font(org_p.add_run(job["org"]), size=9.8, color=GREEN_TEXT, bold=True)
        loc_p = add_para(doc, before=0, after=3, line=1.15, keep_next=True)
        set_font(loc_p.add_run(job["location"]), size=9, color=MUTED)
        for b in job["bullets"]:
            bullet(doc, b)
        tech_p = add_para(doc, before=3, after=0, line=1.15)
        set_font(tech_p.add_run("Tech Stack: "), size=8.8, color=GREEN_TEXT, bold=True)
        set_font(tech_p.add_run(job["tech"]), size=8.8, color=MUTED)


    heading(doc, "Education")
    edu_p = add_para(doc, before=0, after=1, line=1.15)
    set_font(edu_p.add_run(EDUCATION["degree"]), size=10, color=INK, bold=True)
    school_p = add_para(doc, before=0, after=1, line=1.15)
    set_font(school_p.add_run(EDUCATION["school"]), size=9.3, color=MUTED)
    date_p = add_para(doc, before=0, after=0, line=1.15)
    set_font(date_p.add_run(EDUCATION["date"]), size=9, color=MUTED)

    doc.core_properties.title = f"{NAME} — CV"
    doc.core_properties.author = NAME
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    return OUT


if __name__ == "__main__":
    path = build()
    print(path)
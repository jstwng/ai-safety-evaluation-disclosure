from __future__ import annotations

import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image, ListFlowable, ListItem, PageBreak, Paragraph, SimpleDocTemplate, Spacer
)
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT

def ascii_text(s: str) -> str:
    return (s.replace("–", "-").replace("—", "-").replace("−", "-")
             .replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
             .replace("…", "..."))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="PaperTitle", parent=styles["Title"], fontName="Times-Bold", fontSize=16, leading=22, alignment=TA_CENTER, textColor=colors.black, spaceAfter=18))
styles.add(ParagraphStyle(name="PaperMeta", parent=styles["Normal"], fontName="Times-Roman", fontSize=11, leading=22, alignment=TA_CENTER, spaceAfter=0))
styles.add(ParagraphStyle(name="BodyDouble", parent=styles["BodyText"], fontName="Times-Roman", fontSize=11, leading=21, alignment=TA_LEFT, spaceAfter=10, firstLineIndent=0))
styles.add(ParagraphStyle(name="Heading1APA", parent=styles["Heading1"], fontName="Times-Bold", fontSize=12, leading=20, alignment=TA_CENTER, textColor=colors.black, spaceBefore=18, spaceAfter=10, keepWithNext=True))
styles.add(ParagraphStyle(name="Heading2APA", parent=styles["Heading2"], fontName="Times-Bold", fontSize=11, leading=20, alignment=TA_LEFT, textColor=colors.black, spaceBefore=14, spaceAfter=6, keepWithNext=True))
styles.add(ParagraphStyle(name="Heading3APA", parent=styles["Heading3"], fontName="Times-BoldItalic", fontSize=11, leading=20, alignment=TA_LEFT, textColor=colors.black, spaceBefore=10, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name="ListDouble", parent=styles["BodyText"], fontName="Times-Roman", fontSize=11, leading=20, alignment=TA_LEFT, spaceAfter=4))
styles.add(ParagraphStyle(name="Caption", parent=styles["Normal"], fontName="Times-Italic", fontSize=9, leading=12, alignment=TA_LEFT, spaceBefore=4, spaceAfter=12))

def inline_markup(text: str) -> str:
    text = ascii_text(text)
    out = []
    pos = 0
    token = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*")
    for m in token.finditer(text):
        out.append(escape(text[pos:m.start()]))
        if m.group(1):
            label, url = escape(m.group(1)), escape(m.group(2))
            out.append(f'<link href="{url}" color="#174f78">{label}</link>')
        elif m.group(3):
            out.append(f"<b>{escape(m.group(3))}</b>")
        else:
            out.append(f"<i>{escape(m.group(4))}</i>")
        pos = m.end()
    out.append(escape(text[pos:]))
    return "".join(out)

def add_page_num(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 9)
    canvas.drawRightString(letter[0] - .9*inch, .55*inch, str(doc.page))
    canvas.restoreState()

def build_pdf(md_path: Path, pdf_path: Path, title_page=False):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    story = []
    if title_page:
        title = next((l[2:].strip() for l in lines if l.startswith("# ")), md_path.stem.replace("-", " ").title())
        story.extend([Spacer(1, 1.35*inch), Paragraph(inline_markup(title), styles["PaperTitle"])])
        for meta in ["A comparative study of 27 selected model releases, 2023-2026", "Mateo Solis and Justin Wang", "POLISCI 145B: Governing Artificial Intelligence", "Research paper draft"]:
            story.append(Paragraph(inline_markup(meta), styles["PaperMeta"]))
        story.append(PageBreak())
        i = next((idx for idx, value in enumerate(lines) if value.startswith("## ")), len(lines))
    else:
        i = 0

    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if title_page and line.startswith("# "):
            i += 1
            continue
        if line.startswith("!["):
            m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            if m:
                img = (OUT / m.group(2)).resolve()
                if img.exists():
                    im = Image(str(img))
                    max_w, max_h = 6.4*inch, 4.5*inch
                    scale = min(max_w/im.imageWidth, max_h/im.imageHeight, 1)
                    im.drawWidth, im.drawHeight = im.imageWidth*scale, im.imageHeight*scale
                    story += [im, Paragraph(inline_markup(m.group(1)), styles["Caption"])]
            i += 1
            continue
        if line.startswith("### "):
            story.append(Paragraph(inline_markup(line[4:]), styles["Heading3APA"]))
            i += 1
            continue
        if line.startswith("## "):
            story.append(Paragraph(inline_markup(line[3:]), styles["Heading1APA"]))
            i += 1
            continue
        if line.startswith("# "):
            story.append(Paragraph(inline_markup(line[2:]), styles["PaperTitle"]))
            i += 1
            continue
        if re.match(r"^\d+\.\s+", line) or line.startswith("- "):
            ordered = bool(re.match(r"^\d+\.\s+", line))
            while i < len(lines):
                cur = lines[i].strip()
                if ordered and re.match(r"^\d+\.\s+", cur):
                    marker = re.match(r"^(\d+)\.\s+", cur).group(1) + "."
                    content = re.sub(r"^\d+\.\s+", "", cur)
                elif not ordered and cur.startswith("- "):
                    marker = "-"
                    content = cur[2:]
                else:
                    break
                list_style = ParagraphStyle(name="ListItemText", parent=styles["ListDouble"], leftIndent=20, firstLineIndent=-20, spaceAfter=4)
                story.append(Paragraph(inline_markup(marker + "  " + content), list_style))
                i += 1
            story.append(Spacer(1, 4))
            continue
        # Join consecutive ordinary text lines into one paragraph.
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].lstrip().startswith(("#", "- ", "![")) and not re.match(r"^\d+\.\s+", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        story.append(Paragraph(inline_markup(" ".join(para)), styles["BodyDouble"]))

    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, rightMargin=.9*inch, leftMargin=.9*inch, topMargin=.85*inch, bottomMargin=.8*inch, title=md_path.stem.replace("-", " ").title(), author="Mateo Solis and Justin Wang")
    doc.build(story, onFirstPage=add_page_num, onLaterPages=add_page_num)

build_pdf(OUT / "comparative-analysis-paper.md", OUT / "comparative-analysis-paper.pdf", title_page=True)
build_pdf(OUT / "stakeholder-decision-memo.md", OUT / "stakeholder-decision-memo.pdf")
build_pdf(OUT / "ai-prompt-appendix.md", OUT / "ai-prompt-appendix.pdf")
print("PDFs created")

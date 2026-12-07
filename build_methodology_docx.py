"""Build an import-ready Word copy of methodology.md (requires python-docx)."""
from pathlib import Path
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "methodology.md"
DESTINATION = ROOT / "methodology.docx"


def add_inline(paragraph, text):
    """Render Markdown links and bold spans as native Word runs."""
    pattern = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)|\*\*([^*]+)\*\*")
    cursor = 0
    for match in pattern.finditer(text):
        if match.start() > cursor:
            paragraph.add_run(text[cursor:match.start()])
        if match.group(1):
            rel = paragraph.part.relate_to(
                match.group(2),
                "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
                is_external=True,
            )
            hyperlink = OxmlElement("w:hyperlink")
            hyperlink.set(qn("r:id"), rel)
            run = OxmlElement("w:r")
            props = OxmlElement("w:rPr")
            color = OxmlElement("w:color")
            color.set(qn("w:val"), "35674F")
            props.append(color)
            underline = OxmlElement("w:u")
            underline.set(qn("w:val"), "single")
            props.append(underline)
            label = OxmlElement("w:t")
            label.text = match.group(1)
            run.append(props)
            run.append(label)
            hyperlink.append(run)
            paragraph._p.append(hyperlink)
        else:
            run = paragraph.add_run(match.group(3))
            run.bold = True
        cursor = match.end()
    if cursor < len(text):
        paragraph.add_run(text[cursor:])


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    normal = doc.styles["Normal"]
    normal.font.name = "Aptos"
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor(48, 61, 52)
    normal.paragraph_format.space_after = Pt(7)
    for name, size, color in [
        ("Title", 27, RGBColor(24, 41, 35)),
        ("Heading 1", 18, RGBColor(53, 103, 79)),
        ("Heading 2", 13, RGBColor(53, 103, 79)),
    ]:
        style = doc.styles[name]
        style.font.name = "Aptos Display"
        style.font.size = Pt(size)
        style.font.bold = name != "Title"
        style.font.color.rgb = color

    header = section.header.paragraphs[0]
    header.add_run("PROOFR  /  METHODOLOGY").bold = True
    header.runs[0].font.size = Pt(8)
    header.runs[0].font.color.rgb = RGBColor(104, 127, 109)
    footer = section.footer.paragraphs[0]
    footer.alignment = 2
    footer.add_run("Proofr · Tech Internship Assignment").font.size = Pt(8)

    for raw in SOURCE.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# "):
            p = doc.add_paragraph(style="Title")
            add_inline(p, line[2:])
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=1)
        elif line.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, line[2:])
        elif re.match(r"\d+\.\s", line):
            p = doc.add_paragraph(style="List Number")
            add_inline(p, re.sub(r"^\d+\.\s", "", line))
        else:
            p = doc.add_paragraph()
            add_inline(p, line.replace("  ", " "))

    doc.save(DESTINATION)
    print(DESTINATION)


if __name__ == "__main__":
    main()

"""Optional document build: run with reportlab and pypdf installed."""
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
source = (root / "docs/PLAN_V1.md").read_text(encoding="utf-8")
target = root / "output/pdf/AudioQA_First_Version_Plan.pdf"
target.parent.mkdir(parents=True, exist_ok=True)


def markup(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("—", "-").replace("–", "-").replace("‘", "'").replace("’", "'")
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`(.*?)`", r'<font face="Courier">\1</font>', text)


styles = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=19, leading=23,
                            textColor=colors.HexColor("#155e75"), spaceAfter=8),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=9.5, leading=13,
                               textColor=colors.HexColor("#52627a"), spaceAfter=16),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=10.5, leading=14.4,
                           textColor=colors.HexColor("#172238"), spaceAfter=11, alignment=TA_LEFT),
}
blocks = source.strip().split("\n\n")
heading = blocks[0].splitlines()
story = [Paragraph(markup(heading[0].lstrip("# ")), styles["title"]),
         Paragraph(markup(heading[1]), styles["subtitle"])]
for block in blocks[1:]:
    story.append(Paragraph(markup(block.replace("\n", " ")), styles["body"]))


def footer(canvas, doc):
    canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
    canvas.line(48, 40, A4[0]-48, 40)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#52627a"))
    canvas.drawString(48, 27, "AudioQA | EE 599 | First-version plan")
    canvas.drawRightString(A4[0]-48, 27, str(doc.page))


doc = SimpleDocTemplate(str(target), pagesize=A4, leftMargin=48, rightMargin=48,
                        topMargin=43, bottomMargin=53,
                        title="AudioQA - First-Version Project Plan", author="AudioQA project")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
pages = len(PdfReader(target).pages)
if pages != 1:
    raise RuntimeError(f"Plan must be one page, got {pages}")
print(f"Created and verified one-page plan: {target}")

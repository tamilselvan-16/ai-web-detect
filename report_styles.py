"""
report_styles.py
================
Standard styles and typography for the MCA Project Report generator.
"""

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle

styles = getSampleStyleSheet()

# Custom Palette
PRIMARY_COLOR = colors.HexColor("#0f172a")     # Deep Slate / Navy
ACCENT_COLOR  = colors.HexColor("#1e3a8a")     # Academic Blue
MUTED_COLOR   = colors.HexColor("#475569")     # Slate Gray
BORDER_COLOR  = colors.HexColor("#cbd5e1")     # Light Gray
BG_LIGHT      = colors.HexColor("#f8fafc")     # Clean Paper Light

# Custom Paragraph Styles
title_style = ParagraphStyle(
    "ReportTitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=18,
    leading=24,
    alignment=TA_CENTER,
    textColor=PRIMARY_COLOR,
    spaceAfter=15,
)

subtitle_style = ParagraphStyle(
    "ReportSubtitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=12,
    leading=17,
    alignment=TA_CENTER,
    textColor=ACCENT_COLOR,
    spaceAfter=12,
)

chapter_title_style = ParagraphStyle(
    "ChapterTitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=15,
    leading=20,
    alignment=TA_LEFT,
    textColor=PRIMARY_COLOR,
    spaceAfter=12,
    keepWithNext=True,
)

section_heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=11.5,
    leading=16,
    alignment=TA_LEFT,
    textColor=ACCENT_COLOR,
    spaceAfter=8,
    keepWithNext=True,
)

subsection_heading_style = ParagraphStyle(
    "SubSectionHeading",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=10,
    leading=14,
    alignment=TA_LEFT,
    textColor=PRIMARY_COLOR,
    spaceAfter=6,
    keepWithNext=True,
)

body_style = ParagraphStyle(
    "ReportBody",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9.5,
    leading=14,
    alignment=TA_JUSTIFY,
    textColor=colors.HexColor("#1e293b"),
    spaceAfter=8,
)

body_bold = ParagraphStyle(
    "ReportBodyBold",
    parent=body_style,
    fontName="Helvetica-Bold",
)

bullet_style = ParagraphStyle(
    "ReportBullet",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9,
    leading=13.5,
    alignment=TA_JUSTIFY,
    textColor=colors.HexColor("#1e293b"),
    leftIndent=15,
    spaceAfter=4,
)

code_style = ParagraphStyle(
    "CodeListing",
    parent=styles["Normal"],
    fontName="Courier",
    fontSize=7.5,
    leading=10.5,
    alignment=TA_LEFT,
    textColor=colors.HexColor("#0f172a"),
)

toc_item_style = ParagraphStyle(
    "TOCItem",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9,
    leading=14,
    alignment=TA_LEFT,
    textColor=colors.HexColor("#0f172a"),
)

def make_box_table(content_paragraphs, title=""):
    """Wraps content in an attractive framed card table."""
    data = []
    if title:
        data.append([Paragraph(f"<b>{title}</b>", section_heading_style)])
    data.append(content_paragraphs)
    t = Table(data, colWidths=[505])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

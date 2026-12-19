#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconstitución GHK-Cu 100 mg — identidad PEPTIGENE."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether,
)

Dp = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DJ", Dp + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", Dp + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJB", italic="DJ", boldItalic="DJB")

DARK = HexColor("#064e3b"); DARK2 = HexColor("#065f46"); MID = HexColor("#047857")
ACC = HexColor("#10b981"); ACC_L = HexColor("#34d399"); ACC_P = HexColor("#84f0c1")
PALE = HexColor("#e6fcf1"); PALE2 = HexColor("#f0fdf8")
AMBER = HexColor("#b45309"); AMBER_BG = HexColor("#fef3c7"); AMBER_LN = HexColor("#f59e0b")
INK = HexColor("#1f2937"); MUTED = HexColor("#4b5563"); LINEC = HexColor("#9fb8ac")

PAGE_W, PAGE_H = A4
LM = RM = 54
HB, FB_H = 104, 30
CW = PAGE_W - LM - RM

body = ParagraphStyle("body", fontName="DJ", fontSize=10.4, leading=15.5, textColor=INK, alignment=TA_JUSTIFY)
lead = ParagraphStyle("lead", fontName="DJ", fontSize=10.6, leading=15.5, textColor=DARK2)
h2 = ParagraphStyle("h2", fontName="DJB", fontSize=13, leading=16, textColor=DARK)
stepnum = ParagraphStyle("sn", fontName="DJB", fontSize=15, leading=16, textColor=white, alignment=1)
steph = ParagraphStyle("sh", fontName="DJB", fontSize=11.5, leading=14, textColor=DARK)
stepp = ParagraphStyle("sp", fontName="DJ", fontSize=10.3, leading=15, textColor=INK, alignment=TA_JUSTIFY)
note = ParagraphStyle("note", fontName="DJ", fontSize=9.6, leading=13.4, textColor=MID)
kvv = ParagraphStyle("kvv", fontName="DJB", fontSize=10, leading=13, textColor=DARK)
kvl = ParagraphStyle("kvl", fontName="DJ", fontSize=10, leading=13, textColor=INK)
boxp = ParagraphStyle("boxp", fontName="DJ", fontSize=9.7, leading=13.6, textColor=INK, alignment=TA_JUSTIFY)

EM = '<font name="DJB" color="#10b981">%s</font>'


def decorate(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(DARK); canvas.rect(0, PAGE_H - HB, PAGE_W, HB, stroke=0, fill=1)
    canvas.setFillColor(DARK2); canvas.setFillAlpha(0.55); canvas.circle(PAGE_W - 60, PAGE_H - 26, 80, stroke=0, fill=1)
    canvas.setFillColor(MID); canvas.setFillAlpha(0.4); canvas.circle(PAGE_W - 130, PAGE_H - 66, 44, stroke=0, fill=1)
    canvas.setFillColor(ACC_P); canvas.setFillAlpha(0.26); canvas.circle(50, PAGE_H - HB, 44, stroke=0, fill=1)
    canvas.setFillAlpha(1)
    canvas.setFillColor(white); canvas.setFont("DJB", 23); canvas.drawString(LM, PAGE_H - 50, "PEPTIGENE")
    canvas.setFillColor(HexColor("#bef7dc")); canvas.setFont("DJ", 11)
    canvas.drawString(LM + 2, PAGE_H - 68, "Reconstitución · GHK-Cu 100 mg")
    canvas.setFillColor(HexColor("#9ae6c4")); canvas.setFont("DJ", 9)
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 50, "GHK-Cu · Péptido del cobre")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 64, "Uso bajo supervisión profesional")
    canvas.setFillColor(DARK); canvas.rect(0, 0, PAGE_W, FB_H, stroke=0, fill=1)
    canvas.setFillColor(HexColor("#bef7dc")); canvas.setFont("DJ", 8.6)
    canvas.drawString(LM, 11, "PEPTIGENE.CO")
    canvas.drawCentredString(PAGE_W / 2, 11, "Guía de reconstitución · Material informativo")
    canvas.drawRightString(PAGE_W - RM, 11, "pág. %d" % doc.page)
    canvas.restoreState()


def heading(txt):
    rule = Table([[""]], colWidths=[CW], rowHeights=[2])
    rule.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, -1), 1.4, ACC)]))
    return [Paragraph(txt, h2), rule, Spacer(1, 6)]


def step(n, title, paras):
    badge = Table([[Paragraph(str(n), stepnum)]], colWidths=[34], rowHeights=[34])
    badge.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACC), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROUNDEDCORNERS", [8, 8, 8, 8]), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    right = [Paragraph(title, steph), Spacer(1, 4)]
    for p in paras:
        right.append(Paragraph(p, stepp)); right.append(Spacer(1, 3))
    card = Table([[badge, right]], colWidths=[48, CW - 48])
    card.setStyle(TableStyle([("VALIGN", (0, 0), (0, 0), "TOP"), ("VALIGN", (1, 0), (1, 0), "TOP"),
        ("BACKGROUND", (0, 0), (-1, -1), PALE2), ("BOX", (0, 0), (-1, -1), 0.9, ACC_L),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
        ("LEFTPADDING", (0, 0), (0, 0), 10), ("RIGHTPADDING", (0, 0), (0, 0), 6),
        ("LEFTPADDING", (1, 0), (1, 0), 4), ("RIGHTPADDING", (1, 0), (1, 0), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 11)]))
    return KeepTogether([card, Spacer(1, 9)])


story = []

# Datos del vial
story.append(Paragraph("Guía paso a paso para reconstituir un vial de GHK-Cu de 100 mg hasta dejarlo "
                       "listo para la primera aplicación.", lead))
story.append(Spacer(1, 10))

info = Table([
    [Paragraph("Vial", kvv), Paragraph("GHK-Cu 100 mg (polvo liofilizado)", kvl)],
    [Paragraph("Diluyente", kvv), Paragraph("Agua bacteriostática", kvl)],
    [Paragraph("Resultado final", kvv), Paragraph("Reconstituido en <b>10 ml</b> · listo para aplicar", kvl)],
], colWidths=[120, CW - 120])
info.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), PALE), ("BACKGROUND", (1, 0), (1, -1), PALE2),
    ("BOX", (0, 0), (-1, -1), 0.8, ACC_L), ("INNERGRID", (0, 0), (-1, -1), 0.6, HexColor("#cdeede")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
story.append(info)
story.append(Spacer(1, 14))

for e in heading("Pasos de reconstitución"):
    story.append(e)

story.append(step(1, "Desinfectar", [
    "Desinfecta con algodón y alcohol los tapones de ambos viales antes de pincharlos.",
]))

story.append(step(2, "Agregar el agua bacteriostática", [
    "Extrae " + (EM % "3 ml de agua bacteriostática") + " y pásalos al vial de GHK-Cu de 100 mg.",
    "Procura que el agua caiga sobre el " + (EM % "vidrio del vial") + ", no directamente sobre el polvo liofilizado.",
]))

story.append(step(3, "Disolver suavemente", [
    "Mueve el vial muy suave (sin agitar) hasta que el contenido quede totalmente líquido.",
    "En ese momento el GHK-Cu queda reconstituido en " + (EM % "3 ml") + ".",
]))

story.append(step(4, "Trasvasar al vial grande", [
    "Extrae todo el líquido del vial de GHK-Cu y pásalo al " + (EM % "vial grande de agua bacteriostática") + ".",
    "Así queda reconstituido en " + (EM % "10 ml de agua bacteriostática") + ", listo para la primera aplicación.",
]))

# Primera aplicación
story.append(Spacer(1, 4))
app_inner = [Paragraph("Primera aplicación", ParagraphStyle("ai", fontName="DJB", fontSize=10.8, leading=13.5, textColor=DARK)),
             Spacer(1, 4),
             Paragraph('<font name="DJB" color="#10b981">■</font>&nbsp;&nbsp;Dosis: <b>10 unidades</b> &nbsp;·&nbsp; '
                       'Vía: <b>subcutánea</b> &nbsp;·&nbsp; Frecuencia: <b>todos los días</b>', boxp)]
appbox = Table([[app_inner]], colWidths=[CW])
appbox.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), 1.1, ACC),
    ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 13),
    ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
story.append(KeepTogether(appbox))
story.append(Spacer(1, 10))

# Nota
story.append(Paragraph("Manejo bajo valoración y supervisión de un profesional de la salud. "
                       "Mantener refrigerado tras la reconstitución y proteger de la luz.", note))

OUT = "/home/user/peptigene/public/Reconstitucion_GHK-Cu_100mg_Peptigene.pdf"
doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                      topMargin=HB + 22, bottomMargin=FB_H + 14,
                      title="Reconstitución · GHK-Cu 100 mg · Peptigene",
                      author="Peptigene", subject="Guía de reconstitución GHK-Cu 100 mg", creator="Peptigene")
frame = Frame(LM, FB_H + 14, CW, PAGE_H - (HB + 22) - (FB_H + 14), id="body")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=decorate)])
doc.build(story)
print("OK ->", OUT)

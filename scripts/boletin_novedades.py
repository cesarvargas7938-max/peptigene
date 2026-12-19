#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =============================================================================
#  PEPTIGENE · Boletín "Novedades de los laboratorios"
#  PLANTILLA REUTILIZABLE — para crear un boletín de otro laboratorio:
#    1) Edita el bloque ISSUE (laboratorio, evento, fecha, fuente, slug).
#    2) Edita HIGHLIGHTS (hasta 4 cifras destacadas).
#    3) Edita SECTIONS (lista de secciones; cada bloque: 'p', 'b' o 'kv').
#  Ejecuta:  python3.13 boletin_novedades.py
#  Siempre atribuye la FUENTE real; Peptigene solo recopila/difunde novedades
#  públicas de los laboratorios con fines informativos.
# =============================================================================

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    ListFlowable, ListItem, KeepTogether,
)

# ----------------------------- CONTENIDO (EDITABLE) --------------------------
ISSUE = {
    "lab": "Eli Lilly and Company",
    "event": "Evento para Inversionistas · ADA 2026",
    "source": "«2026 Lilly ADA Investor Event»",
    "date": "Edición ADA 2026",
    "hero": "Novedades de la industria: Eli Lilly en la ADA 2026",
    "lead": "Resumen informativo preparado por Peptigene a partir de la presentación pública de "
            "Eli Lilly sobre salud cardiometabólica, obesidad y diabetes.",
    "slug": "Lilly_ADA_2026",
}

HIGHLIGHTS = [
    ("−30.3%", "Pérdida de peso con retatrutida 12 mg (TRIUMPH-1, extensión)"),
    ("−19.0%", "Pérdida de peso con Foundayo 17.2 mg (ATTAIN-1, −12.4%) / retatrutida 4 mg"),
    ("12", "Lecturas Fase 3 positivas en el último año"),
    ("11", "Nuevos inicios de ensayos Fase 3"),
]

SECTIONS = [
    ("Necesidad no cubierta", [
        ("p", "<b>La obesidad es una enfermedad de origen biológico</b> vinculada a más de <b>200</b> "
              "condiciones."),
        ("b", ["<b>100 millones</b> de adultos en EE. UU. se estima que tienen obesidad hoy.",
               "<b>~2 mil millones</b> de personas estarían afectadas por obesidad para 2035 a nivel global.",
               "<b>Menos de 1 de cada 10</b> personas que podrían beneficiarse de un GLP-1 lo toman hoy en EE. UU."]),
    ]),
    ("Un año de avances desde la ADA 2025", [
        ("b", ["<b>Zepbound / Mounjaro (tirzepatida):</b> SURPASS-CVOT y SURMOUNT-MAINTAIN positivos; "
               "líder global y superioridad clínica frente a hasta 2.4 mg de semaglutida en peso y HbA1c.",
               "<b>Foundayo (orforglipron):</b> 7 ensayos de registro Fase 3 positivos; 6 programas Fase 3 "
               "adicionales en curso; superioridad frente a competidores orales.",
               "<b>Retatrutida:</b> 3 lecturas Fase 3 positivas (4 más en 2026); envío para obesidad, OA y AOS en 2026.",
               "<b>Eloralintida:</b> Fase 2 positiva e inicio de 5 ensayos Fase 3; combinación con tirzepatida en 2S 2026."]),
    ]),
    ("Foundayo (orforglipron)", [
        ("p", "Primer GLP-1 oral de molécula pequeña de Lilly. Envíos: EE. UU. DT2 2T 2026, obesidad "
              "aprobada; presentado en 45 países."),
        ("p", "<b>HbA1c (cambio, %):</b> ACHIEVE-3 vs semaglutida oral (52 sem): 9.0 mg −1.9; 17.2 mg "
              "−2.2 (sema 14 mg −1.4). ACHIEVE-5: hasta −2.1."),
        ("p", "<b>Peso (%):</b> ACHIEVE-3 Foundayo 17.2 mg −9.2 (74% más pérdida relativa vs semaglutida "
              "oral 14 mg). ATTAIN-1 17.2 mg −12.4; ATTAIN-2 −10.5."),
        ("p", "<b>Mantenimiento:</b> tras incretina inyectable, Foundayo MTD mantuvo ~18–20 kg de "
              "reducción. Tolerabilidad consistente con la clase de incretinas."),
    ]),
    ("Retatrutida (triple agonista)", [
        ("p", "<b>TRIUMPH-1 (obesidad, peso basal 112.7 kg):</b> 4 mg −19.0%; 9 mg −25.9%; 12 mg −28.3% "
              "(extensión hasta −30.3%, ~85 lb con 12 mg)."),
        ("p", "<b>TRANSCEND-T2D-1 (DT2):</b> HbA1c hasta −2.0; peso hasta −16.8%."),
        ("kv", [("IMC < 30 alcanzado (12 mg)", "65%"),
                ("IMC < 25 alcanzado (12 mg)", "33%"),
                ("Dolor WOMAC (OA, 9–12 mg)", "−70% a −73%"),
                ("Reducción de IAH (AOS, 9 mg)", "−61%")]),
        ("p", "Envíos para obesidad, OA y AOS: 2S 2026; DT2: 1S 2027."),
    ]),
    ("Eloralintida (agonista selectivo del receptor de amilina, SARA)", [
        ("p", "Mecanismo no incretina, al menos 10× más selectiva por AMY1R; vida media ~2 semanas."),
        ("p", "<b>Fase 2 (monoterapia, peso basal 109 kg):</b> 3 mg −12.4% con tolerabilidad tipo "
              "placebo y sin titulación; dosis altas −16.4% sin meseta. 5 ensayos Fase 3 iniciados."),
    ]),
    ("Portafolio y posicionamiento", [
        ("b", ["Zepbound #1 en obesidad · Mounjaro #1 en diabetes · Foundayo como nueva opción oral.",
               "Retatrutida y eloralintida elevan el estándar (hasta 30% de pérdida de peso; opciones "
               "no incretina con mejor tolerabilidad).",
               "Lanzamientos: 2022 Mounjaro · 2023 Zepbound · 2026 Foundayo · 2027 Retatrutida · "
               "2028+ Eloralintida y Brenipatida."]),
    ]),
]

# ----------------------------- MAQUETA (fija) --------------------------------
Dp = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DJ", Dp + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", Dp + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJB", italic="DJ", boldItalic="DJB")

DARK = HexColor("#064e3b"); DARK2 = HexColor("#065f46"); MID = HexColor("#047857")
ACC = HexColor("#10b981"); ACC_L = HexColor("#34d399"); ACC_P = HexColor("#84f0c1")
PALE = HexColor("#e6fcf1"); PALE2 = HexColor("#f0fdf8")
INK = HexColor("#1f2937"); MUTED = HexColor("#4b5563")

PAGE_W, PAGE_H = A4
LM = RM = 50
TMARGIN, BMARGIN = 104, 42
CW = PAGE_W - LM - RM

title = ParagraphStyle("title", fontName="DJB", fontSize=18, leading=22, textColor=DARK)
lead = ParagraphStyle("lead", fontName="DJ", fontSize=10, leading=14.5, textColor=MUTED)
h1 = ParagraphStyle("h1", fontName="DJB", fontSize=12, leading=15, textColor=white)
body = ParagraphStyle("body", fontName="DJ", fontSize=9.6, leading=14, textColor=INK, alignment=TA_JUSTIFY)
bullet = ParagraphStyle("bullet", fontName="DJ", fontSize=9.6, leading=13.5, textColor=INK)
kvl = ParagraphStyle("kvl", fontName="DJB", fontSize=9.3, leading=12, textColor=DARK)
kvv = ParagraphStyle("kvv", fontName="DJ", fontSize=9.3, leading=12, textColor=INK)
big = ParagraphStyle("big", fontName="DJB", fontSize=20, leading=22, textColor=DARK, alignment=TA_CENTER)
cap = ParagraphStyle("cap", fontName="DJ", fontSize=7.8, leading=10, textColor=MUTED, alignment=TA_CENTER)
srcp = ParagraphStyle("srcp", fontName="DJ", fontSize=8.8, leading=12.5, textColor=INK, alignment=TA_JUSTIFY)


def decorate(canvas, doc):
    canvas.saveState()
    HBv = 86
    canvas.setFillColor(DARK); canvas.rect(0, PAGE_H - HBv, PAGE_W, HBv, stroke=0, fill=1)
    canvas.setFillColor(DARK2); canvas.setFillAlpha(0.5); canvas.circle(PAGE_W - 50, PAGE_H - 22, 66, stroke=0, fill=1)
    canvas.setFillColor(ACC_P); canvas.setFillAlpha(0.22); canvas.circle(44, PAGE_H - HBv, 36, stroke=0, fill=1)
    canvas.setFillAlpha(1)
    canvas.setFillColor(white); canvas.setFont("DJB", 20); canvas.drawString(LM, PAGE_H - 38, "PEPTIGENE")
    canvas.setFillColor(HexColor("#bef7dc")); canvas.setFont("DJB", 10)
    canvas.drawString(LM + 2, PAGE_H - 54, "NOVEDADES DE LOS LABORATORIOS")
    canvas.setFillColor(HexColor("#9ae6c4")); canvas.setFont("DJ", 8.6)
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 36, ISSUE["date"])
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 49, "Fuente: " + ISSUE["lab"])
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 62, ISSUE["event"])
    canvas.setFillColor(DARK); canvas.rect(0, 0, PAGE_W, 26, stroke=0, fill=1)
    canvas.setFillColor(HexColor("#bef7dc")); canvas.setFont("DJ", 8.2)
    canvas.drawString(LM, 9, "PEPTIGENE.CO")
    canvas.drawCentredString(PAGE_W / 2, 9, "Espacio informativo · Información y datos: " + ISSUE["lab"])
    canvas.drawRightString(PAGE_W - RM, 9, "pág. %d" % doc.page)
    canvas.restoreState()


def section(title_txt, blocks):
    els = [Table([[Paragraph(title_txt, h1)]], colWidths=[CW])]
    els[0].setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), DARK),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    els.append(Spacer(1, 5))
    for kind, data in blocks:
        if kind == "p":
            els.append(Paragraph(data, body)); els.append(Spacer(1, 3))
        elif kind == "b":
            els.append(ListFlowable(
                [ListItem(Paragraph(x, bullet), value="■", leftIndent=12, spaceBefore=1.5) for x in data],
                bulletType="bullet", start="■", leftIndent=10, bulletColor=ACC,
                bulletFontName="DJ", bulletFontSize=6, bulletOffsetY=1))
            els.append(Spacer(1, 3))
        elif kind == "kv":
            rows = [[Paragraph(k, kvl), Paragraph(v, kvv)] for k, v in data]
            t = Table(rows, colWidths=[CW * 0.62, CW * 0.38])
            st = [("BACKGROUND", (0, 0), (0, -1), PALE), ("BOX", (0, 0), (-1, -1), 0.6, ACC_P),
                  ("INNERGRID", (0, 0), (-1, -1), 0.5, ACC_P), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                  ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                  ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
            for i in range(len(rows)):
                if i % 2:
                    st.append(("BACKGROUND", (1, i), (1, i), PALE2))
            t.setStyle(TableStyle(st)); els.append(t); els.append(Spacer(1, 3))
    return KeepTogether([Spacer(1, 9)] + els)


S = []
S.append(Paragraph(ISSUE["hero"], title))
S.append(Spacer(1, 3))
S.append(Paragraph(ISSUE["lead"] + " <b>Fuente:</b> " + ISSUE["lab"] + " — " + ISSUE["source"] + ".", lead))
S.append(Spacer(1, 9))

# Cifras destacadas
tiles = []
for num, capt in HIGHLIGHTS:
    inner = Table([[Paragraph(num, big)], [Paragraph(capt, cap)]], colWidths=[(CW - 24) / 4])
    inner.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), 1, ACC_P),
        ("TOPPADDING", (0, 0), (0, 0), 9), ("BOTTOMPADDING", (0, 0), (0, 0), 1),
        ("TOPPADDING", (0, 1), (0, 1), 1), ("BOTTOMPADDING", (0, 1), (0, 1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    tiles.append(inner)
trow = Table([tiles], colWidths=[(CW) / 4] * 4)
trow.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
S.append(trow)
S.append(Spacer(1, 6))

# Fuente
srcbox = Table([[Paragraph(
    "<b>Sobre esta publicación.</b> Peptigene difunde en este espacio informativo las novedades que "
    "los laboratorios oficiales actualizan constantemente. La información, cifras, nombres de productos "
    "y ensayos y marcas provienen de " + ISSUE["lab"] + " (" + ISSUE["source"] + "). Peptigene no está "
    "afiliado a " + ISSUE["lab"].split()[0] + "; recopila contenido público con fines informativos y educativos.", srcp)]],
    colWidths=[CW])
srcbox.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE2), ("BOX", (0, 0), (-1, -1), 1, ACC_P),
    ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
    ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
S.append(srcbox)

for t, blocks in SECTIONS:
    S.append(section(t, blocks))

S.append(Spacer(1, 10))
S.append(Paragraph("Las marcas y nombres comerciales mencionados pertenecen a " + ISSUE["lab"] +
                   " o a sus respectivos titulares; su mención no implica afiliación, respaldo ni "
                   "patrocinio con Peptigene.", cap))

OUT = "/home/user/peptigene/public/Novedades_" + ISSUE["slug"] + "_Peptigene.pdf"
doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                      topMargin=TMARGIN, bottomMargin=BMARGIN,
                      title="Peptigene · Novedades " + ISSUE["lab"],
                      author="Peptigene", subject="Boletín informativo · Fuente: " + ISSUE["lab"],
                      creator="Peptigene")
frame = Frame(LM, BMARGIN, CW, PAGE_H - TMARGIN - BMARGIN, id="body")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=decorate)])
doc.build(S)
print("OK ->", OUT)

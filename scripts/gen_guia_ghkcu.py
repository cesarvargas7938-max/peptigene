#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GUÍA COMPLETA – GHK-Cu (uso subcutáneo y estético) — identidad PEPTIGENE."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    ListFlowable, ListItem, KeepTogether,
)

Dp = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DJ", Dp + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", Dp + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJB", italic="DJ", boldItalic="DJB")

DARK = HexColor("#064e3b"); DARK2 = HexColor("#065f46"); MID = HexColor("#047857")
ACC = HexColor("#10b981"); ACC_L = HexColor("#34d399"); ACC_P = HexColor("#84f0c1")
PALE = HexColor("#e6fcf1"); PALE2 = HexColor("#f0fdf8")
AMBER = HexColor("#b45309"); AMBER_BG = HexColor("#fef3c7"); AMBER_LN = HexColor("#f59e0b")
RED = HexColor("#991b1b"); RED_BG = HexColor("#fee2e2"); RED_LN = HexColor("#ef4444")
INK = HexColor("#1f2937"); MUTED = HexColor("#4b5563"); LINEC = HexColor("#9fb8ac")

PAGE_W, PAGE_H = A4
LM = RM = 54
HB, FB_H = 104, 30
CW = PAGE_W - LM - RM

def P(name, **kw):
    base = dict(fontName="DJ", fontSize=10.2, leading=15, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)

body = P("body", alignment=TA_JUSTIFY)
lead = P("lead", fontSize=10.6, leading=15.5, textColor=DARK2)
h2 = P("h2", fontName="DJB", fontSize=13, leading=16, textColor=DARK, spaceBefore=2, spaceAfter=2)
bullet = P("bullet", fontSize=10, leading=14.2)
bullet_w = P("bullet_w", fontSize=10, leading=14.2, textColor=INK)
note = P("note", fontName="DJ", fontSize=9.4, leading=13, textColor=MID)
boxh = P("boxh", fontName="DJB", fontSize=10.8, leading=13.5, textColor=DARK)
small = P("small", fontSize=9.3, leading=12.8, textColor=MUTED)
kvv = P("kvv", fontName="DJB", fontSize=10, leading=13, textColor=DARK)
kvl = P("kvl", fontSize=10, leading=13, textColor=INK)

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
    canvas.drawString(LM + 2, PAGE_H - 68, "Guía completa · GHK-Cu (uso subcutáneo y estético)")
    canvas.setFillColor(HexColor("#9ae6c4")); canvas.setFont("DJ", 9)
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 50, "GHK-Cu · Péptido del cobre")
    canvas.drawRightString(PAGE_W - RM, PAGE_H - 64, "Uso bajo supervisión profesional")
    canvas.setFillColor(DARK); canvas.rect(0, 0, PAGE_W, FB_H, stroke=0, fill=1)
    canvas.setFillColor(HexColor("#bef7dc")); canvas.setFont("DJ", 8.6)
    canvas.drawString(LM, 11, "PEPTIGENE.CO")
    canvas.drawCentredString(PAGE_W / 2, 11, "Material informativo · Manejo con pacientes")
    canvas.drawRightString(PAGE_W - RM, 11, "pág. %d" % doc.page)
    canvas.restoreState()

def heading(txt, sub=None):
    els = [Paragraph(txt, h2)]
    rule = Table([[""]], colWidths=[CW], rowHeights=[2])
    rule.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, -1), 1.4, ACC)]))
    els.append(rule)
    els.append(Spacer(1, 5))
    if sub:
        els.append(Paragraph(sub, body)); els.append(Spacer(1, 4))
    return els

def blist(items, color=ACC):
    rows = []
    for it in items:
        rows.append(ListItem(Paragraph(it, bullet), value="■"))
    lf = ListFlowable(
        [Paragraph('<font name="DJB" color="%s">■</font>&nbsp;&nbsp;%s' % (color.hexval()[2:] and "#" + color.hexval()[2:], it), bullet) for it in items],
        bulletType="bullet", start="", leftIndent=10, bulletFontName="DJ", bulletFontSize=1,
        spaceBefore=0, spaceAfter=1.5,
    )
    # simpler: build manual table of bullets
    return lf

def bullets(items, marker=ACC):
    mk = "#" + marker.hexval()[2:]
    flow = []
    for it in items:
        flow.append(Paragraph('<font name="DJB" color="%s">■</font>&nbsp;&nbsp;%s' % (mk, it), bullet))
        flow.append(Spacer(1, 2))
    return flow

def callout(title, items, bg, ln, titlecol, cols=2):
    """Recuadro con título y viñetas en rejilla de `cols` columnas."""
    inner = [Paragraph(title, ParagraphStyle("ct", fontName="DJB", fontSize=10.8, leading=13.5, textColor=titlecol))]
    inner.append(Spacer(1, 5))
    mk = "#" + ln.hexval()[2:]
    cell = ParagraphStyle("cp", fontName="DJ", fontSize=9.6, leading=13, textColor=INK)
    rows = []
    row = []
    for it in items:
        row.append(Paragraph('<font name="DJB" color="%s">■</font>&nbsp;&nbsp;%s' % (mk, it), cell))
        if len(row) == cols:
            rows.append(row); row = []
    if row:
        while len(row) < cols:
            row.append("")
        rows.append(row)
    grid = Table(rows, colWidths=[(CW - 26) / cols] * cols)
    grid.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    inner.append(grid)
    box = Table([[inner]], colWidths=[CW])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("BOX", (0, 0), (-1, -1), 1.1, ln),
        ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    return box

story = []

# Intro
story.append(Paragraph("Para: <b>Rosa</b>", lead))
story.append(Spacer(1, 2))
story.append(Paragraph("Información organizada para el manejo con pacientes. El GHK-Cu se utiliza siempre bajo "
                       "valoración y supervisión de un profesional de la salud.", body))
story.append(Spacer(1, 12))

# ¿Qué es?
for e in heading("¿Qué es el GHK-Cu?"):
    story.append(e)
story.append(Paragraph("Es un péptido natural unido a cobre que el cuerpo produce de forma fisiológica. Su función "
                       "principal es activar procesos de " + (EM % "reparación") + ", " + (EM % "regeneración") +
                       " y " + (EM % "control de la inflamación") + " a nivel celular.", body))
story.append(Spacer(1, 12))

# Beneficios
blk = heading("Beneficios principales")
blk += bullets([
    "Estimula la producción de colágeno y elastina",
    "Mejora cicatrices (acné, quirúrgicas, estrías)",
    "Disminuye la inflamación (útil en acné)",
    "Mejora textura, tono y calidad de la piel",
    "Acelera la regeneración tisular",
    "Puede apoyar la salud capilar",
])
blk.append(Spacer(1, 3))
blk.append(Paragraph("→&nbsp;&nbsp;No es un efecto inmediato: trabaja por " + (EM % "estimulación biológica progresiva") + ".", note))
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Contraindicados + supervisión (dos callouts)
story.append(callout("Contraindicados — NO usar", [
    "Embarazo o lactancia",
    "Cáncer activo",
    "Enfermedades autoinmunes activas",
    "Enfermedad hepática o renal grave",
    "Trastornos del metabolismo del cobre",
    "Infecciones activas importantes",
], RED_BG, RED_LN, RED, cols=2))
story.append(Spacer(1, 8))
story.append(callout("Usar SOLO bajo supervisión", [
    "Diabetes mal controlada",
    "Uso de isotretinoína",
    "Uso de corticoides o inmunosupresores",
    "Uso de otros péptidos",
    "Pacientes con múltiples medicamentos",
], AMBER_BG, AMBER_LN, AMBER, cols=2))
story.append(Spacer(1, 12))

# Duración
blk = heading("Duración del tratamiento")
dur = Table([
    [Paragraph("Ciclo activo", kvv), Paragraph("6 – 8 semanas", kvl)],
    [Paragraph("Descanso", kvv), Paragraph("4 – 6 semanas", kvl)],
    [Paragraph("Total recomendado", kvv), Paragraph("1 – 2 ciclos (3 – 5 meses)", kvl)],
], colWidths=[140, CW - 140])
dur.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), PALE), ("BACKGROUND", (1, 0), (1, -1), PALE2),
    ("BOX", (0, 0), (-1, -1), 0.8, ACC_L), ("INNERGRID", (0, 0), (-1, -1), 0.6, HexColor("#cdeede")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
blk.append(dur)
blk.append(Spacer(1, 4))
blk.append(Paragraph("→&nbsp;&nbsp;No se recomienda el uso continuo sin pausas.", note))
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Reconstitución
blk = heading("Reconstitución")
rec = Table([
    [Paragraph("Vial", kvv), Paragraph("100 mg de GHK-Cu", kvl)],
    [Paragraph("Dilución", kvv), Paragraph("10 ml de agua bacteriostática", kvl)],
    [Paragraph("Resultado", kvv), Paragraph("1 ml = <b>10 mg</b> &nbsp;·&nbsp; 0.01 ml (1 unidad) = <b>0.1 mg</b>", kvl)],
], colWidths=[140, CW - 140])
rec.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), PALE), ("BACKGROUND", (1, 0), (1, -1), PALE2),
    ("BOX", (0, 0), (-1, -1), 0.8, ACC_L), ("INNERGRID", (0, 0), (-1, -1), 0.6, HexColor("#cdeede")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 10),
    ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
blk.append(rec)
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Aplicación
blk = heading("Aplicación")
blk += bullets([
    "Vía: <b>subcutánea</b>",
    "Zonas: abdomen, muslo, flanco",
    "Rotar los puntos de aplicación",
    "No aplicar sobre zonas inflamadas o infectadas",
])
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Esquema de dosificación
blk = heading("Esquema de dosificación")
def dose_card(tag, title, lines):
    inner = [Paragraph('<font name="DJB" color="#10b981">■</font>&nbsp;&nbsp;<font name="DJB" color="#064e3b">%s</font>' % title,
                       ParagraphStyle("dct", fontName="DJB", fontSize=10.3, leading=13.5))]
    inner.append(Spacer(1, 3))
    for ln in lines:
        inner.append(Paragraph(ln, ParagraphStyle("dcp", fontName="DJ", fontSize=9.8, leading=13.4, textColor=INK)))
    box = Table([[inner]], colWidths=[CW])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE2), ("BOX", (0, 0), (-1, -1), 0.9, ACC_L),
        ("LINEBEFORE", (0, 0), (0, -1), 3, ACC),
        ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
    return box
blk.append(dose_card("", "Fase de adaptación (muy importante)", [
    "Iniciar con microdosis (<b>0.05 – 0.1 mg</b>)",
    "Evaluar tolerancia durante las primeras 1 – 2 semanas",
]))
blk.append(Spacer(1, 6))
blk.append(dose_card("", "Fase progresiva", [
    "Dosis habitual: <b>0.1 mg (1 unidad) diaria</b>",
]))
blk.append(Spacer(1, 6))
blk.append(dose_card("", "Alternativa práctica (muy usada)", [
    "<b>3 – 4 veces por semana</b> (para evitar la aplicación diaria)",
]))
blk.append(Spacer(1, 4))
blk.append(Paragraph("→&nbsp;&nbsp;Ajustar siempre según la respuesta del paciente.", note))
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Evaluación previa
blk = heading("Evaluación previa (filtro clínico básico)", "Antes de iniciar, preguntar:")
blk += bullets([
    "Edad, peso y objetivo",
    "Enfermedades crónicas",
    "Antecedentes de cáncer",
    "Medicamentos actuales",
    "Estado de la piel",
    "Embarazo / lactancia",
    "Uso previo de péptidos",
])
blk.append(Spacer(1, 3))
blk.append(Paragraph("Opcional ideal: perfil hepático, renal, cobre y zinc.", note))
story.append(KeepTogether(blk))
story.append(Spacer(1, 12))

# Puntos clave
story.append(callout("Puntos clave", [
    "Es un tratamiento regenerativo, no inmediato",
    "Menos dosis = mejor respuesta en muchos casos",
    "La pausa es parte del tratamiento",
    "Evitar el uso sin evaluación previa",
], PALE, ACC, DARK, cols=2))
story.append(Spacer(1, 12))

# Conclusión
blk = heading("Conclusión")
blk.append(Paragraph("El GHK-Cu es una herramienta potente en medicina estética y regenerativa, pero debe manejarse "
                     "con " + (EM % "criterio clínico") + ", buena " + (EM % "dosificación") + " y una "
                     + (EM % "selección adecuada del paciente") + ".", body))
story.append(KeepTogether(blk))

OUT = "/home/user/peptigene/public/Guia_GHK-Cu_Peptigene.pdf"
doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=LM, rightMargin=RM,
                      topMargin=HB + 22, bottomMargin=FB_H + 14,
                      title="Guía completa · GHK-Cu · Peptigene",
                      author="Peptigene", subject="Guía completa GHK-Cu (uso subcutáneo y estético)", creator="Peptigene")
frame = Frame(LM, FB_H + 14, CW, PAGE_H - (HB + 22) - (FB_H + 14), id="body")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=decorate)])
doc.build(story)
print("OK ->", OUT)

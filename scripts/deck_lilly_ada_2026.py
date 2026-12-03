#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baraja de 31 láminas — Eli Lilly ADA 2026, recreada con la identidad PEPTIGENE.
Información y datos: Eli Lilly and Company («2026 Lilly ADA Investor Event»).
Peptigene no está afiliado a Eli Lilly; difunde contenido público con fines informativos."""

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

Dp = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", Dp + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SansB", Dp + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", Dp + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SerifB", Dp + "DejaVuSerif-Bold.ttf"))

W, H = 960, 540
DARK = HexColor("#064e3b"); DARK2 = HexColor("#065f46"); MID = HexColor("#047857")
ACC = HexColor("#10b981"); ACC_L = HexColor("#34d399"); ACC_P = HexColor("#84f0c1")
PALE = HexColor("#e6fcf1"); CREAM = HexColor("#eafaf2"); PALE2 = HexColor("#f0fdf8")
INK = HexColor("#1f2937"); MUTED = HexColor("#5b6b63"); GRAYBAR = HexColor("#b9c2bd")
DGRAY = HexColor("#6b7280"); LINEC = HexColor("#cbd5e1")

OUT = "/home/user/peptigene/public/Lilly_ADA_2026_Peptigene_Deck.pdf"
c = canvas.Canvas(OUT, pagesize=(W, H))
PN = [0]


def wrap(text, font, size, maxw):
    words = text.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, font="Sans", size=11, color=INK, maxw=400, lead=15):
    c.setFillColor(color); c.setFont(font, size)
    for ln in wrap(text, font, size, maxw):
        c.drawString(x, y, ln); y -= lead
    return y


def bullets(x, y, items, size=11, maxw=400, lead=15, gap=5, mc=ACC, color=INK, font="Sans"):
    for it in items:
        c.setFillColor(mc); c.setFont("SansB", size)
        c.drawString(x, y, "■")
        yy = y
        for i, ln in enumerate(wrap(it, font, size, maxw - 16)):
            c.setFillColor(color); c.setFont(font, size)
            c.drawString(x + 16, yy, ln); yy -= lead
        y = yy - gap
    return y


def footer(src_extra=""):
    PN[0] += 1
    c.setStrokeColor(LINEC); c.setLineWidth(0.6); c.line(40, 26, W - 40, 26)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(40, 12, "PEPTIGENE")
    c.setFillColor(MUTED); c.setFont("Sans", 7.5)
    c.drawCentredString(W / 2, 13, "Información y datos: Eli Lilly and Company · «2026 Lilly ADA Investor Event» · "
                                   "Difusión informativa de Peptigene (sin afiliación)")
    c.setFillColor(MUTED); c.setFont("Sans", 8)
    c.drawRightString(W - 40, 13, "%d / 31" % PN[0])


def titleband(title, sub=None):
    c.setFillColor(DARK); c.rect(0, H - 74, W, 74, stroke=0, fill=1)
    c.setFillColor(ACC_P); c.setFillAlpha(0.18); c.circle(W - 46, H - 30, 60, stroke=0, fill=1); c.setFillAlpha(1)
    c.setFillColor(white); c.setFont("SerifB", 25); c.drawString(40, H - 50, title)
    if sub:
        c.setFillColor(ACC_P); c.setFont("Sans", 11); c.drawString(42, H - 67, sub)
    c.setFillColor(HexColor("#bef7dc")); c.setFont("Sans", 8)
    c.drawRightString(W - 40, H - 67, "Fuente: Eli Lilly and Company")


def divider(title_lines):
    c.setFillColor(DARK); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(DARK2); c.setFillAlpha(0.6); c.circle(W - 90, H - 80, 150, stroke=0, fill=1)
    c.setFillColor(ACC_P); c.setFillAlpha(0.15); c.circle(70, 70, 110, stroke=0, fill=1); c.setFillAlpha(1)
    c.setFillColor(white)
    yy = H / 2 + (len(title_lines) - 1) * 22
    for ln in title_lines:
        c.setFont("SerifB", 40); c.drawCentredString(W / 2, yy - 14, ln); yy -= 46
    c.setFillColor(HexColor("#bef7dc")); c.setFont("Sans", 9)
    c.drawCentredString(W / 2, 40, "Información y datos: Eli Lilly and Company · «2026 Lilly ADA Investor Event»")
    PN[0] += 1


def pill(x, y, w, h, text, fill=DARK, tc=white, size=11, r=7):
    c.setFillColor(fill); c.roundRect(x, y, w, h, r, stroke=0, fill=1)
    c.setFillColor(tc); c.setFont("SansB", size); c.drawCentredString(x + w / 2, y + h / 2 - size * 0.35, text)


def box(x, y, w, h, fill=PALE, stroke=ACC_P, r=8, lw=1):
    c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke); c.setLineWidth(lw)
    c.roundRect(x, y, w, h, r, stroke=(1 if stroke else 0), fill=1)


def vbars(cx, base_y, groups, barw=26, gap=10, scale=10, neg=True, valfmt="%s"):
    """groups: list of (label, value, color). Negative values draw downward from base_y."""
    x = cx
    for lab, val, col in groups:
        hh = abs(val) * scale
        by = base_y - hh if neg else base_y
        c.setFillColor(col); c.setStrokeColor(col); c.rect(x, by, barw, hh, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont("SansB", 8)
        c.drawCentredString(x + barw / 2, by - 11, valfmt % val)
        c.setFillColor(MUTED); c.setFont("Sans", 7.5)
        c.drawCentredString(x + barw / 2, base_y + 4, lab)
        x += barw + gap
    return x


def axisline(x0, x1, y):
    c.setStrokeColor(DGRAY); c.setLineWidth(0.8); c.line(x0, y, x1, y)


def lineplot(x, y, w, h, series, xmax, ymin, ymax, xlabel="Semanas"):
    # axes
    c.setStrokeColor(DGRAY); c.setLineWidth(0.8)
    c.line(x, y, x, y + h); c.line(x, y + yfrac(0, ymin, ymax) * h, x + w, y + yfrac(0, ymin, ymax) * h)
    for (pts, col, endlab) in series:
        c.setStrokeColor(col); c.setLineWidth(2)
        path = c.beginPath()
        for i, (px, pv) in enumerate(pts):
            X = x + (px / xmax) * w; Y = y + yfrac(pv, ymin, ymax) * h
            if i == 0:
                path.moveTo(X, Y)
            else:
                path.lineTo(X, Y)
        c.drawPath(path, stroke=1, fill=0)
        lx, lv = pts[-1]
        LX = x + (lx / xmax) * w; LY = y + yfrac(lv, ymin, ymax) * h
        pill(LX + 4, LY - 8, 42, 16, endlab, fill=col, tc=white, size=8, r=3)


def yfrac(v, ymin, ymax):
    return (v - ymin) / (ymax - ymin)


def legend(x, y, items, size=8.5):
    for lab, col in items:
        c.setFillColor(col); c.rect(x, y, 12, 9, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont("Sans", size); c.drawString(x + 16, y + 1, lab)
        x += 24 + pdfmetrics.stringWidth(lab, "Sans", size)


def table(x, y, colw, rows, header=True, rowh=20, fs=8.5, aligns=None):
    n = len(rows); tw = sum(colw)
    yy = y
    for r, row in enumerate(rows):
        if header and r == 0:
            c.setFillColor(DARK); c.rect(x, yy - rowh, tw, rowh, stroke=0, fill=1)
        elif (r % 2 == 0):
            c.setFillColor(PALE2); c.rect(x, yy - rowh, tw, rowh, stroke=0, fill=1)
        xx = x
        for ci, cell in enumerate(row):
            if header and r == 0:
                c.setFillColor(white); c.setFont("SansB", fs)
            else:
                c.setFillColor(INK); c.setFont("SansB" if ci == 0 else "Sans", fs)
            al = (aligns[ci] if aligns else ("l" if ci == 0 else "c"))
            tx = xx + 6 if al == "l" else (xx + colw[ci] - 6 if al == "r" else xx + colw[ci] / 2)
            draw = c.drawString if al == "l" else (c.drawRightString if al == "r" else c.drawCentredString)
            draw(tx, yy - rowh + rowh / 2 - fs * 0.35, str(cell))
            xx += colw[ci]
        yy -= rowh
    c.setStrokeColor(ACC_P); c.setLineWidth(0.8); c.rect(x, yy, tw, y - yy, stroke=1, fill=0)
    cy = y - rowh
    for r in range(1, n):
        c.setStrokeColor(ACC_P); c.setLineWidth(0.5); c.line(x, cy, x + tw, cy); cy -= rowh
    return yy


# ============================ LÁMINAS ======================================
def S1():
    c.setFillColor(DARK); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("SerifB", 70); c.drawCentredString(W / 2, H / 2 + 20, "PEPTIGENE")
    c.setFillColor(ACC_L); c.setFont("SansB", 20); c.drawCentredString(W / 2, H / 2 - 24, "150 años de medicina")
    c.setFillColor(HexColor("#bef7dc")); c.setFont("Sans", 13); c.drawCentredString(W / 2, H / 2 - 50, "1876 · 2026")
    c.setFillColor(HexColor("#9ae6c4")); c.setFont("Sans", 9)
    c.drawCentredString(W / 2, 40, "Recreación informativa · Información y datos: Eli Lilly and Company")
    PN[0] += 1; c.showPage()


def S2():
    c.setFillColor(DARK); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(DARK2); c.setFillAlpha(0.55); c.circle(W - 80, H - 70, 150, stroke=0, fill=1); c.setFillAlpha(1)
    c.setFillColor(white); c.setFont("SerifB", 46)
    c.drawCentredString(W / 2, H / 2 + 6, "Evento para Inversionistas")
    c.drawCentredString(W / 2, H / 2 - 44, "de Lilly · ADA 2026")
    c.setFillColor(ACC_P); c.setFont("Sans", 11)
    c.drawCentredString(W / 2, 40, "Espacio informativo de Peptigene · Fuente: Eli Lilly and Company")
    PN[0] += 1; c.showPage()


def S3():
    titleband("Agenda")
    c.setFillColor(ACC); c.setFont("SansB", 14); c.drawString(48, H - 120, "Introducción")
    c.setFillColor(INK); c.setFont("Sans", 11)
    c.drawString(48, H - 140, "Kenneth Custer, Ph.D., Presidente, Salud Cardiometabólica")
    c.setFillColor(ACC); c.setFont("SansB", 14); c.drawString(48, H - 185, "Actualización de I+D en Salud Cardiometabólica")
    c.setFillColor(INK); c.setFont("Sans", 11)
    c.drawString(48, H - 205, "Thomas Seck, MD, Vicepresidente Sr., Desarrollo de Producto, Salud Cardiometabólica")
    c.drawString(48, H - 221, "Ruth Gimeno, Ph.D., Vicepresidenta de Grupo, Investigación Cardiometabólica")
    c.setFillColor(ACC); c.setFont("SansB", 14); c.drawString(48, H - 266, "Sesión de Preguntas y Respuestas")
    for yy in (H - 155, H - 236):
        c.setStrokeColor(LINEC); c.setLineWidth(0.6); c.line(48, yy, W - 48, yy)
    footer(); c.showPage()


def S4():
    titleband("Disposición de «Safe Harbor» y otra información")
    y = H - 120
    y = para(60, y, "Esta presentación contiene declaraciones prospectivas (forward-looking) basadas en las "
             "expectativas actuales de la dirección, pero los resultados reales podrían diferir de forma "
             "significativa por diversos factores: riesgos e incertidumbres en la I+D farmacéutica; desarrollos "
             "competitivos; acciones regulatorias; litigios e investigaciones; transacciones de desarrollo de "
             "negocio; condiciones comerciales y económicas; la implementación del acuerdo voluntario con el "
             "gobierno de EE. UU. sobre precios y acceso a medicamentos; y cambios en leyes y regulaciones, "
             "incluida la reforma sanitaria.", size=11, maxw=W - 120, lead=16)
    y -= 8
    y = para(60, y, "Para más información sobre los factores que afectan al negocio, consultar el Formulario 10-K "
             "más reciente de la compañía y los Formularios 10-Q y 8-K posteriores presentados ante la SEC. "
             "Estos materiales no buscan promover los productos referidos ni influir en decisiones de "
             "prescripción. La seguridad y eficacia de los agentes en investigación no están establecidas; no hay "
             "garantía de aprobación regulatoria ni de disponibilidad comercial.", size=11, maxw=W - 120, lead=16)
    y -= 6
    para(60, y, "La compañía no asume obligación de actualizar las declaraciones prospectivas salvo lo requerido "
         "por la ley.", font="SansB", size=11, maxw=W - 120, lead=16)
    footer(); c.showPage()


def S5():
    titleband("Necesidad no cubierta significativa")
    c.setFillColor(DARK); c.setFont("SansB", 13)
    c.drawString(48, H - 112, "La obesidad es una enfermedad de origen biológico vinculada a más de 200 condiciones.")
    # tres círculos de métricas
    data = [("100 millones", "adultos en EE. UU. que se estima tienen obesidad hoy"),
            ("~2 mil millones", "personas afectadas por obesidad para 2035 a nivel global")]
    xs = [60, 300]
    for (num, cap), x in zip(data, xs):
        c.setStrokeColor(ACC); c.setLineWidth(2); c.circle(x + 110, H - 250, 95, stroke=1, fill=0)
        c.setFillColor(DARK); c.setFont("SansB", 24); c.drawCentredString(x + 110, H - 250, num)
        yy = H - 300
        for ln in wrap(cap, "Sans", 9.5, 190):
            c.setFillColor(MUTED); c.setFont("Sans", 9.5); c.drawCentredString(x + 110, yy, ln); yy -= 12
    # bloque destacado derecha
    box(620, 150, 300, 250, fill=DARK, stroke=None, r=12)
    c.setFillColor(white); c.setFont("SansB", 13); c.drawCentredString(770, 350, "MENOS DE")
    c.setFont("SansB", 54); c.drawCentredString(770, 295, "1 de 10")
    yy = 250
    for ln in wrap("personas que podrían beneficiarse de un GLP-1 lo están tomando actualmente en EE. UU.", "Sans", 11, 250):
        c.setFillColor(ACC_P); c.setFont("Sans", 11); c.drawCentredString(770, yy, ln); yy -= 15
    footer(); c.showPage()


def S6():
    titleband("Un año de avances significativos desde la ADA 2025")
    cols = [
        ("Zepbound / Mounjaro", ["SURPASS-CVOT positivo, indicación esperada 2026",
                                 "SURMOUNT-MAINTAIN positivo",
                                 "Líder global y superioridad clínica frente a hasta 2.4 mg de semaglutida (peso y HbA1c, DT2)"]),
        ("Foundayo (orforglipron)", ["7 ensayos de registro Fase 3 positivos",
                                     "6 programas Fase 3 adicionales en curso",
                                     "Superioridad clínica frente a competidores orales en A1c y peso (DT2)"]),
        ("Retatrutida", ["3 lecturas Fase 3 positivas, 4 más en 2026",
                         "Envío de obesidad, OA y AOS planeado en 2026",
                         "Potencial de pérdida de peso potente"]),
        ("Eloralintida", ["Fase 2 positiva e inicio de 5 ensayos Fase 3",
                          "Datos Fase 2 con tirzepatida en 2S 2026",
                          "Eficacia tipo incretina con mejor tolerabilidad GI"]),
    ]
    x = 40; cw = 218
    for name, items in cols:
        box(x, 230, cw - 12, 190, fill=PALE, stroke=ACC_P, r=8)
        c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(x + 10, 398, name)
        yy = 378
        yy = bullets(x + 10, yy, items, size=8.5, maxw=cw - 24, lead=11, gap=4)
        x += cw
    # footer metrics
    for (num, lab, xx) in [("Foundayo", "NUEVO LANZAMIENTO", 120), ("12", "LECTURAS FASE 3 POSITIVAS", 460),
                           ("11", "NUEVOS INICIOS FASE 3", 760)]:
        c.setFillColor(ACC); c.setFont("SansB", 26); c.drawCentredString(xx, 150, num)
        c.setFillColor(DARK); c.setFont("SansB", 10); c.drawCentredString(xx, 128, lab)
    c.setFillColor(MUTED); c.setFont("Sans", 7.5)
    c.drawString(40, 95, "WM=control de peso; T2D/DT2=diabetes tipo 2; OA=osteoartritis; OSA/AOS=apnea obstructiva del sueño; GI=gastrointestinal.")
    footer(); c.showPage()


def S7(): divider(["Foundayo", "Actualización del desarrollo"]); c.showPage()


def S8():
    titleband("Foundayo — Panorama del desarrollo", "Datos en ADA 2026")
    trials = ["ACHIEVE-1: vs placebo, monoterapia", "ACHIEVE-2: vs dapagliflozina, combo con metformina",
              "ACHIEVE-3: vs semaglutida oral, combo con metformina",
              "ACHIEVE-4: vs insulina glargina, seguridad CV, hasta 3 orales",
              "ACHIEVE-5: vs placebo, combo con insulina", "ATTAIN-1: vs placebo, obesidad sin DT2",
              "ATTAIN-2: vs placebo, obesidad con DT2"]
    y = H - 110
    for t in trials:
        pill(48, y - 4, 14, 14, "✓", fill=ACC, tc=white, size=9, r=3)
        c.setFillColor(INK); c.setFont("Sans", 10.5); c.drawString(70, y, t); y -= 26
    box(620, 250, 300, 150, fill=PALE2, stroke=ACC_P)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(636, 382, "Envíos esperados")
    para(636, 360, "EE. UU.: DT2 2T 2026; obesidad aprobada. Internacional: presentado en 45 países para DT2 y obesidad.",
         size=9.5, maxw=270, lead=13)
    box(620, 95, 300, 140, fill=PALE2, stroke=ACC_P)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(636, 218, "Ensayos adicionales")
    para(636, 198, "Mantenimiento 4T 2025 · AOS 4T 2026 · Hipertensión 2027 · Dolor OA 2028 · Incontinencia "
         "urinaria 2028 · Enf. arterial periférica 2028 · Outcomes 2031.", size=9.5, maxw=270, lead=13)
    footer(); c.showPage()


def S9():
    titleband("Mejora consistente de HbA1c en los ensayos")
    c.setFillColor(DARK); c.setFont("SansB", 11); c.drawString(48, H - 100, "Cambio desde el inicio en HbA1c (%)")
    rows = [["Ensayo (comparador, sem, basal)", "Comp.", "2.5 mg", "9.0 mg", "17.2 mg"],
            ["ACHIEVE-1 (placebo, 40s, 8.0%)", "−0.1", "−1.3", "−1.6", "−1.5"],
            ["ACHIEVE-2 (dapagliflozina, 40s, 8.1%)", "−0.8", "−1.3", "−1.7", "−1.7"],
            ["ACHIEVE-3 (semaglutida oral, 52s, 8.3%)", "−1.1 / −1.4", "—", "−1.9", "−2.2"],
            ["ACHIEVE-4 (insulina glargina, 52s, 8.2%)", "−1.0", "—", "MTD −1.6", "—"],
            ["ACHIEVE-5 (placebo, 40s, 8.5%)", "−0.8", "−1.5", "−2.1", "−1.9"],
            ["ATTAIN-2 (obesidad, placebo, 72s, 8.1%)", "−0.1", "5.5 mg −1.3", "−1.6", "−1.8"]]
    table(48, H - 115, [320, 110, 110, 100, 100], rows, rowh=24, fs=9)
    c.setFillColor(MUTED); c.setFont("Sans", 7.5)
    c.drawString(48, 70, "Los datos de la etiqueta de orforglipron provienen de ensayos con cápsula; las dosis mostradas "
                 "son en comprimido (exposición comparable). MTD = dosis máxima tolerada.")
    footer(); c.showPage()


def S10():
    titleband("Foundayo — Pérdida de peso en ACHIEVE-3")
    c.setFillColor(DARK); c.setFont("SansB", 11); c.drawString(48, H - 100, "Cambio desde el inicio en peso corporal (%)")
    # barras hacia abajo
    base = H - 150
    axisline(60, 520, base)
    vbars(80, base, [("Sema 7 mg", -3.7, GRAYBAR), ("Sema 14 mg", -5.3, DGRAY),
                     ("Foundayo 9 mg", -6.7, ACC_L), ("Foundayo 17.2 mg", -9.2, ACC)],
          barw=70, gap=40, scale=22, valfmt="%.1f%%")
    box(600, 170, 320, 210, fill=PALE, stroke=ACC_P)
    c.setFillColor(ACC); c.setFont("SansB", 13); c.drawString(616, 360, "Puntos clave")
    para(616, 336, "ACHIEVE-3 es el único ensayo head-to-head entre Foundayo y semaglutida oral.", size=10.5, maxw=290, lead=14)
    para(616, 280, "Foundayo 17.2 mg logró un 74% más de pérdida de peso relativa frente a semaglutida oral 14 mg.",
         font="SansB", size=10.5, maxw=290, lead=14)
    footer(); c.showPage()


def S11():
    titleband("Foundayo — Perfil de pérdida de peso en ATTAIN-1 y -2")
    base = H - 150
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(70, H - 110, "ATTAIN-1")
    axisline(60, 300, base)
    vbars(70, base, [("PBO", -0.9, GRAYBAR), ("5.5", -7.8, ACC_L), ("9.0", -9.3, ACC), ("17.2", -12.4, DARK)],
          barw=42, gap=14, scale=16, valfmt="%.1f%%")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(330, H - 110, "ATTAIN-2")
    axisline(320, 540, base)
    vbars(330, base, [("PBO", -2.2, GRAYBAR), ("5.5", -5.5, ACC_L), ("9.0", -7.8, ACC), ("17.2", -10.5, DARK)],
          barw=42, gap=14, scale=16, valfmt="%.1f%%")
    rows = [["Características", "ATTAIN-1", "ATTAIN-2"],
            ["Participantes", "3,127", "1,613"], ["Mujeres, %", "64%", "47%"],
            ["Peso", "103.2 kg", "101.4 kg"], ["IMC", "37.0", "35.6"],
            ["Diabetes tipo 2", "No", "Sí"]]
    table(600, H - 110, [150, 90, 90], rows, rowh=22, fs=9)
    footer(); c.showPage()


def S12():
    titleband("Foundayo y Zepbound — Mantenimiento de peso")
    panels = [("Wegovy MTD → Foundayo MTD", "~18 kg mantenidos", [("Previo", 113.5, ACC_P), ("72s Wegovy", 95.0, GRAYBAR), ("+52s Foundayo", 95.9, ACC)]),
              ("Zepbound MTD → Foundayo MTD", "~20 kg mantenidos", [("Previo", 115.8, ACC_P), ("72s Zepbound", 90.9, DARK), ("+52s Foundayo", 95.9, ACC)]),
              ("Zepbound MTD → Zepbound 5 mg", "~19 kg mantenidos", [("Previo", 113.4, ACC_P), ("60s Zepbound", 89.0, DARK), ("+52s Zep 5 mg", 94.6, HexColor("#3f1d1d"))])]
    x = 40
    for title, note, bars in panels:
        pill(x, H - 118, 280, 26, "", fill=DARK)
        c.setFillColor(white); c.setFont("SansB", 10)
        for i, ln in enumerate(wrap(title, "SansB", 10, 260)):
            c.drawCentredString(x + 140, H - 106 - i * 11, ln)
        c.setFillColor(DARK); c.setFont("SansB", 11); c.drawCentredString(x + 140, H - 150, note)
        bx = x + 30; base = 120
        for lab, val, col in bars:
            hh = (val - 80) * 2.6
            c.setFillColor(col); c.rect(bx, base, 52, hh, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont("SansB", 8); c.drawCentredString(bx + 26, base + hh + 4, "%.1f" % val)
            c.setFillColor(MUTED); c.setFont("Sans", 7)
            for i, ln in enumerate(wrap(lab, "Sans", 7, 60)):
                c.drawCentredString(bx + 26, base - 12 - i * 8, ln)
            bx += 78
        x += 300
    pill(40, 70, W - 80, 24, "Orforglipron ayudó a mantener la pérdida de peso lograda con la terapia inyectable inicial",
         fill=DARK, size=11)
    footer(); c.showPage()


def S13():
    titleband("Foundayo — Perfil clínico")
    pill(48, H - 112, 420, 24, "Eficacia consistente y clínicamente significativa", fill=DARK, size=11)
    pill(492, H - 112, 420, 24, "Seguridad y tolerabilidad", fill=DARK, size=11)
    L = [("2.2%", "Reducción de HbA1c con Foundayo 17.2 mg (ACHIEVE-3)"),
         ("12.4%", "Pérdida de peso con Foundayo 17.2 mg (ATTAIN-1)"),
         ("95%", "Reducción de peso mantenida con Foundayo MTD tras cambiar de semaglutida inyectable")]
    y = H - 150
    for num, cap in L:
        box(48, y - 46, 420, 56, fill=PALE, stroke=ACC_P)
        c.setFillColor(ACC); c.setFont("SansB", 22); c.drawString(62, y - 30, num)
        para(150, y - 10, cap, size=9.5, maxw=300, lead=12)
        y -= 70
    R = ["Seguridad y tolerabilidad consistentes con la clase de incretinas",
         "Los eventos adversos más comunes son gastrointestinales, mayormente leves a moderados y transitorios",
         "Discontinuaciones por EA del 4–12% en ACHIEVE y ATTAIN"]
    y = H - 160
    for cap in R:
        box(492, y - 36, 420, 46, fill=PALE2, stroke=ACC_P)
        para(506, y - 10, cap, size=10, maxw=395, lead=13); y -= 60
    pill(48, 70, W - 96, 24, "Datos adicionales de ACHIEVE-2, -3 y -5 se compartirán en el Simposio de la ADA del lunes 8 de junio",
         fill=DARK, size=10.5)
    footer(); c.showPage()


def S14(): divider(["Retatrutida", "TRANSCEND-T2D-1 y TRIUMPH-1"]); c.showPage()


def S15():
    titleband("Retatrutida — Programas de desarrollo global", "Datos en ADA 2026")
    trials = ["TRIUMPH-1: obesidad con subgrupos de AOS y OA", "TRIUMPH-2: obesidad con DT2, subgrupo AOS",
              "TRIUMPH-3: obesidad Clase II–III con ECV ± DT2", "TRIUMPH-4: obesidad con OA",
              "TRANSCEND-T2D-1: monoterapia", "TRANSCEND-T2D-2: vs semaglutida + metformina",
              "TRANSCEND-T2D-3: combinado con insulina basal"]
    y = H - 110
    for t in trials:
        c.setFillColor(ACC); c.setFont("SansB", 10); c.drawString(48, y, "■")
        c.setFillColor(INK); c.setFont("Sans", 10.5); c.drawString(66, y, t); y -= 24
    box(620, 250, 300, 140, fill=HexColor("#dfe7e3"), stroke=ACC_P)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(636, 372, "Posibles envíos")
    para(636, 352, "Obesidad, OA y AOS: 2S 2026. DT2: 1S 2027.", size=10, maxw=270, lead=13)
    box(620, 95, 300, 140, fill=PALE2, stroke=ACC_P)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawString(636, 218, "Ensayos adicionales")
    para(636, 198, "H2H vs tirzepatida 2027 · dolor lumbar crónico 2027 · dosificación 2027 · escalado 2028 · "
         "mantenimiento 2028 · outcomes 2029 · MASLD de alto riesgo 2030.", size=9.3, maxw=270, lead=12)
    footer(); c.showPage()


def S16():
    titleband("TRANSCEND-T2D-1 — Cambio de peso y HbA1c")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(70, H - 108, "HbA1c (%) · basal 7.9%")
    base = H - 150
    axisline(60, 300, base)
    vbars(70, base, [("PBO", -0.8, GRAYBAR), ("4 mg", -1.7, ACC_P), ("9 mg", -2.0, ACC), ("12 mg", -1.9, DARK)],
          barw=42, gap=14, scale=70, valfmt="%.1f")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(340, H - 108, "Peso corporal (%) · basal 96.9 kg")
    axisline(330, 560, base)
    vbars(340, base, [("PBO", -2.5, GRAYBAR), ("4 mg", -11.5, ACC_P), ("9 mg", -15.5, ACC), ("12 mg", -16.8, DARK)],
          barw=42, gap=14, scale=11, valfmt="%.1f%%")
    pill(600, 180, 320, 150, "", fill=PALE, stroke=None) if False else box(600, 180, 320, 150, fill=PALE, stroke=ACC_P)
    para(616, 300, "Retatrutida ofreció un fuerte control glucémico con una pérdida de peso sustancial. Los tipos "
         "de eventos adversos fueron consistentes con ensayos de otras terapias basadas en incretinas.",
         size=10.5, maxw=295, lead=15)
    footer(); c.showPage()


def S17():
    titleband("TRIUMPH-1 — Panorama del estudio")
    pill(48, H - 112, 430, 24, "Diseño de ensayo tipo «basket»", fill=DARK, size=11)
    box(60, 180, 400, 190, fill=PALE, stroke=ACC_P)
    c.setFillColor(DARK); c.setFont("SansB", 12); c.drawCentredString(260, 350, "Control de peso · N = 2,339")
    box(80, 210, 180, 90, fill=DARK, stroke=None)
    c.setFillColor(white); c.setFont("SansB", 11); c.drawCentredString(170, 265, "Canasta dolor"); c.drawCentredString(170, 250, "OA rodilla"); c.drawCentredString(170, 232, "N = 574")
    box(285, 210, 150, 90, fill=ACC, stroke=None)
    c.setFillColor(white); c.setFont("SansB", 11); c.drawCentredString(360, 258, "Canasta AOS"); c.drawCentredString(360, 238, "N = 243")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawCentredString(260, 160, "→ Addendum de extensión · N = 532")
    pill(500, H - 112, 412, 24, "Endpoints primarios", fill=DARK, size=11)
    eps = [("Control de peso", "Cambio % de peso corporal en semana 80"),
           ("Dolor de OA de rodilla", "Cambio en la subescala de dolor WOMAC en semana 80"),
           ("AOS", "Cambio en el IAH en semana 80"),
           ("Extensión", "Cambio % de peso corporal en semana 104")]
    y = H - 155
    for a, b in eps:
        box(500, y - 30, 412, 40, fill=PALE2, stroke=ACC_P)
        c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(514, y - 10, a)
        c.setFillColor(INK); c.setFont("Sans", 9.5); c.drawString(660, y - 10, b); y -= 48
    footer(); c.showPage()


def S18():
    titleband("TRIUMPH-1 — Cambio de peso corporal", "Resultado primario · basal 112.7 kg")
    base = H - 150
    axisline(60, 520, base)
    vbars(90, base, [("PBO", -2.2, GRAYBAR), ("4 mg", -19.0, ACC_P), ("9 mg", -25.9, ACC), ("12 mg", -28.3, DARK)],
          barw=72, gap=38, scale=8.5, valfmt="%.1f%%")
    box(600, 150, 320, 230, fill=PALE, stroke=ACC_P)
    c.setFillColor(ACC); c.setFont("SansB", 13); c.drawString(616, 360, "Puntos clave")
    y = 335
    for t in ["Reducción de peso clínicamente significativa para casi todos los participantes",
              "La dosis de 12 mg logró una pérdida de peso potente, a un nivel asociado con la cirugía bariátrica",
              "Mejoras significativas en factores clave de riesgo cardiovascular"]:
        y = para(616, y, t, size=10, maxw=290, lead=13) - 8
    footer(); c.showPage()


def S19():
    titleband("TRIUMPH-1 — Cambio de peso", "Addendum de extensión · basal 121.7 kg")
    base = H - 150
    axisline(60, 520, base)
    vbars(90, base, [("PBO", -19.2, GRAYBAR), ("4 mg", -27.9, ACC_P), ("9 mg", -29.5, ACC), ("12 mg", -30.3, DARK)],
          barw=72, gap=38, scale=8.0, valfmt="%.1f%%")
    box(600, 160, 320, 210, fill=PALE, stroke=ACC_P)
    c.setFillColor(ACC); c.setFont("SansB", 13); c.drawString(616, 350, "Puntos clave")
    y = 325
    for t in ["532 participantes con IMC basal ≥ 35 continuaron con retatrutida MTD por 24 semanas adicionales",
              "Los participantes con retatrutida 12 mg perdieron en promedio 85 lb (30.3%)"]:
        y = para(616, y, t, size=10.5, maxw=290, lead=14) - 10
    footer(); c.showPage()


def S20():
    titleband("TRIUMPH-1 — Logro de umbrales de IMC y pérdida de peso")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(70, H - 108, "Participantes que alcanzan objetivos de IMC (%)")
    base = H - 160
    axisline(60, 470, base)
    g1 = [("8", 8), ("40", 40), ("60", 60), ("65", 65)]
    g2 = [("1", 1), ("16", 16), ("29", 29), ("33", 33)]
    cols = [GRAYBAR, ACC_P, ACC, DARK]
    x = 80
    for grp, title in [(g1, "IMC <30"), (g2, "IMC <25")]:
        for (lab, v), col in zip(grp, cols):
            hh = v * 1.5
            c.setFillColor(col); c.rect(x, base, 26, hh, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont("SansB", 8); c.drawCentredString(x + 13, base + hh + 3, lab)
            x += 30
        c.setFillColor(MUTED); c.setFont("Sans", 9); c.drawCentredString(x - 64, base - 12, title); x += 40
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(540, H - 108, "Umbrales de pérdida de peso (%)")
    x = 550
    for grp, title in [([("1", 1), ("15", 15), ("38", 38), ("45", 45)], ">30% reducción"),
                       ([("0", 0), ("6", 6), ("21", 21), ("27", 27)], ">35% reducción")]:
        for (lab, v), col in zip(grp, cols):
            hh = v * 1.5
            c.setFillColor(col); c.rect(x, base, 26, hh, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont("SansB", 8); c.drawCentredString(x + 13, base + hh + 3, lab)
            x += 30
        c.setFillColor(MUTED); c.setFont("Sans", 9); c.drawCentredString(x - 64, base - 12, title); x += 40
    legend(300, 95, [("Placebo", GRAYBAR), ("4 mg", ACC_P), ("9 mg", ACC), ("12 mg", DARK)])
    pill(40, 60, W - 80, 22, "El 65% con 12 mg alcanzó un IMC <30 y el 33% un IMC <25 — niveles asociados con la cirugía bariátrica",
         fill=DARK, size=10)
    footer(); c.showPage()


def S21():
    titleband("Retatrutida 4 mg — Perfil de eficacia", "Comparación indirecta")
    rows = [["Compuesto (ref.)", "Pérdida de peso", "Tiempo a dosis", "Discontinuación por EA"],
            ["Retatrutida 4 mg", "19% (80 sem)", "4 sem (1 paso)", "4%"],
            ["Tirzepatida 15 mg", "23% (72 sem)", "20 sem (5 pasos)", "6%"],
            ["Semaglutida 2.4 mg", "17% (68 sem)", "16 sem (4 pasos)", "7%"]]
    table(48, H - 115, [220, 180, 170, 220], rows, rowh=30, fs=10)
    box(620, 150, 300, 220, fill=PALE, stroke=ACC_P)
    c.setFillColor(ACC); c.setFont("SansB", 12); c.drawString(636, 348, "Puntos clave")
    y = 324
    for t in ["19% de pérdida de peso con 4 mg de retatrutida",
              "Dosis objetivo en 4 semanas tras un solo escalado",
              "Discontinuación por EA similar a placebo"]:
        y = para(636, y, t, size=10, maxw=270, lead=13) - 8
    footer(); c.showPage()


def S22():
    titleband("TRIUMPH-1 — Resultados de OA y AOS", "Semana 80")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(70, H - 108, "WOMAC dolor (%) · basal 5.97")
    base = H - 160
    axisline(60, 300, base)
    vbars(70, base, [("PBO", -38, GRAYBAR), ("4", -61, ACC_P), ("9", -70, ACC), ("12", -73, DARK)],
          barw=42, gap=14, scale=2.6, valfmt="%d%%")
    c.setFillColor(DARK); c.setFont("SansB", 10); c.drawString(340, H - 108, "IAH (%) · basal 58.6/h")
    axisline(330, 560, base)
    vbars(340, base, [("PBO", -16, GRAYBAR), ("4", -44, ACC_P), ("9", -61, ACC), ("12", -58, DARK)],
          barw=42, gap=14, scale=2.6, valfmt="%d%%")
    box(600, 165, 320, 200, fill=PALE, stroke=ACC_P)
    y = 335
    for t in ["TRIUMPH-1 completa estudios de registro para dolor de OA de rodilla",
              "Más del 70% de reducción del WOMAC en 9 y 12 mg",
              "Más del 60% de reducción de eventos de IAH con la dosis de 9 mg"]:
        y = para(616, y, t, size=10, maxw=290, lead=13) - 8
    footer(); c.showPage()


def S23():
    titleband("TRIUMPH-1 — Seguridad y tolerabilidad")
    rows = [["Eventos adversos emergentes (%)", "Placebo", "Reta 4 mg", "Reta 9 mg", "Reta 12 mg"],
            ["Náuseas", "15", "29", "38", "42"], ["Diarrea", "13", "25", "34", "32"],
            ["Estreñimiento", "11", "24", "26", "26"], ["Vómitos", "5", "11", "23", "25"],
            ["Infección respiratoria alta", "12", "14", "12", "13"], ["Disestesia", "1", "5", "12", "13"],
            ["Infección urinaria", "5", "8", "9", "8"], ["Discontinuación por EA", "5", "4", "7", "11"]]
    table(48, H - 110, [260, 120, 120, 120, 120], rows, rowh=22, fs=9)
    footer(); c.showPage()


def S24(): divider(["Eloralintida"]); c.showPage()


def S25():
    titleband("Eloralintida — Perfil distintivo", "SARA: agonista selectivo del receptor de amilina")
    para(48, H - 110, "Perfil molecular único: receptores CTR (calcitonina), AmyR1 (CTR+RAMP1), AmyR2 (CTR+RAMP2) "
         "y AmyR3 (CTR+RAMP3). Esqueleto peptídico más cercano a la amilina que a la calcitonina; selectiva por "
         "AmyR1 frente a CTR y AmyR3.", size=10.5, maxw=520, lead=15)
    pill(600, H - 112, 312, 24, "Farmacocinética optimizada", fill=DARK, size=11)
    fc = [("~2 semanas", "vida media de eliminación"), ("~2 días", "tiempo a concentración máxima"),
          ("~1.4", "pico-valle en estado estacionario")]
    y = H - 150
    for num, cap in fc:
        box(600, y - 46, 312, 56, fill=PALE, stroke=ACC_P)
        c.setFillColor(ACC); c.setFont("SansB", 22); c.drawString(616, y - 30, num)
        c.setFillColor(INK); c.setFont("Sans", 10); c.drawString(730, y - 24, cap); y -= 70
    pill(40, 60, W - 80, 24, "Eloralintida es al menos 10× más selectiva por AMY1R frente a AMY3R y CTR", fill=DARK, size=11)
    footer(); c.showPage()


def S26():
    titleband("Eloralintida — Datos Fase 2 de monoterapia", "Peso basal 109 kg")
    base = H - 160
    axisline(60, 300, base)
    vbars(80, base, [("Placebo", -0.4, GRAYBAR), ("3 mg", -12.4, ACC_L), ("3/6/9 mg", -16.4, ACC)],
          barw=56, gap=24, scale=12, valfmt="%.1f%%")
    rows = [["Eventos adversos", "PBO", "3 mg", "3/6/9 mg"],
            ["Náuseas", "14%", "13%", "25%"], ["Vómitos", "0%", "0%", "2%"],
            ["Diarrea", "10%", "9%", "17%"], ["Estreñimiento", "6%", "17%", "8%"], ["Fatiga", "12%", "13%", "21%"]]
    table(360, H - 112, [150, 80, 80, 90], rows, rowh=22, fs=9)
    box(680, 150, 240, 230, fill=PALE, stroke=ACC_P)
    y = 350
    for t in ["3 mg logra 12.4% de pérdida con tolerabilidad tipo placebo y sin titulación",
              "16.4% en la dosis más alta, sin evidencia de meseta", "Seguridad y tolerabilidad GI favorables"]:
        y = para(696, y, t, size=9.5, maxw=215, lead=12) - 8
    footer(); c.showPage()


def S27():
    titleband("Eloralintida — Programa de desarrollo global", "SARA")
    trials = ["ENLIGHTEN-1: vs placebo, sin DT2, monoterapia", "ENLIGHTEN-2: vs placebo, con DT2, orales permitidos",
              "ENLIGHTEN-3: vs placebo, con apnea obstructiva del sueño", "ENLIGHTEN-4: vs placebo, con dolor de OA de rodilla",
              "ENLIGHTEN-6: vs placebo, complemento a terapia con incretina"]
    y = H - 120
    for t in trials:
        pill(48, y - 4, 460, 26, "", fill=ACC); c.setFillColor(white); c.setFont("SansB", 10); c.drawString(62, y + 3, t)
        y -= 40
    box(600, 160, 320, 230, fill=PALE, stroke=ACC_P)
    c.setFillColor(ACC); c.setFont("SansB", 13); c.drawString(616, 368, "Puntos clave")
    y = 344
    for t in ["Iniciados 5 ensayos Fase 3 en obesidad este año",
              "Datos Fase 2 en combinación con tirzepatida esperados en 2S 2026",
              "Opción no incretina con potencial de mayor simplicidad y tolerabilidad"]:
        y = para(616, y, t, size=10, maxw=290, lead=13) - 10
    footer(); c.showPage()


def S28():
    titleband("Portafolio innovador para necesidades diversas de pacientes")
    pill(40, H - 112, 560, 24, "Áreas clave de oportunidad más allá de Zepbound y Foundayo", fill=DARK, size=11)
    tiles = ["Mayor pérdida de peso", "Mejor tolerabilidad", "Frecuencia de inyección", "Agonistas dobles y triples orales",
             "Beneficios metabólicos", "Beneficios de masa magra", "Titulación mínima", "Acción ultra-prolongada"]
    x, y = 40, H - 150; i = 0
    for t in tiles:
        box(x, y - 44, 130, 48, fill=PALE, stroke=ACC_P)
        c.setFillColor(DARK); c.setFont("SansB", 8.5)
        for k, ln in enumerate(wrap(t, "SansB", 8.5, 118)):
            c.drawCentredString(x + 65, y - 18 - k * 10, ln)
        i += 1; x += 140
        if i % 4 == 0:
            x = 40; y -= 58
    for t, xx in [("Adicciones", 110), ("Neuropsiquiatría", 300), ("Inflamación", 490)]:
        box(xx - 70, 110, 140, 36, fill=PALE2, stroke=ACC_P)
        c.setFillColor(DARK); c.setFont("SansB", 9); c.drawCentredString(xx, 124, t)
    # Lanzamientos
    pill(650, H - 112, 262, 24, "Lanzamientos de Lilly", fill=DARK, size=11)
    for yy, (yr, pr) in zip(range(0, 7), [("2022", "Mounjaro"), ("2023", "Zepbound"), ("2026", "Foundayo"),
                                          ("2027", "Retatrutida"), ("2028+", "Eloralintida · Brenipatida")]):
        Y = H - 150 - yy * 36
        c.setFillColor(ACC); c.circle(666, Y + 4, 3, stroke=0, fill=1)
        c.setFillColor(DARK); c.setFont("SansB", 11); c.drawString(680, Y, yr)
        c.setFillColor(INK); c.setFont("Sans", 10.5); c.drawString(740, Y, pr)
    footer(); c.showPage()


def S29():
    titleband("Lilly posicionada para un liderazgo sostenido")
    heads = ["Portafolio líder de mercado", "Elevando el estándar con Retatrutida y Eloralintida", "Invirtiendo para el futuro"]
    cols = [["Zepbound #1 en obesidad", "Mounjaro #1 en diabetes", "Foundayo nueva opción oral"],
            ["30% de pérdida de peso", "Eficacia convincente, escalado mínimo", "Opciones no incretina con mejor tolerabilidad"],
            ["Nuevos mecanismos", "Opciones orales y de acción ultra-prolongada", "Indicaciones adicionales"]]
    x = 40
    for h, items in zip(heads, cols):
        pill(x, H - 118, 280, 40, "", fill=DARK)
        c.setFillColor(white); c.setFont("SansB", 10)
        for i, ln in enumerate(wrap(h, "SansB", 10, 260)):
            c.drawCentredString(x + 140, H - 100 - i * 11, ln)
        y = H - 160
        for it in items:
            box(x, y - 44, 280, 52, fill=PALE, stroke=ACC_P)
            para(x + 14, y - 14, it, size=10, maxw=255, lead=13); y -= 64
        x += 300
    pill(40, 70, W - 80, 26, "Potencial significativo para mejorar la salud humana", fill=DARK, size=12)
    footer(); c.showPage()


def S30():
    titleband("Panel de Preguntas y Respuestas")
    people = [("Kenneth Custer, Ph.D.", "Vicepresidente Ejecutivo y Presidente, Lilly Cardiometabolic Health"),
              ("Thomas Seck, M.D.", "Vicepresidente Sr., Desarrollo de Producto, Salud Cardiometabólica"),
              ("Ruth Gimeno, Ph.D.", "Vicepresidenta de Grupo, Investigación Cardiometabólica"),
              ("Mike Czapar", "Vicepresidente Sr., Relaciones con Inversionistas")]
    x = 60
    for name, role in people:
        c.setFillColor(PALE); c.setStrokeColor(ACC); c.setLineWidth(2); c.circle(x + 90, H - 190, 52, stroke=1, fill=1)
        c.setFillColor(ACC); c.rect(x + 60, H - 250, 60, 3, stroke=0, fill=1)
        c.setFillColor(DARK); c.setFont("SansB", 11)
        for i, ln in enumerate(wrap(name, "SansB", 11, 180)):
            c.drawCentredString(x + 90, H - 270 - i * 13, ln)
        yy = H - 270 - 13 * len(wrap(name, "SansB", 11, 180)) - 4
        for ln in wrap(role, "Sans", 8.5, 180):
            c.setFillColor(MUTED); c.setFont("Sans", 8.5); c.drawCentredString(x + 90, yy, ln); yy -= 11
        x += 210
    footer(); c.showPage()


def S31():
    titleband("Marcas registradas")
    para(60, H - 130, "Todas las marcas y nombres comerciales referidos en esta presentación son propiedad de la "
         "compañía o, en la medida en que se mencionen marcas o nombres de otras empresas, propiedad de sus "
         "respectivos titulares. Por conveniencia, se omiten los símbolos ® y ™, pero ello no debe interpretarse "
         "como que la compañía o los titulares renunciarán a sus derechos. No se pretende que el uso o la mención "
         "de marcas de otras empresas implique relación, respaldo o patrocinio.", size=11, maxw=W - 120, lead=17)
    footer(); c.showPage()


for fn in [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16,
           S17, S18, S19, S20, S21, S22, S23, S24, S25, S26, S27, S28, S29, S30, S31]:
    fn()
c.save()
print("OK ->", OUT, "· páginas:", PN[0])

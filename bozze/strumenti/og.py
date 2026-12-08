#!/usr/bin/env python3
"""Immagine social 1200x630 per un post. Uso: python3 og.py <slug> "<kicker>" "<titolo con <span>>" <motivo>
motivi: parabola | disequazione | moto | interi | potenze | multipli | divisibilita"""
import sys, subprocess, pathlib, json, tempfile
QUI = pathlib.Path(__file__).resolve().parent
R = QUI.parents[1]
slug, kicker, titolo, motivo = sys.argv[1:5]
assi = motivo not in ("interi", "potenze", "multipli", "divisibilita", "fattori", "espressioni", "frazioni", "unita", "scala10", "incertezza", "scalini", "densita", "vettore", "somma-vettori", "componenti", "prodotti", "percento", "proporzione", "grandezze", "insieme", "venn", "peso", "molla", "connettivi", "quantificatori", "attrito", "vincolo", "punto", "piano", "monomi", "polinomi", "momento", "coppia", "quadrato", "cubo", "baricentro", "leve", "divisione", "ruffini", "corpo-rigido", "raccoglimento", "scompongo", "stevin", "pascal", "trinomio", "mcdpoli", "vasi", "archimede", "frazalg")   # assi cartesiani solo per i grafici di funzione

def path(f, x0, x1, step=0.05, ylim=12):
    d, x = "", x0
    while x <= x1 + 1e-9:
        y = -f(x)
        if abs(y) <= ylim:
            d += ("L" if d else "M") + f"{x:.2f} {y:.2f}"
        x += step
    return d

if motivo == "parabola":
    f = lambda x: x * x - 4 * x + 3
    corpo = (f'<path d="{path(f,-6,8)}" fill="none" stroke="#F2811D" stroke-width=".16" stroke-linecap="round"/>'
             '<circle cx="2" cy="1" r=".26" fill="#7C6CF9" stroke="#050B18" stroke-width=".08"/>'
             '<circle cx="1" cy="0" r=".3" fill="#22D3EE" stroke="#050B18" stroke-width=".08"/><circle cx="3" cy="0" r=".3" fill="#22D3EE" stroke="#050B18" stroke-width=".08"/>')
    vb = "-6 -10 12 20"
elif motivo == "disequazione":
    f = lambda x: x * x - x - 6
    corpo = ('<path d="M-6 0H-2M3 0H6" stroke="#22D3EE" stroke-width=".42" stroke-linecap="round"/>'
             f'<path d="{path(f,-6,6)}" fill="none" stroke="#F2811D" stroke-width=".16" stroke-linecap="round"/>'
             '<circle cx="-2" cy="0" r=".3" fill="#050B18" stroke="#22D3EE" stroke-width=".12"/><circle cx="3" cy="0" r=".3" fill="#050B18" stroke="#22D3EE" stroke-width=".12"/>')
    vb = "-6 -10 12 20"
elif motivo == "interi":
    # retta dei numeri interi da -5 a 5, con tre punti (opposti e zero)
    tacche = "".join(f'<path d="M{x} -.35V.35" stroke="rgba(255,255,255,.6)" stroke-width=".07"/>' for x in range(-5, 6))
    corpo = (tacche + '<path d="M-6 0H6" stroke="#F2811D" stroke-width=".12"/>'
             '<path d="M-3 -1.1Q0 -3.4 3 -1.1" fill="none" stroke="#7C6CF9" stroke-width=".1" stroke-dasharray=".3 .2"/>'
             '<circle cx="-3" cy="0" r=".32" fill="#22D3EE" stroke="#050B18" stroke-width=".08"/><circle cx="3" cy="0" r=".32" fill="#22D3EE" stroke="#050B18" stroke-width=".08"/>'
             '<circle cx="0" cy="0" r=".26" fill="#F9A752" stroke="#050B18" stroke-width=".08"/>')
    vb = "-6 -10 12 20"
elif motivo == "potenze":
    # quadrati che raddoppiano: 1, 2, 4, 8 tessere
    q = ""
    for riga, k in enumerate((1, 2, 4, 8)):
        for i in range(k):
            q += f'<rect x="{-4.2 + i * 1.05:.2f}" y="{-5 + riga * 2.2:.2f}" width=".85" height=".85" rx=".15" fill="rgba(242,129,29,.25)" stroke="#F2811D" stroke-width=".07"/>'
    corpo = q + '<path d="M-4.8 -5.2V2.6" stroke="#22D3EE" stroke-width=".08"/>'
    vb = "-6 -10 12 20"
elif motivo == "multipli":
    # due file di tacche (passo 3 e passo 4) che coincidono dopo 12
    q = ""
    for y, passo, col in ((-3.4, 3, "#F2811D"), (-.8, 4, "#7C6CF9")):
        q += f'<path d="M-5 {y}H5" stroke="{col}" stroke-width=".1"/>'
        for v in range(0, 13, passo):
            q += f'<circle cx="{-5 + v * 10 / 12:.2f}" cy="{y}" r=".3" fill="{col}" stroke="#050B18" stroke-width=".08"/>'
    corpo = q + '<path d="M-5 -4.4V.2M5 -4.4V.2" stroke="#22D3EE" stroke-width=".1" stroke-dasharray=".3 .2"/>'
    vb = "-6 -10 12 20"
elif motivo == "divisibilita":
    # quattro cifre in riquadri: 4 7 3 1
    corpo = "".join(f'<rect x="{-5.2 + i * 2.7:.2f}" y="-3.6" width="2.3" height="3.2" rx=".4" fill="rgba(242,129,29,.2)" stroke="#F2811D" stroke-width=".08"/>'
                    f'<text x="{-4.05 + i * 2.7:.2f}" y="-1.3" font-size="2" text-anchor="middle" fill="#fff">{c}</text>' for i, c in enumerate("4731"))
    corpo += '<path d="M-5 .6H5" stroke="#22D3EE" stroke-width=".12"/>'
    vb = "-6 -10 12 20"
elif motivo == "fattori":
    # albero di scomposizione di 60
    nodi = [(0, -5.2, "60"), (-2.4, -2.6, "2"), (2.4, -2.6, "30"), (.4, 0, "2"), (4.4, 0, "15"), (2.6, 2.6, "3"), (5, 2.6, "5")]
    corpo = "".join(f'<path d="M{nodi[a][0]} {nodi[a][1]}L{nodi[b][0]} {nodi[b][1]}" stroke="rgba(255,255,255,.5)" stroke-width=".08"/>' for a, b in ((0, 1), (0, 2), (2, 3), (2, 4), (4, 5), (4, 6)))
    corpo += "".join(f'<circle cx="{x}" cy="{y}" r=".85" fill="#0B1E3D" stroke="{"#22D3EE" if t in "235" else "#F2811D"}" stroke-width=".1"/><text x="{x}" y="{y + .3}" font-size=".85" text-anchor="middle" fill="#fff">{t}</text>' for x, y, t in nodi)
    vb = "-6 -10 12 20"
elif motivo == "espressioni":
    # parentesi annidate
    corpo = "".join(f'<text x="0" y="{y}" font-size="2" text-anchor="middle" fill="{c}">{t}</text>' for y, c, t in ((-5, "#7C6CF9", "{{ [ ( ) ] }}"), (-1.6, "#F2811D", "[ ( ) ]"), (1.8, "#22D3EE", "( )")))
    vb = "-6 -10 12 20"
elif motivo == "unita":
    # le sette unità base
    corpo = "".join(f'<rect x="{x - 1.3}" y="{y - 1.1}" width="2.6" height="2.2" rx=".4" fill="rgba(255,255,255,.07)" stroke="{c}" stroke-width=".1"/><text x="{x}" y="{y + .4}" font-size="1.1" text-anchor="middle" fill="#fff">{t}</text>'
                    for x, y, t, c in ((-3, -6, "m", "#F2811D"), (0, -6, "kg", "#F2811D"), (3, -6, "s", "#F2811D"), (-1.5, -3.4, "A", "#7C6CF9"), (1.5, -3.4, "K", "#7C6CF9"), (-1.5, -.8, "mol", "#22D3EE"), (1.5, -.8, "cd", "#22D3EE")))
    vb = "-6 -10 12 20"
elif motivo == "scala10":
    # potenze di dieci sempre più grandi
    corpo = "".join(f'<rect x="-5" y="{y}" width="{w}" height="1.3" rx=".25" fill="{c}"/><text x="{-5 + w + .3}" y="{y + 1}" font-size=".9" fill="#fff">{t}</text>'
                    for y, w, t, c in ((-7, 1, "10⁻³", "#22D3EE"), (-5, 2.5, "10⁰", "#7C6CF9"), (-3, 5, "10³", "#F2811D"), (-1, 8, "10⁶", "#F9A752")))
    vb = "-6 -10 12 20"
elif motivo == "incertezza":
    # un intervallo: valore centrale e barra di incertezza
    corpo = ('<path d="M-5 -3H5" stroke="rgba(255,255,255,.5)" stroke-width=".1"/><path d="M-2.5 -3H2.5" stroke="#22D3EE" stroke-width=".35"/>'
             '<path d="M-2.5 -4.2V-1.8M2.5 -4.2V-1.8" stroke="#22D3EE" stroke-width=".2"/><circle cx="0" cy="-3" r=".55" fill="#F2811D"/>'
             '<text x="0" y="-5.6" font-size="1.5" text-anchor="middle" fill="#fff">2,05 ± 0,03</text>')
    vb = "-6 -10 12 20"
elif motivo == "scalini":
    # scala delle equivalenze
    corpo = "".join(f'<rect x="{-5 + i * 2}" y="{-6 + i * 1.5}" width="2" height="1.5" fill="rgba(242,129,29,.25)" stroke="#F2811D" stroke-width=".08"/><text x="{-4 + i * 2}" y="{-4.9 + i * 1.5}" font-size=".8" text-anchor="middle" fill="#fff">{t}</text>'
                    for i, t in enumerate(("m", "dm", "cm", "mm")))
    vb = "-6 -10 12 20"
elif motivo == "densita":
    # due cubi uguali, particelle rade e fitte
    corpo = ""
    for x0, n, col in ((-5.2, 3, "#22D3EE"), (.4, 5, "#F2811D")):
        corpo += f'<rect x="{x0}" y="-6" width="4.8" height="4.8" rx=".3" fill="rgba(255,255,255,.06)" stroke="{col}" stroke-width=".1"/>'
        corpo += "".join(f'<circle cx="{x0 + 4.8 * (i + .5) / n:.2f}" cy="{-6 + 4.8 * (j + .5) / n:.2f}" r=".3" fill="{col}"/>' for i in range(n) for j in range(n))
    vb = "-6 -10 12 20"
elif motivo in ("vettore", "somma-vettori"):
    # frecce: un vettore con la sua retta, oppure la somma punta-coda
    def fr(x1, y1, x2, y2, c):
        import math
        l = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / l, (y2 - y1) / l; bx, by = x2 - .9 * ux, y2 - .9 * uy
        return f'<path d="M{x1} {y1}L{bx:.2f} {by:.2f}" stroke="{c}" stroke-width=".28"/><path d="M{x2} {y2}L{bx - .45 * uy:.2f} {by + .45 * ux:.2f}L{bx + .45 * uy:.2f} {by - .45 * ux:.2f}Z" fill="{c}"/>'
    if motivo == "vettore":
        corpo = '<path d="M-6 1.5L6 -7.5" stroke="rgba(255,255,255,.4)" stroke-width=".08" stroke-dasharray=".3 .2"/>' + fr(-3.6, -.3, 3.6, -5.7, "#F2811D")
    else:
        corpo = fr(-5, 0, 1, 0, "#22D3EE") + fr(1, 0, 4, -6, "#7C6CF9") + fr(-5, 0, 4, -6, "#F2811D")
    vb = "-6 -10 12 20"
elif motivo in ("componenti", "prodotti"):
    if motivo == "componenti":
        corpo = ('<path d="M-5 0H5M-5 0V-8" stroke="rgba(255,255,255,.4)" stroke-width=".08"/><path d="M-5 0L4 -6.5" stroke="#F2811D" stroke-width=".3"/>'
                 '<path d="M-5 0H4" stroke="#22D3EE" stroke-width=".3"/><path d="M-5 0V-6.5" stroke="#7C6CF9" stroke-width=".3"/><path d="M4 0V-6.5H-5" fill="none" stroke="rgba(255,255,255,.5)" stroke-width=".08" stroke-dasharray=".3 .2"/><circle cx="4" cy="-6.5" r=".35" fill="#F2811D"/>')
    else:
        corpo = ('<path d="M-5 0H2L5 -5H-2Z" fill="rgba(242,129,29,.3)"/><path d="M-5 0H2" stroke="#22D3EE" stroke-width=".3"/><path d="M-5 0L-2 -5" stroke="#7C6CF9" stroke-width=".3"/>'
                 '<circle cx="2" cy="0" r=".35" fill="#22D3EE"/><circle cx="-2" cy="-5" r=".35" fill="#7C6CF9"/><text x="0" y="3" font-size="1.8" text-anchor="middle" fill="#fff">a · b   a × b</text>')
    vb = "-6 -10 12 20"
elif motivo in ("percento", "proporzione"):
    if motivo == "percento":
        corpo = ('<rect x="-5" y="-4" width="10" height="2" rx=".4" fill="rgba(255,255,255,.1)"/><rect x="-5" y="-4" width="2.5" height="2" rx=".4" fill="#F2811D"/>'
                 '<text x="0" y="1.5" font-size="3" text-anchor="middle" fill="#fff">25%</text>')
    else:
        corpo = ('<text x="0" y="-3" font-size="2.2" text-anchor="middle" fill="#fff">2 : 3 = 8 : 12</text>'
                 '<path d="M-4.6 -1.8Q0 1.4 4.6 -1.8" fill="none" stroke="#22D3EE" stroke-width=".14"/><path d="M-1.8 -1.8Q0 -.4 1.8 -1.8" fill="none" stroke="#F2811D" stroke-width=".14"/>')
    vb = "-6 -10 12 20"
elif motivo == "grandezze":
    corpo = '<path d="M-5 1H5M-5 1V-8" stroke="rgba(255,255,255,.4)" stroke-width=".08"/><path d="M-5 1L4 -7" stroke="#22D3EE" stroke-width=".14"/>'
    corpo += "".join(f'<circle cx="{-5 + x}" cy="{1 - x * 8 / 9:.2f}" r=".28" fill="#22D3EE"/>' for x in range(1, 10))
    corpo += "".join(f'<circle cx="{-5 + x}" cy="{1 - 8 / x:.2f}" r=".28" fill="#F2811D"/>' for x in range(1, 10))
    vb = "-6 -10 12 20"
elif motivo in ("insieme", "venn"):
    if motivo == "insieme":
        corpo = '<ellipse cx="0" cy="-3.5" rx="5.2" ry="3.8" fill="rgba(34,211,238,.15)" stroke="#22D3EE" stroke-width=".14"/>'
        corpo += "".join(f'<text x="{x}" y="{y}" font-size="1.5" text-anchor="middle" fill="#fff">{t}</text>' for x, y, t in ((-2.4, -4, "3"), (.4, -5, "6"), (2.6, -3, "9"), (-.6, -1.6, "12")))
    else:
        corpo = ('<circle cx="-1.8" cy="-3" r="3.6" fill="rgba(34,211,238,.2)" stroke="#22D3EE" stroke-width=".14"/><circle cx="1.8" cy="-3" r="3.6" fill="rgba(242,129,29,.2)" stroke="#F2811D" stroke-width=".14"/>'
                 '<text x="0" y="3" font-size="1.7" text-anchor="middle" fill="#fff">A ∪ B   A ∩ B</text>')
    vb = "-6 -10 12 20"
elif motivo in ("raccoglimento", "scompongo", "trinomio", "mcdpoli", "frazalg"):
    t1, t2 = ("1/x + 1/y", "(x + y) / xy") if motivo == "frazalg" else ("x² + sx + p", "(x + a)(x + b)") if motivo == "trinomio" else ("MCD · mcm", "fattori e potenze") if motivo == "mcdpoli" else ("ax + ay", "a(x + y)") if motivo == "raccoglimento" else ("a² − b²", "(a − b)(a + b)")
    corpo = f'<text x="0" y="-2.2" text-anchor="middle" font-size="2" fill="#fff" font-family="monospace">{t1}</text><path d="M0 -1v2.2" stroke="#F2811D" stroke-width=".3"/><circle cx="0" cy="1.2" r=".35" fill="#F2811D"/><text x="0" y="4" text-anchor="middle" font-size="1.5" fill="#22D3EE" font-family="monospace">{t2}</text>'
    vb = "-6 -10 12 20"
elif motivo == "vasi":
    corpo = '<path d="M-5 -1V3H5V-1H3V1H1V-1H-1V1H-3V-1z" fill="rgba(34,211,238,.4)" stroke="#22D3EE" stroke-width=".25"/><path d="M-5 -5V-1M-3 -5V-1M-1 -5V-1M1 -5V-1M3 -5V-1M5 -5V-1" stroke="#fff" stroke-width=".2"/><path d="M-5.8 -1H5.8" stroke="#F2811D" stroke-width=".25" stroke-dasharray=".6 .4"/>'
    vb = "-6 -10 12 20"
elif motivo == "archimede":
    corpo = '<rect x="-5" y="-1" width="10" height="6" rx=".3" fill="rgba(34,211,238,.3)" stroke="#22D3EE" stroke-width=".2"/><rect x="-1.8" y="-2.4" width="3.6" height="3.4" rx=".2" fill="#7C6CF9"/><path d="M0 4.5V1.4M0 -3V-6" stroke="#F2811D" stroke-width=".35"/><circle cx="0" cy="1.5" r=".4" fill="#F2811D"/><circle cx="0" cy="-3.2" r=".4" fill="#F2811D"/>'
    vb = "-6 -10 12 20"
elif motivo == "stevin":
    corpo = '<rect x="-4" y="-5" width="8" height="10" rx=".3" fill="rgba(34,211,238,.25)" stroke="#22D3EE" stroke-width=".25"/>' + "".join(f'<path d="M-2.5 {y}h{l}" stroke="#F2811D" stroke-width=".3"/><circle cx="{-2.5 + l}" cy="{y}" r=".35" fill="#F2811D"/>' for y, l in ((-3, 1.2), (0, 2.8), (3, 4.6)))
    vb = "-6 -10 12 20"
elif motivo == "pascal":
    corpo = '<path d="M-4.6 -3V3H4.8V-3H1V1H-3V-3z" fill="rgba(34,211,238,.35)" stroke="#22D3EE" stroke-width=".25"/><rect x="-4.6" y="-3.8" width="1.6" height=".8" fill="#fff"/><rect x="1" y="-3.8" width="3.8" height=".8" fill="#fff"/><path d="M-3.8 -7V-4.2M2.9 -4V-7" stroke="#F2811D" stroke-width=".35"/><circle cx="-3.8" cy="-4.3" r=".4" fill="#F2811D"/><circle cx="2.9" cy="-6.8" r=".6" fill="#F2811D"/>'
    vb = "-6 -10 12 20"
elif motivo == "corpo-rigido":
    corpo = '<rect x="-5" y="-2.4" width="10" height=".8" rx=".3" fill="rgba(124,108,249,.6)"/><path d="M-4.4 -1.5l-1 2.2h2zM4.4 -1.5l-1 2.2h2z" fill="#fff"/><rect x="1" y="-4.6" width="1.8" height="2.2" fill="#22D3EE"/><path d="M-4.4 5V1M4.4 5V1" stroke="#F2811D" stroke-width=".3"/><circle cx="-4.4" cy="1.2" r=".4" fill="#F2811D"/><circle cx="4.4" cy="1.2" r=".4" fill="#F2811D"/>'
    vb = "-6 -10 12 20"
elif motivo in ("baricentro", "leve"):
    corpo = '<rect x="-5" y="-2.4" width="10" height=".8" rx=".3" fill="rgba(124,108,249,.6)"/>'
    if motivo == "baricentro":
        corpo += '<circle cx="-4.4" cy="-2" r="1.5" fill="#22D3EE"/><circle cx="4.4" cy="-2" r=".9" fill="#7C6CF9"/><path d="M-1.2 -1.5l-1.1 2.6h2.2z" fill="#F2811D"/>'
    else:
        corpo += '<path d="M2 -1.5l-1.4 3h2.8z" fill="#fff"/><rect x="3.4" y="-4.6" width="1.6" height="2.2" fill="#22D3EE"/><path d="M-4.5 -6.5V-2.6" stroke="#F2811D" stroke-width=".3"/><circle cx="-4.5" cy="-2.8" r=".4" fill="#F2811D"/>'
    vb = "-6 -10 12 20"
elif motivo in ("momento", "coppia"):
    freccia = lambda x, y1, y2, c: f'<path d="M{x} {y1}V{y2}" stroke="{c}" stroke-width=".3"/><circle cx="{x}" cy="{y2}" r=".38" fill="{c}"/>'
    corpo = '<rect x="-5" y="-2.4" width="10" height=".8" rx=".3" fill="rgba(124,108,249,.5)"/>'
    if motivo == "momento":
        corpo += '<circle cx="-4.6" cy="-2" r=".8" fill="#22D3EE"/>' + freccia(4.4, -2, 2.5, "#F2811D")
    else:
        corpo += '<circle cx="0" cy="-2" r=".7" fill="#fff"/>' + freccia(4.4, -2, 2.5, "#F2811D") + freccia(-4.4, -2, -6.5, "#F2811D")
    vb = "-6 -10 12 20"
elif motivo in ("monomi", "polinomi", "quadrato", "cubo", "divisione", "ruffini"):
    righe = {"divisione": ("P : D", "Q, R"), "ruffini": ("x − k", "resto"), "monomi": ("3x²y", "−2xy³"), "polinomi": ("(x+3)", "(2x−5)"), "quadrato": ("(a+b)²", "a²−b²"), "cubo": ("(a+b)³", "a³+b³")}[motivo]
    corpo = "".join(f'<rect x="-5" y="{-6.5 + i * 4.4:.1f}" width="10" height="3.6" rx=".6" fill="rgba(255,255,255,.07)" stroke="{c}" stroke-width=".14"/><text x="0" y="{-3.9 + i * 4.4:.1f}" font-size="2.2" text-anchor="middle" fill="#fff">{t}</text>'
                    for i, (t, c) in enumerate(zip(righe, ("#22D3EE", "#F2811D"))))
    vb = "-6 -10 12 20"
elif motivo in ("punto", "piano"):
    freccia = lambda x2, y2, c: f'<path d="M0 -2L{x2} {y2}" stroke="{c}" stroke-width=".3"/><circle cx="{x2}" cy="{y2}" r=".38" fill="{c}"/>'
    if motivo == "punto":
        corpo = freccia(5, -2, "#F2811D") + freccia(-3, -6.5, "#22D3EE") + freccia(-3, 2.5, "#7C6CF9") + '<circle cx="0" cy="-2" r=".6" fill="#fff"/>'
    else:
        corpo = '<path d="M-5 2H5V-5Z" fill="rgba(124,108,249,.3)" stroke="#7C6CF9" stroke-width=".16"/><circle cx="-.6" cy="-2.4" r=".9" fill="#F2811D"/>'
    vb = "-6 -10 12 20"
elif motivo in ("attrito", "vincolo"):
    freccia = lambda x1, y1, x2, y2, c: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width=".3"/><circle cx="{x2}" cy="{y2}" r=".38" fill="{c}"/>'
    corpo = '<path d="M-6 0H6" stroke="rgba(255,255,255,.7)" stroke-width=".2"/><rect x="-2" y="-3" width="4" height="3" rx=".3" fill="rgba(124,108,249,.35)" stroke="#7C6CF9" stroke-width=".14"/>'
    corpo += freccia(2, -1.5, 5.2, -1.5, "#F2811D") + freccia(-2, -.2, -4.4, -.2, "#22D3EE") if motivo == "attrito" else freccia(0, -1.5, 0, -6.5, "#22D3EE") + freccia(0, -1.5, 0, 3.5, "#F2811D")
    vb = "-6 -10 12 20"
elif motivo in ("peso", "molla"):
    if motivo == "peso":
        corpo = ('<rect x="-2" y="-6" width="4" height="3.4" rx=".4" fill="rgba(242,129,29,.3)" stroke="#F2811D" stroke-width=".12"/><path d="M0 -4.3V1" stroke="#22D3EE" stroke-width=".3"/>'
                 '<path d="M0 2L-.7 .6H.7Z" fill="#22D3EE"/><text x="2.4" y="0" font-size="1.8" fill="#fff">P = mg</text>')
    else:
        corpo = ('<path d="M-3 -8H3" stroke="#fff" stroke-width=".3"/><path d="M0 -8L-1.4 -7L1.4 -6L-1.4 -5L1.4 -4L-1.4 -3L1.4 -2L0 -1" fill="none" stroke="#22D3EE" stroke-width=".22"/>'
                 '<rect x="-1.4" y="-1" width="2.8" height="2.2" rx=".35" fill="#F2811D"/><text x="2" y="3.4" font-size="1.8" text-anchor="middle" fill="#fff">F = kx</text>')
    vb = "-6 -10 12 20"
elif motivo in ("connettivi", "quantificatori"):
    segni = ("∧", "∨", "¬") if motivo == "connettivi" else ("∀", "∃", "¬")
    corpo = "".join(f'<rect x="{-5.4 + i * 3.8:.1f}" y="-5" width="3.2" height="3.6" rx=".5" fill="rgba(255,255,255,.07)" stroke="{c}" stroke-width=".14"/><text x="{-3.8 + i * 3.8:.1f}" y="-2.3" font-size="2.4" text-anchor="middle" fill="#fff">{t}</text>'
                    for i, (t, c) in enumerate(zip(segni, ("#22D3EE", "#F2811D", "#7C6CF9"))))
    vb = "-6 -10 12 20"
elif motivo == "frazioni":
    # tre barre divise in 2, 3 e 6 parti
    corpo = ""
    for riga, (parti, pieni, col) in enumerate(((2, 1, "#F2811D"), (3, 1, "#7C6CF9"), (6, 5, "#22D3EE"))):
        for i in range(parti):
            corpo += f'<rect x="{-5.4 + i * 10.8 / parti:.2f}" y="{-5.4 + riga * 2.6:.2f}" width="{10.8 / parti - .15:.2f}" height="1.8" rx=".25" fill="{col if i < pieni else "rgba(255,255,255,.07)"}" stroke="rgba(255,255,255,.35)" stroke-width=".05"/>'
    vb = "-6 -10 12 20"
else:
    f = lambda t: 2 * t * t
    corpo = (f'<path d="{path(f,0,3.1,ylim=20)}" fill="none" stroke="#F2811D" stroke-width=".07" stroke-linecap="round"/>'
             '<path d="M1 -2L3 -18" stroke="#22D3EE" stroke-width=".05" opacity=".9"/><path d="M0 4L2 -4" stroke="#7C6CF9" stroke-width=".05"/>'
             '<circle cx="1" cy="-2" r=".11" fill="#7C6CF9"/><circle cx="3" cy="-18" r=".11" fill="#22D3EE"/>')
    vb = "-.5 -21 4 23"
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:630px;background:#050B18;font-family:'Space Grotesk','Inter',sans-serif;color:#fff;position:relative;overflow:hidden}}
.b1{{position:absolute;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,#F2811D 0%,transparent 70%);top:-220px;left:-160px;opacity:.55;filter:blur(40px)}}
.b2{{position:absolute;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,#7C6CF9 0%,transparent 70%);bottom:-260px;right:-100px;opacity:.5;filter:blur(40px)}}
.t{{position:absolute;left:72px;top:96px;width:640px}}
.k{{font:500 22px 'IBM Plex Mono','Inter',monospace;letter-spacing:.1em;color:#F9A752;text-transform:uppercase;margin-bottom:26px}}
h1{{font-size:62px;line-height:1.1;margin:0;font-weight:700;letter-spacing:-.02em}} h1 span{{color:#F9A752}}
.f{{position:absolute;left:72px;bottom:56px;font:500 24px 'Inter',sans-serif;color:#9AA7BE}}
svg{{position:absolute;right:40px;top:80px}}
</style></head><body><div class="b1"></div><div class="b2"></div>
<div class="t"><div class="k">{kicker}</div><h1>{titolo}</h1></div><div class="f">orbitripetizioni.it · Matteo Casadei</div>
<svg width="440" height="460" viewBox="{vb}">{'<g stroke="rgba(255,255,255,.5)" stroke-width=".06"><path d="M-6 0H8M0 -22V12"/></g>' if assi else ''}{corpo}</svg></body></html>"""
out = R / "assets" / "img" / "blog" / f"{slug}-og.png"
tmp = pathlib.Path(tempfile.mkdtemp()) / "og.html"; tmp.write_text(html, encoding="utf-8")
try:  # Playwright per Python, se c'è (sul PC di Matteo); altrimenti quello per Node (container)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={"width": 1200, "height": 630})
        p.goto(tmp.as_uri()); p.wait_for_timeout(300); p.screenshot(path=str(out)); b.close()
except ImportError:
    js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1200,height:630}}}});await p.goto({json.dumps(tmp.as_uri())});await p.waitForTimeout(300);await p.screenshot({{path:{json.dumps(str(out))}}});await b.close()}})();"
    subprocess.run(["node", "-e", js], check=True)
print(out)

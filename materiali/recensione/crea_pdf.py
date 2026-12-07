#!/usr/bin/env python3
"""Foglio con QR code per lasciare una recensione Google, nello stile ORBIT.
Pagina A4 ORIZZONTALE (29,7 x 21 cm) con al centro il foglio 22,3 x 21 cm = formato finito 21,3 x 20 cm + 5 mm di abbondanza per lato,
con segni di taglio. Stampare al 100% ("dimensioni reali", non "adatta alla pagina").
Due versioni: 'lato' (testo a sinistra, QR a destra) e 'centro' (tutto centrato, QR al centro).
Uso: python3 crea_pdf.py  ->  recensione-qr-orbit-A4.pdf e recensione-qr-orbit-A4-centrato.pdf. Tutto locale: font e logo dal sito."""
import pathlib, subprocess
import segno

QUI = pathlib.Path(__file__).resolve().parent
LINK = "https://g.page/r/CTTZLHEn2PVgEAE/review"

# QR vettoriale: correzione errori alta (H), zona di silenzio di 4 moduli inclusa, blu-nero di marca su bianco (contrasto massimo)
qr = segno.make(LINK, error="h", boost_error=False)
svg = qr.svg_inline(scale=1, border=4, dark="#050B18", light="#FFFFFF", omitsize=True)


def marche_taglio(W=223, H=210, B=5, lungh=3.2, dist=0.8, sp=0.2):
    out = []
    for (x, y, sx, sy) in ((B, B, -1, -1), (W - B, B, 1, -1), (B, H - B, -1, 1), (W - B, H - B, 1, 1)):
        x0 = x + sx * (dist + lungh) if sx < 0 else x + dist
        out.append(f'<div class="taglio" style="left:{x0}mm; top:{y - sp / 2}mm; width:{lungh}mm; height:{sp}mm"></div>')
        y0 = y + sy * (dist + lungh) if sy < 0 else y + dist
        out.append(f'<div class="taglio" style="left:{x - sp / 2}mm; top:{y0}mm; width:{sp}mm; height:{lungh}mm"></div>')
    return "".join(out)


CSS_BASE = """
@page { size: 297mm 210mm; margin: 0; }
:root{--ink:#050B18; --orange:#F2811D; --orange-soft:#F9A752; --white:#FFFFFF; --slate:#9AA7BE; --cyan:#22D3EE; --violet:#7C6CF9; --line:rgba(255,255,255,.14);
  --display:'Space Grotesk',sans-serif; --body:'Inter',sans-serif; --mono:'IBM Plex Mono',monospace}
*{box-sizing:border-box; margin:0; padding:0}
html,body{width:297mm; height:210mm; background:#FFFFFF}
body{color:var(--white); font-family:var(--body); overflow:hidden; -webkit-print-color-adjust:exact; print-color-adjust:exact}
.pagina{position:absolute; left:37mm; top:0; width:223mm; height:210mm; overflow:hidden; background:var(--ink)}
.trim{position:absolute; left:5mm; top:5mm; width:213mm; height:200mm}
.taglio{position:absolute; background:rgba(255,255,255,.75)}
.bg{position:absolute; inset:0; background:
  radial-gradient(62% 52% at 0% 0%, rgba(242,129,29,.42), transparent 70%),
  radial-gradient(55% 55% at 100% 45%, rgba(124,108,249,.38), transparent 70%),
  radial-gradient(60% 50% at 25% 100%, rgba(34,211,238,.26), transparent 70%), var(--ink)}
.anelli{position:absolute; width:150mm; height:150mm}
.anelli i{position:absolute; border-radius:50%; border:.35mm solid rgba(255,255,255,.10); inset:0}
.anelli i:nth-child(2){inset:16mm; border-color:rgba(242,129,29,.30)} .anelli i:nth-child(3){inset:34mm; border-color:rgba(255,255,255,.07)}
.anelli b{position:absolute; width:4mm; height:4mm; border-radius:50%; background:var(--orange); box-shadow:0 0 6mm rgba(242,129,29,.9)}
.marca{display:flex; align-items:center; gap:3.4mm}
.marca img{width:11mm; height:auto}
.marca span{font:700 6.2mm/1 var(--display); letter-spacing:.02em}
.marca em{font:500 2.7mm/1 var(--mono); letter-spacing:.2em; text-transform:uppercase; color:var(--orange-soft); font-style:normal; margin-left:3mm}
.eyebrow{font:500 3mm/1 var(--mono); letter-spacing:.18em; text-transform:uppercase; color:var(--orange-soft); margin-bottom:5mm}
h1{font-family:var(--display); font-weight:700; letter-spacing:-.02em}
h1 .g{background:linear-gradient(90deg,#FFFFFF 0%,var(--orange-soft) 35%,var(--violet) 70%,var(--cyan) 100%); -webkit-background-clip:text; background-clip:text; color:transparent}
.sotto{color:var(--slate)}
.passo{display:flex; align-items:center; gap:4mm; font:500 4.1mm/1.25 var(--body); color:var(--white)}
.passo b{flex:none; width:8.4mm; height:8.4mm; border-radius:50%; display:flex; align-items:center; justify-content:center; background:linear-gradient(135deg,var(--orange),var(--orange-soft)); color:var(--ink); font:500 3.6mm/1 var(--mono)}
.qr{background:#FFFFFF; border-radius:7mm; box-shadow:0 3mm 12mm rgba(0,0,0,.45)}
.qr svg{display:block; width:100%; height:auto; shape-rendering:crispEdges}
.qr .did{text-align:center; font:500 2.9mm/1.3 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:#050B18}
.qr .url{text-align:center; font:400 2.7mm/1.3 var(--mono); color:#44506A; word-break:break-all}
.piede{display:flex; justify-content:space-between; align-items:flex-end; gap:8mm; border-top:.3mm solid var(--line); padding-top:4.4mm}
.piede .sito{font:600 4.4mm/1 var(--display)}
.piede .nota{font:400 2.9mm/1.45 var(--body); color:var(--slate); max-width:104mm; text-align:right}
"""
CSS_LATO = """
.anelli{right:-38mm; top:50%; margin-top:-75mm}
.anelli b{top:20mm; left:18mm}
.wrap{position:relative; z-index:1; height:100%; padding:13mm 14mm 11mm 15mm; display:grid; grid-template-columns:1fr 84mm; column-gap:12mm; grid-template-rows:auto 1fr auto}
.marca,.piede{grid-column:1 / 3}
.testo{align-self:center}
h1{font-size:13.4mm; line-height:1.04}
.sotto{margin-top:6mm; font:400 4.3mm/1.5 var(--body); max-width:92mm}
.passi{margin-top:9mm; display:grid; gap:3.4mm}
.qr{align-self:center; padding:5.5mm 5.5mm 4.5mm}
.qr .did{margin-top:3.2mm} .qr .url{margin-top:1.6mm}
"""
CSS_CENTRO = """
.anelli{left:50%; margin-left:-75mm; top:104mm}
.anelli b{top:-2mm; left:50%; margin-left:-2mm}
.wrap{position:relative; z-index:1; height:100%; padding:10mm 14mm 9mm; display:flex; flex-direction:column; align-items:center; text-align:center}
.marca{justify-content:center}
.testa{margin-top:7mm}
.eyebrow{margin-bottom:3.4mm}
h1{font-size:10.6mm; line-height:1.06}
.sotto{margin:3.4mm auto 0; font:400 3.9mm/1.45 var(--body); max-width:150mm}
.qr{margin-top:5.5mm; width:78mm; padding:4.6mm 4.6mm 3.8mm}
.qr .did{margin-top:2.6mm} .qr .url{margin-top:1.2mm}
.passi{margin-top:5.5mm; display:grid; grid-template-columns:repeat(3,1fr); gap:6mm; width:100%}
.passo{flex-direction:column; text-align:center; gap:2mm; font-size:3.7mm}
.piede{margin-top:auto; width:100%}
"""
MARCA = '<div class="marca"><img src="../../assets/img/logo.png" alt=""><span>ORBIT</span><em>Ripetizioni</em></div>'
TESTA = ('<div class="eyebrow">La tua opinione conta</div><h1>Com\'è andata<br>la lezione? <span class="g">Raccontalo in due righe.</span></h1>'
         '<p class="sotto">Una recensione sincera, anche breve, aiuta altri studenti a scegliere un insegnante. Ti bastano due minuti.</p>')
PASSI = ('<div class="passi"><div class="passo"><b>1</b>Apri la fotocamera del telefono</div><div class="passo"><b>2</b>Inquadra il codice e tocca il link</div>'
         '<div class="passo"><b>3</b>Scrivi la tua recensione su Google</div></div>')
QR = (f'<div class="qr" role="img" aria-label="Codice QR per lasciare una recensione Google a ORBIT Ripetizioni">{svg}'
      '<div class="did">Inquadra con la fotocamera</div><div class="url">g.page/r/CTTZLHEn2PVgEAE/review</div></div>')
PIEDE = ('<div class="piede"><div class="sito">orbitripetizioni.it</div><div class="nota">Il codice apre la pagina Google di ORBIT Ripetizioni dove puoi scrivere una '
         'recensione. Grazie per il tempo che dedichi a farlo.</div></div>')
ANELLI = '<div class="anelli"><i></i><i></i><i></i><b></b></div>'


def pagina(layout):
    if layout == "lato":
        corpo = f'<div class="wrap">{MARCA}<div class="testo">{TESTA}{PASSI}</div>{QR}{PIEDE}</div>'
        css = CSS_LATO
    else:
        corpo = f'<div class="wrap">{MARCA}<div class="testa">{TESTA}</div>{QR}{PASSI}{PIEDE}</div>'
        css = CSS_CENTRO
    return (f'<!DOCTYPE html><html lang="it"><head><meta charset="UTF-8"><title>Lascia una recensione | ORBIT Ripetizioni</title>'
            f'<link rel="stylesheet" href="../../assets/css/fonts.css"><style>{CSS_BASE}{css}</style></head><body>'
            f'<div class="pagina"><div class="bg"></div>{ANELLI}<div class="trim">{corpo}</div>{marche_taglio()}</div></body></html>')


# --- PDF "appiattito": il foglio viene disegnato come immagine a 300 dpi e inserito nella pagina A4. Così gradienti e trasparenze
#     sono identici in qualsiasi programma di lettura e in stampa (i PDF con gradienti trasparenti vengono spesso resi male, con dominanti viola).
import pymupdf
DPI = 300
LARGH_PX, ALT_PX = round(297 / 25.4 * DPI), round(210 / 25.4 * DPI)          # 3508 x 2480 = A4 orizzontale a 300 dpi
for layout, nome in (("lato", "recensione-qr-orbit-A4"),):   # versione scelta da Matteo: testo a sinistra, QR a destra
    html_p = QUI / f"foglio-{layout}.html"
    html_p.write_text(pagina(layout), encoding="utf-8")
    png = QUI / f"{nome}.png"
    js = (f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();"
          f"const p=await b.newPage({{viewport:{{width:1123,height:794}},deviceScaleFactor:{LARGH_PX / 1122.52}}});"
          f"await p.goto('file://{html_p}',{{waitUntil:'networkidle'}}); await p.evaluate(()=>document.fonts.ready);"
          f"await p.screenshot({{path:'{png}',clip:{{x:0,y:0,width:1122.52,height:793.7}}}}); await b.close();}})();")
    subprocess.run(["node", "-e", js], check=True)
    from PIL import Image
    Image.open(png).convert("RGB").resize((LARGH_PX, ALT_PX), Image.LANCZOS).save(png, optimize=True)
    doc = pymupdf.open()
    pg = doc.new_page(width=297 / 25.4 * 72, height=210 / 25.4 * 72)           # A4 orizzontale
    pg.insert_image(pg.rect, filename=str(png))                                 # immagine senza perdite
    doc.set_metadata({"title": "Lascia una recensione | ORBIT Ripetizioni", "author": "ORBIT Ripetizioni"})
    doc.save(QUI / f"{nome}.pdf", deflate=True, garbage=3)
    png.replace(QUI / "anteprima.png")
    print("creato", f"{nome}.pdf", "| immagine", LARGH_PX, "x", ALT_PX, "px a", DPI, "dpi")

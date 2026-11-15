#!/usr/bin/env python3
"""Costruisce il kit di riferimento (brand-kit.zip) per un'altra sessione: tutto locale, senza dati personali né chiavi.
Uso: python3 crea_brand_kit.py <cartella-di-lavoro-vuota>   (scrive <cartella>/brand-kit e <repo>/brand-kit.zip)"""
import re, sys, shutil, pathlib, zipfile
R = pathlib.Path(__file__).resolve().parents[2]
lavoro = pathlib.Path(sys.argv[1]); lavoro.mkdir(parents=True, exist_ok=True)
K = lavoro / "brand-kit"
assert not K.exists(), "usa una cartella di lavoro nuova"
K.mkdir()

def cp(src, dst):
    d = K / dst; d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(R / src, d)

# CSS, font, immagini, JS, KaTeX
for f in ["fonts.css", "v2.css", "v2-blog.css", "v2-blog-math.css"]:
    cp(f"assets/css/{f}", f"assets/css/{f}")
for p in (R / "assets/fonts").iterdir():
    cp(f"assets/fonts/{p.name}", f"assets/fonts/{p.name}")
for p in (R / "assets/vendor/katex").rglob("*"):
    if p.is_file():
        cp(str(p.relative_to(R)), str(p.relative_to(R)))
for f in ["logo.png", "logo-mark.png", "favicon-16.png", "favicon-32.png", "apple-touch-icon.png"]:
    cp(f"assets/img/{f}", f"assets/img/{f}")
cp("favicon.ico", "favicon.ico")
for f in ["v2.js", "equazione2.js", "disequazione2.js", "moto.js"]:
    cp(f"assets/js/{f}", f"assets/js/{f}")
v2 = K / "assets/js/v2.js"   # il modulo contatti apre il client di posta: l'indirizzo reale non va nel kit
v2.write_text(re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "email@example.com", v2.read_text(encoding="utf-8")), encoding="utf-8")
for f in ["BRAND.md", "MESSAGGIO_SESSIONE.md", "LEGGIMI.md"]:
    shutil.copy2(R / "bozze/brand" / f, K / f)
(K / "docs").mkdir(); shutil.copy2(R / "bozze/REGOLE_APPRESE.md", K / "docs/REGOLE_APPRESE.md")

# tokens.css: solo il blocco :root del CSS reale
css = (R / "assets/css/v2.css").read_text(encoding="utf-8")
root = re.search(r":root\{.*?\n\}", css, re.S).group(0)
(K / "tokens.css").write_text("/* Variabili di marca ORBIT (copia del blocco :root di assets/css/v2.css) */\n" + root + "\n", encoding="utf-8")

# segnaposto per la foto dell'autore
from PIL import Image, ImageDraw
im = Image.new("RGB", (800, 1000), "#0A1730"); d = ImageDraw.Draw(im)
for r in (120, 220, 320):
    d.ellipse((400 - r, 500 - r, 400 + r, 500 + r), outline=(242, 129, 29) if r == 220 else (60, 80, 120), width=3)
d.ellipse((400 + 220 - 14, 500 - 14, 400 + 220 + 14, 500 + 14), fill=(242, 129, 29))
im.save(K / "assets/img/author-placeholder.png")

# pagine di riferimento "ripulite"
def pulisci(h):
    h = re.sub(r'\s*<script src="[^"]*(?:consent|dynamic-stats)\.js"></script>', "", h)
    h = h.replace("393319241103", "39XXXXXXXXXX").replace("+39 331 924 1103", "+39 XXX XXX XXXX")
    h = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "email@example.com", h)
    h = h.replace("Via Mac Mahon 45", "Via Esempio 1")
    h = re.sub(r'(<div class="testimonial-name">)[^<]*(</div>)', r"\1Nome C.\2", h)
    h = re.sub(r'(<div class="testimonial-mark">"</div>\s*<p>)[^<]*(</p>)', r"\1Testo di esempio di una recensione (segnaposto).\2", h)
    h = re.sub(r'<span data-dynamic="age">\d+</span>', "XX", h)
    h = h.replace("assets/img/author-matteo.jpeg", "assets/img/author-placeholder.png")
    h = re.sub(r'(<img src="[^"]*author-placeholder.png"[^>]*alt=")[^"]*(")', r"\1Foto dell'autore (segnaposto)\2", h)
    return h
for src, dst in [("index.html", "index.html"), ("blog/index.html", "blog/index.html"),
                 ("blog/come-risolvere-equazioni-secondo-grado/index.html", "blog/come-risolvere-equazioni-secondo-grado/index.html")]:
    t = K / dst; t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(pulisci((R / src).read_text(encoding="utf-8")), encoding="utf-8")
# l'indice del blog e il post usano il post "Metodo": nel kit il collegamento resta, la pagina no (404 volontario)
# ---- verifica di sicurezza: nessun dato personale, chiavi o riferimenti esterni nel kit
vietati = [r"331\s?924", r"393319241103", r"Mac Mahon", r"G-YY2LC22Q1R", r"xrq9zhbsk7", r"Marco R\.", r"Sara D\.", r"Paola D\.", r"@gmail\.com", r"@pec\.it", r"author-matteo", r"consent\.js"]
trovati = []
for p in K.rglob("*"):
    if p.is_file() and p.suffix.lower() in (".html", ".css", ".js", ".md", ".txt"):
        t = p.read_text(encoding="utf-8", errors="ignore")
        for v in vietati:
            if re.search(v, t):
                trovati.append((str(p.relative_to(K)), v))
trovati = [x for x in trovati if not (x[0] in ("BRAND.md", "LEGGIMI.md", "MESSAGGIO_SESSIONE.md") and x[1] in (r"consent\.js",))]
assert not trovati, trovati
est = []
for p in K.rglob("*.html"):
    est += re.findall(r'<(?:link|script|img|iframe|source)\b[^>]*?(?:src|href)="(https?://[^"]+)"', p.read_text(encoding="utf-8"))
est += [u for p in K.rglob("*.css") for u in re.findall(r"url\((https?://[^)]+)\)", p.read_text(encoding="utf-8"))]
est = [u for u in est if not u.startswith("https://orbitripetizioni.it/")]   # canonical del dominio: non è una richiesta di risorse
assert not est, est
# zip
zp = R / "brand-kit.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(K.rglob("*")):
        if p.is_file():
            z.write(p, "brand-kit/" + str(p.relative_to(K)))
print(f"{sum(1 for _ in K.rglob('*') if _.is_file())} file, zip {zp.stat().st_size // 1024} KB: {zp}")

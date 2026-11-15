#!/usr/bin/env python3
"""Kit minimo per le pagine clienti del registro: solo brand (colori, font, componenti), senza dati personali.
Uso: python3 crea_kit_registro.py <cartella-di-lavoro-nuova>  ->  <repo>/kit-registro.zip"""
import sys, shutil, pathlib, zipfile, re
R = pathlib.Path(__file__).resolve().parents[2]
K = pathlib.Path(sys.argv[1]) / "kit-registro"
assert not K.exists(); K.mkdir(parents=True)
def cp(src, dst):
    (K / dst).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(R / src, K / dst)
b = "bozze/brand/registro/"
for f, d in [("brand-registro.css", "assets/css/brand-registro.css"), ("esempio-prenotazione.html", "esempio-prenotazione.html"),
             ("BRAND_REGISTRO.md", "BRAND_REGISTRO.md"), ("MESSAGGIO_REGISTRO.md", "MESSAGGIO_REGISTRO.md")]:
    cp(b + f, d)
cp("assets/css/fonts.css", "assets/css/fonts.css")
for p in (R / "assets/fonts").iterdir():
    cp(f"assets/fonts/{p.name}", f"assets/fonts/{p.name}")
for f in ["logo-mark.png", "logo.png", "favicon-16.png", "favicon-32.png", "apple-touch-icon.png"]:
    cp(f"assets/img/{f}", f"assets/img/{f}")
cp("favicon.ico", "favicon.ico")
# controllo: nessun dato personale o riferimento esterno
vietati = [r"331\s?924", r"393319241103", r"Mac Mahon", r"G-YY2LC22Q1R", r"xrq9zhbsk7", r"@gmail\.com", r"@pec\.it"]
for p in K.rglob("*"):
    if p.is_file() and p.suffix in (".html", ".css", ".md", ".txt"):
        t = p.read_text(encoding="utf-8")
        for v in vietati:
            assert not re.search(v, t), (p.name, v)
        assert not re.search(r'(?:src|href)="https?://', t) and not re.search(r"url\(https?://", t), p.name
zp = R / "kit-registro.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(K.rglob("*")):
        if p.is_file():
            z.write(p, "kit-registro/" + str(p.relative_to(K)))
print(sum(1 for _ in K.rglob("*") if _.is_file()), "file,", zp.stat().st_size // 1024, "KB:", zp)

#!/usr/bin/env python3
"""Mostra le prossime N lezioni da costruire. Uso: python3 prossime.py [N]
Ordine: 1) prima ondata (marcate * in albero.txt); 2) guide già iniziate (si finiscono i gruppi); 3) il resto, nell'ordine dell'albero.
Salta ciò che esiste già (cartella blog/<slug>/) o è segnato ✓, ~ o già online."""
import sys, pathlib, runpy, io, contextlib, json
R = pathlib.Path(__file__).resolve().parents[2]
sys.argv = ["indice.py"]
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(R / "bozze/strumenti/indice.py"))
mat = ns["mat"]
voci, ordine = [], 0
for m in mat:
    if m["nome"] in ("Prossimamente",):
        continue
    for l in m["livelli"]:
        for a in l["argomenti"]:
            iniziata = any((R / "blog" / z["slug"] / "index.html").exists() for z in a["lezioni"])
            for z in a["lezioni"]:
                fatta = (R / "blog" / z["slug"] / "index.html").exists() or z["stato"] in ("fatta", "bozza", "online")
                if fatta:
                    continue
                prio = 0 if z["stato"] == "prossima" else (1 if iniziata else 2)
                voci.append((prio, ordine, {"slug": z["slug"], "titolo": z["t"], "materia": m["nome"], "livello": l["nome"], "guida": a["nome"], "formati": a["formati"]}))
                ordine += 1
voci.sort(key=lambda v: (v[0], v[1]))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
tot = len(voci)
print(json.dumps({"rimanenti": tot, "prossime": [v[2] for v in voci[:n]]}, ensure_ascii=False, indent=1))

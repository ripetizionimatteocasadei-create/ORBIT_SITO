"""Verifica calcola() di assets/js/multipli.js con sympy per tutte le coppie dello slider (2..60). Uso: python verifica_multipli.py"""
import json, subprocess, sys, pathlib
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "multipli.js"
js = f"""
const M = require({json.dumps(str(JS))}); const out = [];
for (let a = 2; a <= 60; a++) for (let b = 2; b <= 60; b++) {{ const r = M.calcola(a, b); out.push([r, M.letturaHtml(r, 'mcd'), M.letturaHtml(r, 'mcm')]); }}
process.stdout.write(JSON.stringify(out));
"""
res = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for r, l1, l2 in res:
    a, b = r["a"], r["b"]
    g, m = int(sp.igcd(a, b)), int(sp.ilcm(a, b))
    ok = (r["divA"] == sp.divisors(a) and r["divB"] == sp.divisors(b) and r["comuni"] == sp.divisors(g)
          and r["mcd"] == g and r["mcm"] == m and r["multipli"] == list(range(max(a, b), m + 1, max(a, b)))
          and f"= {g}." in l1 and l2.endswith(f"= {m}."))
    err += not ok
print(f"{len(res)} coppie (2..60): differenze con sympy = {err}")
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

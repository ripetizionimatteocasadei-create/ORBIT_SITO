"""Verifica con sympy le funzioni pure di assets/js/proporzioni.js (percentuali; proprietà delle proporzioni). Uso: python verifica_proporzioni.py"""
import json, subprocess, sys, pathlib
from sympy import Rational as R

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "proporzioni.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ pc: [], pp: [] }};
for (let p = 0; p <= 100; p += 5) for (let n = 20; n <= 500; n += 20) for (const m of ['parte', 'sconto', 'aumento']) o.pc.push(M.percento(p, n, m));
for (let a = 1; a <= 12; a++) for (let b = 1; b <= 12; b++) for (let k = 2; k <= 6; k++) for (const m of ['base', 'permutare', 'invertire', 'comporre']) o.pp.push(M.proporzione(a, b, k, m));
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for r in o["pc"]:
    parte = R(r["p"], 100) * r["n"]
    atteso = {"parte": parte, "sconto": r["n"] - parte, "aumento": r["n"] + parte}[r["modo"]]
    err += not (r["parte"] == parte and r["finale"] == atteso and parte.is_integer)
for r in o["pp"]:
    a, b, c, d = r["t"]
    err += not (R(a, b) == R(c, d) and r["estremi"] == a * d and r["medi"] == b * c and a * d == b * c)
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

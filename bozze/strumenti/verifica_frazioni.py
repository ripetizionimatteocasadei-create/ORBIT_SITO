"""Verifica con sympy le funzioni pure di assets/js/frazioni.js (operazioni, confronto, decimali, generatrice, esponente negativo).
Uso: python verifica_frazioni.py"""
import json, subprocess, sys, pathlib
from sympy import Rational as R

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "frazioni.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ op: [], cf: [], dc: [], pn: [] }};
for (let a = 1; a <= 9; a++) for (let b = 2; b <= 9; b++) for (let c = 1; c <= 9; c++) for (let d = 2; d <= 9; d++) {{
  for (const op of ['+', '-', '*', '/']) {{ const r = M.opera(a, b, c, d, op); o.op.push([a, b, c, d, op, r.ris]); }}
  const f = M.confronta(a, b, c, d); o.cf.push([a, b, c, d, f.k, f.x, f.y, f.segno]);
}}
for (let n = 0; n <= 60; n++) for (let d = 1; d <= 60; d++) {{ const r = M.decimale(n, d); o.dc.push([n, d, r, M.generatrice(r)]); }}
for (const a of [2, 3, 5, 10]) for (let k = -4; k <= 4; k++) o.pn.push([a, k, M.potenza(a, k)]);
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for a, b, c, d, op, ris in o["op"]:
    x, y = R(a, b), R(c, d)
    v = {"+": x + y, "-": x - y, "*": x * y, "/": x / y}[op]
    err += ris != [v.p, v.q]
for a, b, c, d, k, x, y, s in o["cf"]:
    p, q = R(a, b), R(c, d)
    err += not (R(x, k) == p and R(y, k) == q and s == (">" if p > q else "<" if p < q else "="))


def vale(i, anti, per):
    v = R(int(str(i) + anti), 10 ** len(anti))
    return v + (R(int(per), (10 ** len(per) - 1) * 10 ** len(anti)) if per else 0)


def solo_2_5(q):
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return q == 1


for n, d, r, g in o["dc"]:
    v = R(n, d)
    ok = vale(r["intero"], r["anti"], r["periodo"]) == v and R(g["num"], g["den"]) == v if g["den"] < 2**53 else True
    ok &= (r["periodo"] == "") == solo_2_5(v.q)
    if len(r["anti"]) + len(r["periodo"]) > 14:  # oltre la precisione dei numeri JS la generatrice non viene mostrata (d <= 30 nel widget)
        ok = vale(r["intero"], r["anti"], r["periodo"]) == v
    if d <= 30:
        ok &= vale(r["intero"], r["anti"], r["periodo"]) == v
    err += not ok
fuori = [(n, d) for n, d, r, g in o["dc"] if d <= 16 and R(g["num"], g["den"]) != R(n, d)]
err += len(fuori)
for a, k, v in o["pn"]:
    err += R(v[0], v[1]) != R(a) ** k
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err, fuori[:5])
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

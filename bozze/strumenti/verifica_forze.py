"""Verifica con sympy le funzioni pure di assets/js/forze.js (peso; legge di Hooke). Uso: python verifica_forze.py"""
import json, subprocess, sys, pathlib
from sympy import Rational as R

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "forze.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ fp: [], hk: [] }};
for (let m = 1; m <= 100; m++) for (const g of [98, 16, 37, 248]) {{ const r = M.peso(m, g); o.fp.push([r, M.fpLettura(r)]); }}
for (let k = 10; k <= 100; k += 10) for (let F = 0; F <= 10; F++) {{ const r = M.molla(k, F); o.hk.push([r, M.hkLettura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def it(q):
    d = int(q * 10 + R(1, 2))                      # mezzo per eccesso, come nel widget
    s = f"{d // 10},{d % 10}"
    return s[:-2] if s.endswith(",0") else s


err = 0
for r, t in o["fp"]:
    P = R(r["g10"], 10) * r["m"]
    err += not (abs(r["P"] - float(P)) < 1e-9 and f"pesa {it(P)} N" in t)
for r, t in o["hk"]:
    cm = R(r["F"], r["k"]) * 100
    segno = "=" if (cm * 10).is_integer else "≈"
    err += not (abs(r["cm"] - float(cm)) < 1e-9 and f"allungamento {segno} {it(cm)} cm" in t)
js2 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ at: [], rv: [] }};
for (let m = 1; m <= 20; m++) for (let F = 0; F <= 100; F++) {{ for (const s of ['legno', 'gomma', 'ghiaccio']) {{ const r = M.attrito(m, F, s); o.at.push([r, M.atFigura(r)]); }}
  for (const s of ['appoggio', 'spinge', 'solleva']) {{ const r = M.vincolo(m, F, s); o.rv.push([r, M.rvFigura(r)]); }} }}
process.stdout.write(JSON.stringify(o));
"""
o2 = json.loads(subprocess.run(["node", "-e", js2], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
for r, t in o2["at"]:
    mus, mud = {"legno": (R(1, 2), R(3, 10)), "gomma": (R(1), R(4, 5)), "ghiaccio": (R(3, 100), R(2, 100))}[r["sup"]]
    P = R(98, 10) * r["m"]
    fermo = r["F"] <= mus * P
    A = r["F"] if fermo else mud * P
    err += not (r["fermo"] == fermo and f"massimo statico {it(mus * P)} N" in t and f"attrito {it(A)} N" in t)
for r, t in o2["rv"]:
    P = R(98, 10) * r["m"]
    N = max(0, P + {"appoggio": 0, "spinge": r["F"], "solleva": -r["F"]}[r["modo"]])
    err += f"reazione N = {it(N)} N" not in t
o.update(o2)
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

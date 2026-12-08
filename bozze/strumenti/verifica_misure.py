"""Verifica con sympy le funzioni pure di assets/js/misure.js (prefissi del SI, notazione scientifica, ordine di grandezza).
Uso: python verifica_misure.py"""
import json, subprocess, sys, pathlib
from sympy import Rational as R

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "misure.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ si: [], ns: [] }};
for (let i = 0; i < 8; i++) for (const u of ['m', 'g', 's']) o.si.push(M.prefisso(i, u));
for (let c = 10; c <= 99; c++) for (let n = -9; n <= 9; n++) o.ns.push(M.notazione(c, n));
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
val = lambda s: R(s.replace(" ", "").replace(",", "."))
ATTESI = [9, 6, 3, 0, -2, -3, -6, -9]
err = 0
for r in o["si"]:
    err += not (r["k"] == ATTESI[r["i"]] and val(r["valore"]) == R(10) ** r["k"])
for r in o["ns"]:
    v = R(r["cifre"], 10) * R(10) ** r["n"]
    err += not (val(r["mantissa"]) == R(r["cifre"], 10) and val(r["esteso"]) == v)
    err += r["ordine"] != (r["n"] + 1 if R(r["cifre"], 10) >= 5 else r["n"])
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

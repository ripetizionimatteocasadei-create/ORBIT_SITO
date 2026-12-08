"""Verifica con sympy le funzioni pure di assets/js/misure.js (prefissi del SI, notazione scientifica, ordine di grandezza).
Uso: python verifica_misure.py"""
import json, subprocess, sys, pathlib
from sympy import Rational as R

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "misure.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ si: [], ns: [] }};
for (let i = 0; i < 8; i++) for (const u of ['m', 'g', 's']) o.si.push(M.prefisso(i, u));
for (let c = 10; c <= 99; c++) for (let n = -9; n <= 9; n++) o.ns.push(M.notazione(c, n));
o.um = []; for (let i = 0; i < 7; i++) for (const p of [1, 2, 3]) o.um.push(M.equivalenza(i, p));
o.in = []; for (let a = 180; a <= 230; a++) for (let b = 180; b <= 230; b++) for (const c of [180, 193, 205, 207, 219, 230]) o.in.push(M.incertezza(a, b, c));
o.de = []; for (const d of [7, 9, 27, 79]) for (let V = 10; V <= 500; V += 10) o.de.push(M.densita(d, V));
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
for r in o["um"]:
    err += val(r["valore"]) != R(10) ** ((r["i"] - 3) * r["p"])
mezzo_su = lambda x, p: int((x / p + R(1, 2)) // 1) * p
for r in o["in"]:
    e = max(R(max(r["t"]) - min(r["t"]), 2), R(1))
    p = 1 if e < R(19, 2) else 10
    err += not (r["errore"] == mezzo_su(e, p) and r["valore"] == mezzo_su(R(sum(r["t"]), 3), p) and r["cifre"] == (2 if p == 1 else 1))
for r in o["de"]:
    err += not (val(r["massa"]) == R(r["d10"] * r["V"], 10) and r["galleggia"] == (R(r["d10"], 10) < 1))
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

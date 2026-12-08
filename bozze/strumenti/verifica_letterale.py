"""Verifica con sympy le funzioni pure di assets/js/letterale.js (monomi e polinomi). Uso: python verifica_letterale.py"""
import json, re, subprocess, sys, pathlib
from sympy import symbols, Rational as R, expand
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "letterale.js"
x = symbols("x")
T = standard_transformations + (implicit_multiplication_application,)


def leggi(s):
    s = s.replace("−", "-")
    for i, a in enumerate("²³⁴⁵⁶⁷⁸", 2):
        s = s.replace(a, f"**{i}")
    s = re.sub(r"(\d+)/(\d+)", r"(\1/\2)", s)
    return parse_expr(s, transformations=T, local_dict={"x": x})


js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ mn: [], pl: [] }};
for (let a = -6; a <= 6; a++) for (let b = -6; b <= 6; b++) for (let m = 0; m <= 4; m++) for (let n = 0; n <= 4; n++) for (const s of ['somma', 'prodotto', 'quoziente']) o.mn.push(M.monomi(a, m, b, n, s));
for (let a = -4; a <= 4; a++) for (let b = -4; b <= 4; b++) for (let c = -4; c <= 4; c++) for (let d = -4; d <= 4; d++) for (const s of ['somma', 'differenza', 'prodotto']) o.pl.push(M.polinomi(a, b, c, d, s));
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
cache = {}


def val(s):
    if s not in cache:
        cache[s] = leggi(s)
    return cache[s]


for r in o["mn"]:
    A, B = r["a"] * x ** r["m"], r["b"] * x ** r["n"]
    if r["modo"] == "somma":
        possibile = r["a"] == 0 or r["b"] == 0 or r["m"] == r["n"]
        atteso = A + B
    elif r["modo"] == "prodotto":
        possibile, atteso = True, A * B
    else:
        possibile = r["b"] != 0 and (r["a"] == 0 or r["m"] >= r["n"])
        atteso = A / B if r["b"] else None
    if (r["ris"] is None) == possibile:
        err += 1
    elif possibile:
        err += val(r["ris"]) != atteso
for r in o["pl"]:
    P, Q = val(r["P"]), val(r["Q"])
    atteso = expand({"somma": P + Q, "differenza": P - Q, "prodotto": P * Q}[r["modo"]])
    err += val(r["ris"]) != atteso
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

"""Verifica confronta() di assets/js/proprieta.js (widget delle proprietà delle operazioni):
(1) tutti i casi a, b, c tra -12 e 12 per le quattro operazioni, con il calcolo esatto (Fraction);
(2) un campione confrontato con sympy (valori e uguaglianza delle due scritture). Uso: python3 verifica_proprieta.py"""
import json, subprocess, sys, pathlib, random
from fractions import Fraction as F
import sympy as sp

QUI = pathlib.Path(__file__).resolve().parent
JS = QUI.parents[1] / "assets" / "js" / "proprieta.js"
OPS = ["+", "-", "*", ":"]
casi = [(a, b, c, o) for a in range(-12, 13) for b in range(-12, 13) for c in range(-12, 13) for o in OPS]
js = f"""
const {{ confronta }} = require({json.dumps(str(JS))});
const casi = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = casi.map(([a,b,c,o]) => confronta(a,b,c,o).map(t => [t.vs, t.vd, t.esito, t.vsTxt, t.vdTxt]));
process.stdout.write(JSON.stringify(out));
"""
res = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(casi), capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def op(o, x, y):
    if x is None or y is None: return None
    if o == "+": return x + y
    if o == "-": return x - y
    if o == "*": return x * y
    return None if y == 0 else x / y


def atteso(a, b, c, o):
    A, B, C = F(a), F(b), F(c)
    return [(op(o, A, B), op(o, B, A)),
            (op(o, op(o, A, B), C), op(o, A, op(o, B, C))),
            (op(o, A, B + C), op("+", op(o, A, B), op(o, A, C)))]


def fr(v): return None if v is None else F(v["n"], v["d"])
def testo(v): return "non definito" if v is None else ("−" if v < 0 else "") + (f"{abs(v.numerator)}" if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}")


err = 0
for (a, b, c, o), righe in zip(casi, res):
    for (vs, vd), (js_vs, js_vd, esito, ts, td) in zip(atteso(a, b, c, o), righe):
        es = "non definito" if (vs is None or vd is None) else ("uguali" if vs == vd else "diversi")
        if fr(js_vs) != vs or fr(js_vd) != vd or esito != es or ts != testo(vs) or td != testo(vd):
            err += 1
            if err < 6: print("DIVERSO", a, b, c, o, vs, vd, js_vs, js_vd, esito)
print(f"{len(casi)} casi x 3 proprietà: differenze con il calcolo esatto = {err}")

# le proprietà note: + e * commutative e associative, * distributiva sull'addizione (in tutti i casi)
for (a, b, c, o), righe in zip(casi, res):
    if o in "+*":
        assert righe[0][2] == "uguali" and righe[1][2] == "uguali", (a, b, c, o)
    if o == "*":
        assert righe[2][2] == "uguali"
# sottrazione e divisione: esiste almeno un controesempio per ciascuna proprietà
for o in "-:":
    for k in range(3):
        assert any(r[k][2] == "diversi" for (a, b, c, oo), r in zip(casi, res) if oo == o), (o, k)

# confronto con sympy su un campione
rnd = random.Random(7)
camp = rnd.sample(list(zip(casi, res)), 600)
S = {"+": lambda x, y: x + y, "-": lambda x, y: x - y, "*": lambda x, y: x * y, ":": lambda x, y: sp.nan if (y == 0 or x is sp.nan or y is sp.nan) else x / y}
err2 = 0
for (a, b, c, o), righe in camp:
    f = S[o]; A, B, C = sp.Integer(a), sp.Integer(b), sp.Integer(c)
    try:
        exp = [(f(A, B), f(B, A)), (f(f(A, B), C), f(A, f(B, C))), (f(A, B + C), f(A, B) + f(A, C))]
    except ZeroDivisionError:
        continue
    for (x, y), r in zip(exp, righe):
        if x.has(sp.nan) or y.has(sp.nan) or x is sp.nan or y is sp.nan or x == sp.zoo or y == sp.zoo:
            ok = r[2] == "non definito"
        else:
            ok = sp.Rational(r[0]["n"], r[0]["d"]) == x and sp.Rational(r[1]["n"], r[1]["d"]) == y and (r[2] == "uguali") == (sp.simplify(x - y) == 0)
        if not ok:
            err2 += 1
            if err2 < 6: print("SYMPY DIVERSO", a, b, c, o, x, y, r)
print(f"{len(camp)} casi confrontati con sympy: differenze = {err2}")
print("ESITO:", "tutto corretto" if err == 0 and err2 == 0 else "ERRORI")
sys.exit(0 if err == 0 and err2 == 0 else 1)

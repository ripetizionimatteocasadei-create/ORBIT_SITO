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
js2 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ pn: [], cb: [] }};
for (let a = 1; a <= 5; a++) for (let b = -9; b <= 9; b++) for (const s of ['quadrato', 'differenza']) {{ const r = M.notevole(a, b, s); o.pn.push([r, M.pnFigura(r)]); }}
for (let a = 1; a <= 3; a++) for (let b = -5; b <= 5; b++) for (const s of ['cubo', 'somma']) {{ const r = M.cubo(a, b, s); o.cb.push([r, M.cbFigura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o2 = json.loads(subprocess.run(["node", "-e", js2], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
for r, t in o2["pn"]:
    P = r["a"] * x + r["b"]
    atteso = expand(P ** 2 if r["modo"] == "quadrato" else P * (r["a"] * x - r["b"]))
    err += not (val(r["ris"]) == atteso and f"= {r['ris']}" in t)
for r, t in o2["cb"]:
    a, b = r["a"], r["b"]
    atteso = expand((a * x + b) ** 3 if r["modo"] == "cubo" else (a * x + b) * val(r["T"]))
    err += not (val(r["ris"]) == atteso and val(r["T"]) == expand(a * a * x ** 2 - a * b * x + b * b) and f"= {r['ris']}" in t)
o.update(o2)
js3 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ dv: [], rf: [] }};
for (let b = -9; b <= 9; b++) for (let c = -9; c <= 9; c++) for (const s of ['meno1', 'piu2', 'quad']) o.dv.push(M.divisione(b, c, s));
for (let b = -5; b <= 5; b++) for (let c = -5; c <= 5; c++) for (let d = -6; d <= 6; d++) for (const k of [1, 2, -1]) o.rf.push(M.ruffini(b, c, d, k));
process.stdout.write(JSON.stringify(o));
"""
o3 = json.loads(subprocess.run(["node", "-e", js3], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
from sympy import div
for r in o3["dv"]:
    q, resto = div(val(r["A"]), val(r["B"]), x)
    err += not (val(r["Q"]) == q and val(r["R"]) == resto)
for r in o3["rf"]:
    q, resto = div(val(r["P"]), x - r["k"], x)
    err += not (val(r["Q"]) == q and r["R"] == resto)
o.update(o3)
import json as J_, subprocess as S_, pathlib as P_
from sympy import expand as ex_
o4 = J_.loads(S_.run(["node", "-e", "const M=require('./assets/js/letterale.js'),o={rc:[],sn:[]};for(let a=1;a<=9;a++)for(let b=1;b<=9;b++){for(const m of ['totale','parziale','segno'])o.rc.push(M.raccogli(a,b,m));for(const m of ['differenza','quadrato','cubi'])o.sn.push(M.scompone(a,b,m))}console.log(JSON.stringify(o))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=P_.Path(__file__).resolve().parents[2]).stdout)
for r in o4["rc"] + o4["sn"]:
    err += not (ex_(val(r["F"])) == ex_(val(r["P"])))
o.update(o4)
from sympy import gcd as gc_, lcm as lc_
o5 = J_.loads(S_.run(["node", "-e", "const M=require('./assets/js/letterale.js'),o={tr:[],mm:[]};for(let a=-7;a<=7;a++)for(let b=-7;b<=7;b++)for(const m of ['1','2','3'])o.tr.push(M.trinomio(a,b,m));for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(const m of ['quadrati','trinomio','numeri'])o.mm.push(M.comuni(a,b,m));console.log(JSON.stringify(o))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=P_.Path(__file__).resolve().parents[2]).stdout)
for r in o5["tr"]:
    err += not (ex_(val(r["F"])) == ex_(val(r["P"])) == ex_((r["k"] * x + r["a"]) * (x + r["b"])))
for r in o5["mm"]:
    A_, B_ = ex_(val(r["A"])), ex_(val(r["B"]))
    err += not (ex_(val(r["D"])) == ex_(gc_(A_, B_)) and ex_(val(r["M"])) == ex_(lc_(A_, B_)))
o.update(o5)
o6 = J_.loads(S_.run(["node", "-e", "const M=require('./assets/js/letterale.js'),o={fa:[]};for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(const m of ['somma','differenza','quoziente'])o.fa.push([a,b,m,M.frazalg(a,b,m)]);console.log(JSON.stringify(o))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=P_.Path(__file__).resolve().parents[2]).stdout)
from sympy import cancel as ca_
for a_, b_, m_, r in o6["fa"]:
    A_, B_ = 1 / (x + a_), 1 / (x + b_)
    atteso_ = A_ + B_ if m_ == "somma" else A_ - B_ if m_ == "differenza" else A_ / B_
    err += not (ca_(val(r["R"]) - atteso_) == 0 and ca_(val(r["A"]) - A_) == 0 and sorted(r["esclusi"]) == sorted({-a_, -b_}))
o.update(o6)
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

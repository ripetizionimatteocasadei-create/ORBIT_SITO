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
js3 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ pm: [], pi: [] }};
for (let a = 1; a <= 20; a++) for (let b = 1; b <= 20; b++) for (const s of ['perp', 'stesso', 'opposte']) {{ const r = M.punto(a, b, s); o.pm.push([r, M.pmFigura(r)]); }}
for (let m = 1; m <= 20; m++) for (let h = 0; h <= 90; h += 5) for (const s of ['liscio', 'ruvido']) {{ const r = M.piano(m, h, s); o.pi.push([r, M.piFigura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o3 = json.loads(subprocess.run(["node", "-e", js3], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
from sympy import sqrt, floor


def circa(q):
    d = int(floor(q * 10 + R(1, 2)))
    s = f"{d // 10},{d % 10}"
    return ("= " if (q * 10).is_integer else "≈ ") + (s[:-2] if s.endswith(",0") else s)


for r, t in o3["pm"]:
    a, b = r["a"], r["b"]
    Ris = {"stesso": a + b, "opposte": abs(a - b), "perp": sqrt(a * a + b * b)}[r["modo"]]
    err += f"equilibrante {circa(R(Ris) if not hasattr(Ris, 'is_integer') else Ris)} N" not in t
for r, t in o3["pi"]:
    Pp = R(98, 10) * r["m"]
    par, perp = Pp * r["h"] / 100, Pp * sqrt(10000 - r["h"] ** 2) / 100
    err += not (f"lungo il piano {circa(par)} N" in t and f"contro il piano {circa(perp)} N" in t)
    atteso = max(0.0, float(par) - (0.5 * float(perp) if r["modo"] == "ruvido" else 0))
    err += abs(r["serve"] - atteso) > 1e-9
o.update(o3)
js4 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ mo: [], cp: [] }};
for (let F = 0; F <= 50; F++) for (let d = 0; d <= 100; d += 5) {{ for (const s of ['perp', 'obliqua', 'parallela']) {{ const r = M.momento(F, d, s); o.mo.push([r, M.moFigura(r)]); }}
  for (const s of ['antiorario', 'orario']) {{ const r = M.coppia(F, d, s); o.cp.push([r, M.cpFigura(r)]); }} }}
process.stdout.write(JSON.stringify(o));
"""
o4 = json.loads(subprocess.run(["node", "-e", js4], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def due(q):
    c = int(floor(abs(q) * 100 + R(1, 2)))
    s = f"{c // 100},{c % 100:02d}".rstrip("0").rstrip(",")
    return ("−" if q < 0 and c else "") + s


for r, t in o4["mo"]:
    seno = {"perp": R(1), "obliqua": R(1, 2), "parallela": R(0)}[r["modo"]]
    err += not (f"braccio {due(R(r['cm'], 100) * seno)} m" in t and f"M = {due(R(r['F'] * r['cm'], 100) * seno)} N·m" in t)
for r, t in o4["cp"]:
    err += f"M = {due(R(r['F'] * r['cm'], 100) * (-1 if r['verso'] == 'orario' else 1))} N·m" not in t
o.update(o4)
js5 = f"""
const M = require({json.dumps(str(JS))}); const o = {{ br: [], lv: [] }};
for (let a = 1; a <= 10; a++) for (let b = 1; b <= 10; b++) for (const L of [50, 100, 200]) {{ const r = M.baricentro(a, b, L); o.br.push([r, M.brFigura(r)]); }}
for (let m = 10; m <= 100; m += 5) for (let b = 10; b <= 100; b += 5) for (const R of [60, 120, 240]) {{ const r = M.leva(m, b, R); o.lv.push([r, M.lvFigura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o5 = json.loads(subprocess.run(["node", "-e", js5], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def uno(q):
    d = int(floor(q * 10 + R(1, 2)))
    s = f"{d // 10},{d % 10}"
    return s[:-2] if s.endswith(",0") else s


for r, t in o5["br"]:
    q = R(r["L"] * r["m2"], r["m1"] + r["m2"])
    err += f"G a {'' if (q * 10).is_integer else 'circa '}{uno(q)} cm" not in t
for r, t in o5["lv"]:
    q = R(r["R"] * r["br"], r["bm"])
    tipo = "vantaggiosa" if r["bm"] > r["br"] else "svantaggiosa" if r["bm"] < r["br"] else "indifferente"
    err += not (f"forza motrice {'=' if (q * 10).is_integer else '≈'} {uno(q)} N" in t and f"leva {tipo}" in t)
o.update(o5)
o6 = json.loads(subprocess.run(["node", "-e", "const M=require('./assets/js/forze.js'),o=[];for(let q=0;q<=800;q+=80)for(let x=0;x<=400;x+=50)for(const P of [0,200,400]){const r=M.trave(q,x,P);o.push([r,M.erFigura(r)])}console.log(JSON.stringify({er:o}))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=__import__("pathlib").Path(__file__).resolve().parents[2]).stdout)
for r, t in o6["er"]:
    from sympy import symbols as sy, solve as so
    a_, b_ = sy("a b")
    s_ = so([a_ + b_ - r["P"] - r["Q"], b_ * 400 - r["P"] * 200 - r["Q"] * r["x"]], [a_, b_])
    err += not (s_[a_] == r["RA"] and s_[b_] == r["RB"] and f"appoggio A: {s_[a_]} N" in t and f"appoggio B: {s_[b_]} N" in t)
o.update(o6)
o7 = json.loads(subprocess.run(["node", "-e", "const M=require('./assets/js/forze.js'),o={st:[],ps:[]};for(let h=0;h<=30;h++)for(const d of [920,1000,1030]){const r=M.stevin(h,d);o.st.push([r,M.stFigura(r)])}for(let f=10;f<=200;f+=10)for(let d=10;d<=50;d+=10)for(const n of [10,20,50]){const r=M.pascal(f,d,n);o.ps.push([r,M.psFigura(r)])}console.log(JSON.stringify(o))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=__import__("pathlib").Path(__file__).resolve().parents[2]).stdout)
from sympy import Rational as Q_
for r, t in o7["st"]:
    pl = r["d"] * Q_(98, 10) * r["h"]
    err += not (pl == r["pl"] and r["tot"] == 101300 + pl and f"liquido: {pl} Pa" in t and f"totale: {101300 + pl} Pa" in t)
for r, t in o7["ps"]:
    s2 = Q_(r["d"], r["n"])
    uno_ = str(s2) if s2.q == 1 else ("%.1f" % float(s2)).replace(".", ",")
    assert (s2 * 10).is_integer
    err += not (r["F2"] == r["f"] * r["n"] and f"grande: {r['f'] * r['n']} N" in t and f"sale di {uno_} cm" in t)
o.update(o7)
o8 = json.loads(subprocess.run(["node", "-e", "const M=require('./assets/js/forze.js'),o={vc:[],ar:[]};for(let h=0;h<=68;h++)for(const d of [800,1000,13600]){const r=M.vasi(h,d);o.vc.push([r,M.vcFigura(r)])}for(let d=200;d<=2000;d+=100)for(let V=1;V<=20;V++)for(const l of [920,1000,1030]){const r=M.archimede(d,V,l);o.ar.push([r,M.arFigura(r)+M.arLettura(r)])}console.log(JSON.stringify(o))"], capture_output=True, text=True, encoding="utf-8", check=True, cwd=__import__("pathlib").Path(__file__).resolve().parents[2]).stdout)


def cm_(q):
    n = int(q * 10 + Q_(1, 2))
    return ("" if (q * 10).is_integer else "circa ") + (str(n // 10) if n % 10 == 0 else f"{n // 10},{n % 10}")


for r, t in o8["vc"]:
    err += not (f"altro liquido: {cm_(Q_(1000 * r['h1'], r['d2']))} cm" in t and f"acqua: {r['h1']} cm" in t)
for r, t in o8["ar"]:
    P_, S_ = Q_(r["d"] * r["V"] * 98, 10000), Q_(r["dl"] * r["V"] * 98, 10000)
    e_ = "galleggia" if P_ < S_ else "affonda" if P_ > S_ else "resta sospeso"
    ok_ = f"peso: {cm_(P_)} N" in t and f"immerso: {cm_(S_)} N" in t and f"il corpo {e_}" in t
    if e_ == "galleggia":
        ok_ = ok_ and f"per {cm_(Q_(100 * r['d'], r['dl']))}% del volume" in t
    err += not ok_
o.update(o8)
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

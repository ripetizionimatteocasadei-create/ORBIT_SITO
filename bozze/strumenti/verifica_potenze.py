"""Verifica proprieta() di assets/js/potenze.js (widget delle proprietà delle potenze) con sympy:
per ogni base da -3 a 6, esponenti da 0 a 5 e le tre proprietà controlla i due valori, l'esponente risultante,
il numero di fattori disegnati e i casi senza valore (0^0, divisione per 0). Uso: python3 verifica_potenze.py"""
import json, subprocess, sys, pathlib
import sympy as sp

QUI = pathlib.Path(__file__).resolve().parent
JS = QUI.parents[1] / "assets" / "js" / "potenze.js"
TIPI = ["prodotto", "quoziente", "potenza"]
casi = [(a, m, n, t) for a in range(-3, 7) for m in range(0, 6) for n in range(0, 6) for t in TIPI]
js = f"""
const {{ proprieta, letturaHtml }} = require({json.dumps(str(JS))});
const casi = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const q = v => v ? [v.n.toString(), v.d.toString()] : null;
const out = casi.map(([a,m,n,t]) => {{ const r = proprieta(a,m,n,t);
  return {{ def: r.definito, k: r.k, vsx: q(r.vsx), vdx: q(r.vdx), ug: r.uguali, val: r.valore || null, fatt: r.fattori, lett: letturaHtml(r) }}; }});
process.stdout.write(JSON.stringify(out));
"""
res = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(casi), capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def Rq(v): return sp.Rational(int(v[0]), int(v[1]))


err = 0
def no(*x):
    global err
    err += 1
    if err < 8: print("DIVERSO", *x)

for (a, m, n, t), r in zip(casi, res):
    A = sp.Integer(a)
    if t == "quoziente":
        definito = a != 0
        sx = (A**m / A**n) if definito else None
        k = m - n
    else:
        definito = not (a == 0 and (m == 0 or n == 0))
        sx = (A**m * A**n if t == "prodotto" else (A**m)**n) if definito else None
        k = m + n if t == "prodotto" else m * n
    if r["def"] != definito or r["k"] != k: no(a, m, n, t, "definito/k"); continue
    # fattori disegnati
    f = r["fatt"]
    if t == "quoziente":
        su, giu = f["sopra"], f["sotto"]
        if len(su) != m or len(giu) != n or sum(c["via"] for c in su) != min(m, n) or sum(c["via"] for c in giu) != min(m, n): no(a, m, n, t, "fattori")
    else:
        g = f["righe"][0]
        att = [m, n] if t == "prodotto" else [m] * n
        if [len(x) for x in g] != att: no(a, m, n, t, "fattori", [len(x) for x in g])
    if not definito:
        if "non ha un valore" not in r["lett"]: no(a, m, n, t, "testo senza valore")
        continue
    dx = A**k  # sympy: con k < 0 dà la frazione 1/a^|k|
    if Rq(r["vsx"]) != sx or Rq(r["vdx"]) != dx or sp.simplify(sx - dx) != 0 or r["ug"] is not True:
        no(a, m, n, t, sx, dx, r["vsx"], r["vdx"])
    testo = ("−" if dx < 0 else "") + (str(abs(sp.numer(dx))) + ("" if sp.denom(dx) == 1 else "/" + str(sp.denom(dx))))
    if r["val"].replace(" ", "") != testo: no(a, m, n, t, "testo valore", r["val"], testo)
print(f"{len(casi)} casi (basi -3..6, esponenti 0..5, 3 proprietà): differenze con sympy = {err}")
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(0 if err == 0 else 1)

"""Verifica con sympy le funzioni pure di assets/js/vettori.js (un vettore; somma e differenza). Uso: python verifica_vettori.py"""
import json, subprocess, sys, pathlib
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "vettori.js"
js = f"""
const V = require({json.dumps(str(JS))}); const o = {{ sv: [], sd: [] }};
for (let m = 1; m <= 6; m++) for (let k = 0; k < 8; k++) for (const op of [false, true]) o.sv.push([m, k, op, V.vettore(m, k, op)]);
for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) for (let g = 0; g <= 180; g += 30) for (const meno of [false, true]) {{ const r = V.somma(a, b, g, meno); o.sd.push([r, V.sdLettura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
VERSI = ["est", "nord-est", "nord", "nord-ovest", "ovest", "sud-ovest", "sud", "sud-est"]
err = 0
for m, k, op, r in o["sv"]:
    j = (k + (4 if op else 0)) % 8
    ang = sp.pi * j / 4
    err += not (r["verso"] == VERSI[j] and abs(r["x"] - float(m * sp.cos(ang))) < 1e-9 and abs(r["y"] - float(m * sp.sin(ang))) < 1e-9)
cos = {g: sp.cos(sp.pi * g / 180) for g in range(0, 181, 30)}
for r, testo in o["sd"]:
    a, b, s = r["a"], r["b"], -1 if r["meno"] else 1
    q = sp.sqrt(a * a + b * b + s * 2 * a * b * cos[r["g"]])
    v = float(sp.N(q, 30))
    err += abs(r["r"] - v) > 1e-6
    err += not testo.endswith(f"{v:.1f}".replace(".", ",").replace(",0", "") + ".")
js2 = f"""
const V = require({json.dumps(str(JS))}); const o = {{ sc: [], pr: [] }};
for (let m = 1; m <= 10; m++) for (let g = 0; g < 360; g += 15) {{ const r = V.componenti(m, g); o.sc.push([r, V.scLettura(r)]); }}
for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) for (let g = 0; g <= 180; g += 30) {{ const r = V.prodotti(a, b, g); o.pr.push([r, V.prLettura(r, 'scalare'), V.prLettura(r, 'vettoriale')]); }}
process.stdout.write(JSON.stringify(o));
"""
o2 = json.loads(subprocess.run(["node", "-e", js2], capture_output=True, text=True, check=True, encoding="utf-8").stdout)


def d1(e):
    x = float(sp.N(e, 30))
    s = f"{abs(x):.1f}".replace(".", ",")
    s = s[:-2] if s.endswith(",0") else s
    return ("−" if x < 0 and s != "0" else "") + s


rad = lambda g: sp.pi * g / 180
for r, t in o2["sc"]:
    x, y = r["m"] * sp.cos(rad(r["g"])), r["m"] * sp.sin(rad(r["g"]))
    err += not (abs(r["x"] - float(x)) < 1e-9 and abs(r["y"] - float(y)) < 1e-9 and f"{d1(x)} (azzurro)" in t and f"{d1(y)} (viola)" in t)
for r, ts, tv in o2["pr"]:
    s, v = r["a"] * r["b"] * sp.cos(rad(r["g"])), r["a"] * r["b"] * sp.sin(rad(r["g"]))
    err += not (abs(r["scalare"] - float(s)) < 1e-9 and abs(r["vettoriale"] - float(v)) < 1e-9 and f" {d1(s)} (a per" in ts and f" {d1(v)}, l’area" in tv)
o.update(o2)
print({k: len(v) for k, v in o.items()}, "differenze con sympy =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

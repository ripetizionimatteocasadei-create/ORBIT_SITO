"""Verifica con la logica di sympy le funzioni pure di assets/js/logica.js. Uso: python verifica_logica.py"""
import json, subprocess, sys, pathlib
from sympy.logic.boolalg import And, Or, Not, Implies, true, false

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "logica.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ lg: [], qn: [] }};
for (const p of [0, 1]) for (const q of [0, 1]) for (const m of ['e', 'o', 'non', 'allora']) o.lg.push(M.connettivo(p, q, m));
for (let a = 1; a <= 6; a++) for (let d = 1; d <= 4; d++) for (const m of ['ogni', 'esiste', 'nega']) {{ const r = M.quantificatore(a, d, m); o.qn.push([r, M.qnFigura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for c in o["lg"]:
    p, q = (true if c["p"] else false), (true if c["q"] else false)
    atteso = {"e": And(p, q), "o": Or(p, q), "non": Not(p), "allora": Implies(p, q)}[c["modo"]]
    err += c["r"] != bool(atteso)
for r, fig in o["qn"]:
    A = [r["a"] + i * r["d"] for i in range(5)]
    atteso = {"ogni": all(x % 2 == 0 for x in A), "esiste": any(x % 2 == 0 for x in A), "nega": not all(x % 2 == 0 for x in A)}[r["modo"]]
    err += not (r["A"] == A and r["r"] == atteso and f"frase {'vera' if atteso else 'falsa'}" in fig)
print({k: len(v) for k, v in o.items()}, "differenze =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

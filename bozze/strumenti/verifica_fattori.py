"""Verifica scomponi() di assets/js/fattori.js con sympy per tutti i numeri 2..20000. Uso: python verifica_fattori.py"""
import json, subprocess, sys, pathlib
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "fattori.js"
numeri = list(range(2, 20001)) + [99991, 100000, 524288, 999983]
js = f"""
const M = require({json.dumps(str(JS))}); const n = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(n.map(x => M.scomponi(x))));
"""
res = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(numeri), capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for n, r in zip(numeri, res):
    ok = [tuple(f) for f in r["fattori"]] == sorted(sp.factorint(n).items()) and r["primo"] == sp.isprime(n)
    m = n
    for a, p in r["passi"]:
        ok &= a == m and p == min(sp.factorint(m)); m //= p
    err += not (ok and m == 1)
print(f"{len(numeri)} numeri: differenze con sympy = {err}")
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

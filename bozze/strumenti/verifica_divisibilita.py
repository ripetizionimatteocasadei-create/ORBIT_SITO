"""Verifica controlla() di assets/js/divisibilita.js con sympy: tutti i numeri 0..20000 e alcuni grandi, tutti i divisori.
Uso: python verifica_divisibilita.py"""
import json, subprocess, sys, pathlib
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "divisibilita.js"
numeri = list(range(0, 20001)) + [99999, 100000, 123456, 918273, 1234321, 9999999]
js = f"""
const M = require({json.dumps(str(JS))});
const n = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify({{ d: M.DIVISORI, r: n.map(x => M.DIVISORI.map(d => {{ const r = M.controlla(x, d); return [r.divisibile, r.segni, M.letturaHtml(r)]; }})) }}));
"""
res = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(numeri), capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for n, riga in zip(numeri, res["r"]):
    for d, (ok, segni, lett) in zip(res["d"], riga):
        atteso = sp.Integer(n) % d == 0
        buono = ok == atteso and len(segni) == len(str(n)) and ((" non è divisibile per " in lett) == (not atteso))
        if d == 11:
            buono &= (sum(s * int(c) for s, c in zip(segni, str(n))) % 11 == 0) == atteso and segni[-1] == 1
        err += not buono
print(f"{len(numeri)} numeri x {len(res['d'])} divisori: differenze con sympy = {err}")
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

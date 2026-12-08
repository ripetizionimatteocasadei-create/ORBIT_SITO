"""Verifica con gli insiemi di Python le funzioni pure di assets/js/insiemi.js. Uso: python verifica_insiemi.py"""
import json, subprocess, sys, pathlib

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "insiemi.js"
js = f"""
const M = require({json.dumps(str(JS))}); const o = {{ is: [], ui: [] }};
for (let k = 2; k <= 6; k++) for (let n = 6; n <= 30; n++) o.is.push(M.multipli(k, n));
for (let a = 2; a <= 6; a++) for (let b = 2; b <= 6; b++) for (const m of ['unione', 'intersezione', 'differenza']) {{ const r = M.operazione(a, b, m); o.ui.push([r, M.uiLettura(r), M.uiFigura(r)]); }}
process.stdout.write(JSON.stringify(o));
"""
o = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for r in o["is"]:
    err += r["el"] != [x for x in range(1, r["n"] + 1) if x % r["k"] == 0]
for r, testo, fig in o["ui"]:
    A = {x for x in range(1, 13) if x % r["a"] == 0}
    B = {x for x in range(1, 13) if x % r["b"] == 0}
    R = sorted({"unione": A | B, "intersezione": A & B, "differenza": A - B}[r["modo"]])
    err += not (r["R"] == R and ("{" + ", ".join(map(str, R)) + "}" if R else "∅") in testo)
    err += sum(f">{x}</text>" in fig for x in range(1, 13)) != 12      # ogni numero di U compare nel diagramma
print({k: len(v) for k, v in o.items()}, "differenze =", err)
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

"""Verifica risolvi() di assets/js/espressioni.js con sympy: i tre esempi del widget e 3000 espressioni casuali.
Ogni passaggio mostrato deve avere lo stesso valore dell'espressione di partenza. Uso: python verifica_espressioni.py"""
import json, subprocess, sys, pathlib, random, re
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "espressioni.js"


def gen(prof):
    if prof == 0 or random.random() < .25:
        v = random.randint(-9, 9)
        return f"({v})" if v < 0 else str(v)
    op = random.choice(["+", "-", "*", "^", "()", "neg"])
    if op == "^":
        return f"({gen(prof - 1)})^{random.randint(2, 3)}"
    if op == "()":
        return f"[{gen(prof - 1)}]"
    if op == "neg":
        return f"-({gen(prof - 1)})"
    return f"{gen(prof - 1)}{op}{gen(prof - 1)}"


def val(s):
    e = s.replace("[", "(").replace("]", ")").replace("{", "(").replace("}", ")").replace("^", "**").replace(":", "/").replace("·", "*").replace("−", "-")
    return sp.sympify(e, rational=True)


random.seed(7)
casi = []
while len(casi) < 3000:
    s = gen(3)
    if abs(val(s)) < 10**9:
        casi.append(s)
casi += ["24:(-6)*2", "-2^4+(-2)^4", "100:5:2-3"]
js = f"""
const M = require({json.dumps(str(JS))}); const c = JSON.parse(require('fs').readFileSync(0, 'utf8')).concat(Object.values(M.ESEMPI));
process.stdout.write(JSON.stringify(c.map(s => {{ const r = M.risolvi(s); return [s, r.valore, r.passi.map(p => p.html)]; }})));
"""
res = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(casi), capture_output=True, text=True, check=True, encoding="utf-8").stdout)
err = 0
for s, v, passi in res:
    atteso = val(s)
    ok = atteso == v
    for h in passi:
        t = re.sub(r"<sup>(\d+)</sup>", r"^\1", h.replace("<mark>", "").replace("</mark>", ""))
        ok &= val(t) == atteso
    if not ok:
        err += 1
        if err < 5:
            print(s, v, atteso, passi)
print(f"{len(res)} espressioni: differenze con sympy = {err}")
print("ESITO:", "tutto corretto" if err == 0 else "ERRORI")
sys.exit(1 if err else 0)

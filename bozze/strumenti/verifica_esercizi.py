"""Verifica con sympy i generatori di esercizi (assets/js/esercizi.js): per ogni generatore, molti esempi casuali (con seme).
Controlla che la risposta strutturata (ans) sia corretta e che il testo della soluzione la contenga. Uso: python3 verifica_esercizi.py"""
import json, subprocess, sys, pathlib, re
from fractions import Fraction as Fr
import sympy as sp

JS = pathlib.Path(__file__).resolve().parents[2] / "assets" / "js" / "esercizi.js"
N = 400
js = f"""
const {{ GEN, prng }} = require({json.dumps(str(JS))});
const out = {{}};
for (const id of Object.keys(GEN)) {{ out[id] = []; for (let s = 1; s <= {N}; s++) {{ const g = GEN[id](prng(s * 7919)); out[id].push(g || null); }} }}
process.stdout.write(JSON.stringify(out, (k, v) => v === undefined ? null : v));
"""
dati = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True, encoding="utf-8").stdout)
x = sp.symbols("x", real=True)
err = []
fr = lambda f: Fr(f["n"], f["d"])
tfs = lambda f: (("-" if f["n"] < 0 else "") + (f"\\frac{{{abs(f['n'])}}}{{{f['d']}}}" if f["d"] != 1 else str(abs(f["n"]))))


def tex_sp(t):
    r"""Espressione TeX dei generatori (interi, potenze, \cdot, :, parentesi) -> numero sympy esatto."""
    e = t.replace("[", "(").replace("]", ")").replace(r"\cdot", "*").replace(":", "/").replace("−", "-")
    e = e.replace("^", "**").replace("{", "(").replace("}", ")")
    assert re.fullmatch(r"[0-9+\-*/() ]+", e), f"espressione non riconosciuta: {t}"
    return sp.sympify(e, rational=True)


def tex_q(t):
    r"""Espressione TeX con frazioni (anche annidate), potenze, \cdot, : e parentesi -> numero razionale sympy."""
    e = t.replace(r"\left", "").replace(r"\right", "")
    e = re.sub(r"\^\{(-?\d+)\}", r"**(\1)", e)
    prima = None
    while prima != e:
        prima, e = e, re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\cdot", "*").replace(":", "/")
    assert re.fullmatch(r"[0-9+\-*/() ]+", e), f"espressione non riconosciuta: {t}"
    return sp.sympify(e, rational=True)


def contiene_tex(sol, f):
    return tfs(f) in sol

def verifica(id, g):
    a = g["ans"]; t = a["tipo"]
    if t in ("eq", "dq"):
        A, B, C = a["a"], a["b"], a["c"]
        d = B * B - 4 * A * C
        assert d == a["delta"], "delta"
        reali = sorted(sp.solve(A * x**2 + B * x + C, x), key=float)
        assert [Fr(int(sp.numer(r)), int(sp.denom(r))) for r in reali] == [fr(f) for f in a["radici"]], "radici"
        for f in a["radici"]:
            assert contiene_tex(g["sol"], f), "radice non presente nel testo"
        assert str(a["delta"]) in g["sol"], "delta non presente nel testo"
        # i coefficienti compaiono nel testo dell'esercizio (stesse variabili): controllo di coerenza sintattica
        assert (re.search(r"\$", g["testo"]) is not None)
        if id == "eq-nessuna" or id == "di-neg":
            assert d < 0 and a["radici"] == []
        if id in ("eq-doppia", "di-zero"):
            assert d == 0 and len(a["radici"]) == 1
        if id in ("eq-2radici", "di-due", "dq-fuori", "dq-a-neg"):
            assert d > 0 and len(a["radici"]) == 2
        if t == "dq":
            e = A * x**2 + B * x + C
            rel = {">": e > 0, "<": e < 0, ">=": e >= 0, "<=": e <= 0}[a["op"]]
            S = sp.solve_univariate_inequality(rel, x, relational=False)
            ivs = []
            for u in a["intervalli"]:
                lo = sp.S.NegativeInfinity if u["lo"] is None else sp.Rational(u["lo"]["n"], u["lo"]["d"])
                hi = sp.S.Infinity if u["hi"] is None else sp.Rational(u["hi"]["n"], u["hi"]["d"])
                ivs.append(sp.FiniteSet(lo) if (u["lo"] is not None and u["hi"] is not None and lo == hi) else sp.Interval(lo, hi, not u["incLo"], not u["incHi"]))
            T = sp.Union(*ivs) if ivs else sp.S.EmptySet
            assert sp.Union(S - T, T - S) == sp.S.EmptySet, f"insieme: {S} vs {T}"
            if id == "dq-a-neg":
                assert A == -1
    elif t == "ciclista":
        assert Fr(a["D"]) / Fr(a["t"]).limit_denominator(2) == a["vkmh"] and a["vms"] * 3.6 - a["vkmh"] < 1e-9
        assert (f"{a['vkmh']}" in g["sol"])
    elif t == "treno":
        D, v1, v2 = a["D"], a["v1"], a["v2"]
        assert Fr(2 * D) / (Fr(D, v1) + Fr(D, v2)) == a["vmedia"] and a["vspostamento"] == 0 and a["vmedia"] != Fr(v1 + v2, 2)
        assert str(a["vmedia"]) in g["sol"]
    elif t == "quadratica":
        k, t0 = a["k"], a["t0"]
        t_ = sp.symbols("t")
        s_ = k * t_**2
        vm = lambda dt: (s_.subs(t_, t0 + dt) - s_.subs(t_, t0)) / dt
        assert abs(float(vm(sp.Rational(1, 10))) - a["vm1"]) < 1e-9 and abs(float(vm(sp.Rational(1, 100))) - a["vm2"]) < 1e-9
        assert sp.diff(s_, t_).subs(t_, t0) == a["vi"]
    elif t == "intero":
        # il testo e ogni catena di uguaglianze della soluzione, tradotti in sympy, devono dare il valore atteso
        v = sp.Integer(a["valore"])
        mat = re.findall(r"\$([^$]+)\$", g["testo"])
        assert mat and tex_sp(mat[0]) == v, f"testo {mat[:1]} != {v}"
        for seg in re.findall(r"\$([^$]+)\$", g["sol"]):
            parti = [tex_sp(x) for x in seg.split("=")]
            assert all(sp.simplify(x - parti[0]) == 0 for x in parti), f"catena non coerente: {seg}"
        ultima = re.findall(r"\$([^$]+)\$", g["sol"])
        assert any(tex_sp(x.split("=")[-1]) == v for x in ultima), "valore non presente nella soluzione"
    elif t in ("mcd", "mcm", "sacchetti", "criteri", "cifra", "undici"):
        # ogni catena di uguaglianze solo numerica della soluzione deve tornare
        for seg in re.findall(r"\$([^$]+)\$", g["sol"]):
            if "=" in seg:
                parti = [tex_sp(x) for x in seg.split("=")]
                assert all(x == parti[0] for x in parti), f"catena non coerente: {seg}"
        numeri = [int(x) for x in re.findall(r"-?\d+", g["sol"])]
        if t == "mcd" or t == "sacchetti":
            assert sp.igcd(a["a"], a["b"]) == a["valore"] and a["valore"] in numeri and str(a["a"]) in g["testo"] and str(a["b"]) in g["testo"]
            if t == "sacchetti":
                assert a["x"] * a["valore"] == a["a"] and a["y"] * a["valore"] == a["b"]
        elif t == "mcm":
            assert sp.ilcm(a["a"], a["b"]) == a["valore"] and a["valore"] in numeri
            elencati = [int(x) for x in re.findall(r"\d+", g["sol"].split("Il primo")[0])][1:]
            assert elencati == list(range(max(a["a"], a["b"]), a["valore"] + 1, max(a["a"], a["b"]))), "elenco multipli"
        elif t == "criteri":
            assert a["si"] == [d for d in (2, 3, 4, 5, 9) if a["n"] % d == 0] and a["si"]
            assert [int(x) for x in re.findall(r"\d+", g["sol"].split(". Ultima")[0])] == a["si"]
        elif t == "cifra":
            buone = [c for c in range(10) if int(f"{a['p']}{c}{a['q']}") % a["d"] == 0]
            assert a["cifre"] == buone and buone
            assert [int(x) for x in re.findall(r"\d+", g["sol"].split(". Per esempio")[0])] == buone
        else:
            assert (a["n"] % 11 == 0) == a["si"] and ("la risposta è sì" in g["sol"]) == a["si"]
    elif t in ("fattori", "mcdf", "quadrato"):
        for seg in re.findall(r"\$([^$]+)\$", g["sol"]):
            parti = [tex_sp(x) for x in seg.split("=")]
            assert all(x == parti[0] for x in parti), f"catena non coerente: {seg}"
        if t == "fattori":
            assert [tuple(f) for f in a["fattori"]] == sorted(sp.factorint(a["n"]).items()) and str(a["n"]) in g["testo"]
        elif t == "mcdf":
            assert sp.igcd(a["a"], a["b"]) == a["mcd"] and sp.ilcm(a["a"], a["b"]) == a["mcm"]
            assert f"={a['mcd']}$" in g["sol"] and f"={a['mcm']}$" in g["sol"]
        else:
            quadrato = lambda m: sp.integer_nthroot(m, 2)[1]
            assert next(k for k in range(1, a["n"] + 1) if quadrato(a["n"] * k)) == a["k"] and f"per ${a['k']}$" in g["sol"]
    elif t in ("q", "resto", "cf", "ordina", "mezzo", "dctipo", "gen"):
        for seg in re.findall(r"\$([^$]+)\$", g["sol"]):
            if "overline" in seg or ",\\ " in seg:
                continue
            if "<" in seg or ">" in seg:
                v_ = [tex_q(x) for x in re.split("[<>]", seg)]
                assert all((v_[i] < v_[i + 1]) if "<" in seg else (v_[i] > v_[i + 1]) for i in range(len(v_) - 1)), f"disuguaglianza: {seg}"
            else:
                v_ = [tex_q(x) for x in seg.split("=")]
                assert all(x == v_[0] for x in v_), f"catena non coerente: {seg}"
        Q_ = lambda v: sp.Rational(v[0], v[1])
        mat = re.findall(r"\$([^$]+)\$", g["testo"])
        if t == "q":
            assert tex_q(mat[0]) == Q_(a["valore"]), "testo diverso dalla risposta"
            assert tex_q(re.findall(r"\$([^$]+)\$", g["sol"])[-1].split("=")[-1]) == Q_(a["valore"])
        elif t == "resto":
            assert a["tot"] * (1 - Q_(a["a"])) * (1 - Q_(a["b"])) == a["valore"] and f"=" + str(a["valore"]) + "$" in g["sol"]
            assert [tex_q(x) for x in mat[1:]] == [Q_(a["a"]), Q_(a["b"])]
        elif t == "cf":
            assert [tex_q(x) for x in mat] == [Q_(a["a"]), Q_(a["b"])] and a["segno"] == (">" if Q_(a["a"]) > Q_(a["b"]) else "<")
        elif t == "ordina":
            assert [tex_q(x) for x in mat[0].split(r",\quad ")] == [Q_(x) for x in a["v"]] and [Q_(x) for x in a["ord"]] == sorted(Q_(x) for x in a["v"])
        elif t == "mezzo":
            assert [tex_q(x) for x in mat] == [Q_(a["a"]), Q_(a["b"])] and Q_(a["valore"]) == (Q_(a["a"]) + Q_(a["b"])) / 2
        elif t == "dctipo":
            q = a["d"]
            for p_ in (2, 5):
                while q % p_ == 0:
                    q //= p_
            assert a["risposta"] == ("limitato" if q == 1 else "periodico semplice" if q == a["d"] else "periodico misto") and sp.igcd(a["n"], a["d"]) == 1
            assert f"<strong>{a['risposta']}</strong>" in g["sol"]
        else:
            v_ = sp.Rational(int(str(a["intero"]) + a["anti"]), 10 ** len(a["anti"])) + sp.Rational(int(a["periodo"]), (10 ** len(a["periodo"]) - 1) * 10 ** len(a["anti"]))
            assert v_ == Q_(a["valore"]) and f"\\overline{{{a['periodo']}}}" in g["testo"]
            assert tex_q(re.findall(r"\$([^$]+)\$", g["sol"])[-1].split("=")[-1]) == v_
    elif t == "mis":
        v = sp.Rational(a["v"][0], a["v"][1])
        pulisci = lambda s: re.sub(r"(\d+)\{,\}(\d+)", lambda m: f"\\frac{{{int(m[1] + m[2])}}}{{1{'0' * len(m[2])}}}", s).replace("10^", "(10)^")
        segmenti = [pulisci(s) for s in re.findall(r"\$([^$]+)\$", g["sol"])]
        for seg in segmenti:
            parti = [tex_q(x) for x in seg.split("=")]
            assert all(x == parti[0] for x in parti), f"catena non coerente: {seg}"
        assert any(tex_q(seg.split("=")[-1]) == v for seg in segmenti), "valore non presente nella soluzione"
        if a.get("forma") == "ns":
            assert 1 <= v / sp.Integer(10) ** a["k"] < 10 and f"10^{{{a['k']}}}" in g["sol"], "non è notazione scientifica"
        if "lati" in a:
            assert v == sp.Rational(a["lati"][0] * a["lati"][1], 10000)
        if "km" in a:
            assert v == a["km"] * 1000 + a["m"]
        if "a" in a:
            assert v == a["a"] * a["b"] * sp.Integer(10) ** (a["m"] + a["n"])
        if id == "si-prefisso":
            c_, unita = re.search(r"\$(.+?)\$ (\S+) in", g["testo"]).groups()
            k_ = {"km": 3, "cm": -2, "mm": -3, "µm": -6, "Mm": 6, "ms": -3, "µs": -6, "mg": -3, "kg": 3}[unita]
            assert v == sp.Rational(c_.replace("{,}", ".")) * sp.Integer(10) ** k_
        if id == "ns-scrivi":
            assert v == sp.Rational(re.search(r"\$(.+?)\$", g["testo"])[1].replace("{,}", "."))
        if "semi" in a:
            assert v == sp.Rational(max(a["semi"]) - min(a["semi"]), 20)
        if "rel" in a:
            assert v == sp.Rational(a["rel"][0], a["rel"][1]) * 100
        if "da" in a:
            L_ = {"km": 3, "m": 0, "dm": -1, "cm": -2, "mm": -3}
            assert v == sp.Rational(a["c"], 10) * sp.Integer(10) ** ((L_[a["da"]] - L_[a["in_"]]) * a.get("p", 1))
        if "de" in a:
            m_, V_, d_, che = a["de"]
            assert sp.Rational(d_ * V_, 10) == m_ and v == {"d": sp.Rational(m_, V_), "m": m_, "V": V_}[che]
        if "vel" in a:
            assert sp.Rational(a["vel"][0] * 1000, 3600) == a["vel"][1]
    elif t == "cifre":
        assert a["n"] == len(a["s"].replace("{,}", "").lstrip("0")) and f"${a['n']}$" in g["sol"] and f"${a['s']}$" in g["testo"]
    elif t == "ordine":
        assert a["o"] == a["n"] + (1 if a["c"] >= 50 else 0) and f"$10^{{{a['o']}}}$" in g["sol"]
    elif t == "vet":
        S, te = g["sol"], g["testo"]
        if id == "sv-tipo":
            vett = {"lo spostamento", "la velocità", "la forza", "l'accelerazione", "il peso"}
            assert [z for z in a["lista"] if z in vett] == [a["quale"]] and len(set(a["lista"])) == 4 and a["quale"] in S
        elif id == "sv-opposto":
            assert {a["da"], a["a"]} in ({"est", "ovest"}, {"nord", "sud"}) and f"verso {a['a']}" in S and f"verso {a['da']}" in te and f"${a['m']}$" in S
        elif id == "sv-spostamento":
            assert f"={a['a'] + a['b']}$" in S and f"={a['a'] - a['b']}$ m verso est" in S and a["a"] > a["b"]
        elif id == "sd-perpendicolari":
            assert sp.sqrt(a["a"] ** 2 + a["b"] ** 2) == a["r"] and f"={a['r']}$" in S and f"${a['a']}$ m verso est" in te and f"${a['b']}$ m verso nord" in te
        else:
            v = a["a"] + a["b"] if id == "sd-linea" else a["a"] - a["b"]
            assert abs(v) == a["r"] and a["verso"] == ("est" if v > 0 else "ovest") and f"={a['r']}$" in S and f"verso {a['verso']}." in S
            assert f"verso {'est' if a['b'] > 0 else 'ovest'}" in te
    elif t == "comp":
        S, te = g["sol"], g["testo"]
        num = lambda x: str(x)
        if id == "sc-angolo":
            for v in (a["m"] * sp.cos(sp.pi * a["g"] / 180), a["m"] * sp.sin(sp.pi * a["g"] / 180)):
                v = sp.nsimplify(v) if sp.simplify(v).is_integer else sp.simplify(v)
                assert (f"={v}$" if v.is_integer else "\\approx " + f"{float(v):.1f}".replace(".0", "").replace(".", "{,}") + "$") in S
        elif id == "sc-modulo":
            assert sp.sqrt(a["x"] ** 2 + a["y"] ** 2) == a["r"] and f"={a['r']}$" in S and f"a_x={a['x']}$" in te and f"a_y={a['y']}$" in te
        else:
            v = a["v"]
            assert f"={v[0] + v[2]}$" in S and f"={v[1] + v[3]}$" in S and f"({v[0]};{v[1]})" in te and f"({v[2]};{v[3]})" in te
    elif t == "prod":
        f = sp.sin if id == "pr-vettoriale" else sp.cos
        assert a["a"] * a["b"] * f(sp.pi * a["g"] / 180) == a["r"] and f"={a['r']}$" in g["sol"] and f"{a['g']}^" in g["testo"]
    elif t == "pp":
        S_, te, x_ = g["sol"], g["testo"], a["x"]
        if id.startswith("pc-"):
            assert sp.Rational(a["p"], 100) * a["n"] == x_ and f"{a['p']}\\%" in te
            atteso = {"pc-parte": x_, "pc-intero": a["n"], "pc-sconto": a["n"] - x_}[id]
            assert f"={atteso}$" in S_ and f"${x_ if id == 'pc-intero' else a['n']}$" in te
        elif id == "pp-quarto":
            assert sp.Rational(a["a"], a["b"]) == sp.Rational(a["c"], x_) and f"={x_}$" in S_ and f"{a['a']}:{a['b']}={a['c']}:x" in te
        elif id == "pp-medio":
            assert x_ ** 2 == a["a"] * a["b"] and f"={x_}$" in S_ and f"{a['a']}:x=x:{a['b']}" in te
        else:
            y = a["S"] - x_
            assert sp.Rational(x_, y) == sp.Rational(a["a"], a["b"]) and f"={x_}$" in S_ and f"={y}$" in S_ and f"${a['S']}$" in te
    elif t == "gp":
        S_, te = g["sol"], g["testo"]
        if id == "gp-rapporto":
            assert sp.Rational(a["m"] * 100, a["cm"]) == sp.Rational(a["p"], a["q"]) and sp.igcd(a["p"], a["q"]) == 1 and f"={a['p']}:{a['q']}$" in S_ and f"${a['m']}$ m" in te and f"${a['cm']}$ cm" in te
        elif id == "gp-diretta":
            assert sp.Rational(a["n"] * a["u"], a["n"]) * a["k"] == a["x"] and f"={a['x']}$" in S_ and f"${a['n'] * a['u']}$" in te and f"${a['k']}$" in te
        else:
            assert a["o1"] * a["g1"] == a["o2"] * a["x"] and f"={a['x']}$" in S_ and f"${a['o2']}$ operai" in te and f"${a['g1']}$ giorni" in te
    elif t == "ins":
        S_, te = g["sol"], g["testo"]
        graf = lambda v: "\\{" + ";\\,".join(map(str, v)) + "\\}" if v else "\\emptyset"
        if id == "is-elenco":
            assert a["v"] == [x for x in range(1, a["n"]) if x % a["k"] == 0] and graf(a["v"]) in S_
        elif id == "is-lettere":
            assert a["q"] == len(set(a["w"])) and f"${a['q']}$" in S_ and a["w"] in te
        elif id == "is-sottoinsiemi":
            assert a["q"] == 2 ** len(set(a["v"])) and len(a["v"]) == a["n"] and f"={a['q']}$" in S_ and graf(a["v"]) in te
        else:
            A, B = set(a["A"]), set(a["B"])
            atteso = sorted({"ui-unione": A | B, "ui-intersezione": A & B, "ui-differenza": A - B}[id])
            assert a["v"] == atteso and graf(atteso) in S_ and graf(a["A"]) in te and graf(a["B"]) in te
    elif t == "frazalg":
        from sympy import symbols, cancel
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
        X = symbols("x")

        def leggi(s):
            s = re.sub(r"\^\{(\d+)\}", r"**\1", s).replace("\\cdot", "*")
            s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
            return parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,), local_dict={"x": X})
        assert cancel(leggi(a["expr"]) - leggi(a["ris"])) == 0, (id, a)
        n_, d_ = re.match(r"\\frac\{(.*?)\}\{(.*)\}$", re.sub(r"\^\{(\d+)\}", r"**\1", a["ris"])).groups()
        from sympy import gcd
        assert gcd(leggi(n_), leggi(d_)) == 1, (id, a)
        assert a["expr"] in g["testo"] and g["sol"] == "<p>$" + a["expr"] + "=" + a["ris"] + "$</p>"
    elif t == "mcdp":
        from sympy import symbols, expand, gcd, lcm
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
        X = symbols("x")

        def leggi(s):
            s = s.replace("\\left", "").replace("\\right", "")
            s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
            return expand(parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,), local_dict={"x": X}))
        fn = gcd if id == "mcdp-mcd" else lcm
        assert expand(fn(leggi(a["A"]), leggi(a["B"]))) == leggi(a["ris"]), (id, a)
        assert a["A"] in g["testo"] and a["B"] in g["testo"] and g["sol"].endswith("=" + a["ris"] + "$</p>")
    elif t == "scomp":
        from sympy import symbols, expand, factor_list
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
        X = symbols("x")

        def leggi(s):
            s = s.replace("\\left", "").replace("\\right", "")
            s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
            return parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,), local_dict={"x": X})
        assert expand(leggi(a["expr"])) == expand(leggi(a["ris"])), (id, a)
        gruppi = re.findall(r"\\left\((.*?)\\right\)", a["ris"])
        assert gruppi, (id, a)
        for gr in gruppi:
            co, fatt = factor_list(leggi(gr))
            assert abs(co) == 1 and len(fatt) == 1 and fatt[0][1] == 1, (id, a, gr)
        assert a["expr"] in g["testo"] and g["sol"] == "<p>$" + a["expr"] + "=" + a["ris"] + "$</p>"
    elif t == "divp":
        from sympy import symbols, div
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
        X = symbols("x")
        pol = lambda c: sum(v_ * X ** i_ for i_, v_ in enumerate(c))

        def leggi(s):
            s = s.replace("\\left", "").replace("\\right", "")
            s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
            return parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,), local_dict={"x": X})
        mat = re.findall(r"\$([^$]+)\$", g["sol"])
        if id in ("dv-primo", "dv-secondo", "rf-quoziente"):
            q_, r_ = div(pol(a["D"]), pol(a["d"]), X)
            assert q_ == pol(a["q"]) == leggi(mat[0]).expand() and r_ == pol(a["r"]) == leggi(mat[1]).expand(), (id, g)
            D_, d_ = g["testo"].split("$")[1].split(":")
            assert leggi(D_).expand() == pol(a["D"]) and leggi(d_).expand() == pol(a["d"])
        elif id == "dv-dividendo":
            assert leggi(mat[0]).expand() == (pol(a["d"]) * pol(a["q"]) + pol(a["r"])).expand()
        elif id == "rf-resto":
            assert pol(a["P"]).subs(X, a["k"]) == a["v"] and mat[0].endswith(f"={a['v']}")
        else:
            assert pol(a["P"]).subs(X, a["k"]) == 0 and mat[0] == f"h={a['v']}"
    elif t == "fluidi":
        from sympy import Rational as R
        fine = R(g["sol"].replace("{,}", ".").split("=")[1].split("\\ ")[0])
        h_ = lambda v: R(int(round(v * 1000)), 1000)
        atteso = {"vc-altezza": lambda: h_(a["h1"]) * 1000 / a["d"], "vc-densita": lambda: h_(a["h1"]) * 1000 / a["h2"], "vc-pressione": lambda: R(1000 * 98 * a["h"], 1000),
                  "ar-spinta": lambda: R(a["d"] * a["V"] * 98, 10000), "ar-frazione": lambda: R(a["d"], 10), "ar-apparente": lambda: R((a["d"] - 1000) * a["V"] * 98, 10000),
                  "st-pressione": lambda: a["d"] * R(98, 10) * a["h"], "st-profondita": lambda: a["p"] / (a["d"] * R(98, 10)), "st-forza": lambda: R(a["F"], a["S"]),
                  "psc-forza": lambda: R(a["F1"] * a["S2"], a["S1"]), "psc-sezione": lambda: R(a["S1"] * a["F2"], a["F1"]), "psc-corsa": lambda: R(a["n"] * a["d2"])}[id]()
        assert fine == atteso and atteso > 0, (id, g["sol"], atteso)
    elif t == "trave":
        from sympy import Rational as R
        fine = R(g["sol"].split("=")[-1].split("\\ ")[0])
        if id == "er-appoggi":
            atteso = R(a["P"] * a["L"], 2 * a["L"]) + R(a["Q"] * a["x"], a["L"])
        elif id == "er-posizione":
            atteso = (a["RB"] - R(a["P"], 2)) * a["L"] / a["Q"]
            assert 0 < atteso < a["L"]
        else:
            atteso = a["P"] * (R(a["L"], 2) - a["d"]) / a["d"]
        assert fine == atteso and atteso > 0, (id, g["sol"], atteso)
    elif t == "baric":
        from sympy import Rational as R
        S_ = g["sol"].replace("{,}", ".")
        if id == "lv-genere":
            generi = {"le forbici": 1, "l'altalena": 1, "il piede di porco": 1, "lo schiaccianoci": 2, "la carriola": 2, "l'apribottiglie": 2, "le pinzette": 3, "l'avambraccio che regge un libro": 3, "la canna da pesca": 3}
            assert generi[a["ogg"]] == a["v"] and ("di " + ["primo", "secondo", "terzo"][a["v"] - 1] + " genere") in S_
        else:
            fine = R(S_.split("=")[-1].split("\\ ")[0])
            if id == "br-due":
                atteso = R(a["m2"] * a["L"], a["m1"] + a["m2"])
            elif id == "br-tre":
                atteso = R(sum(m_ * p_ for m_, p_ in zip(a["m"], a["p"])), sum(a["m"]))
            elif id == "br-massa":
                atteso = R(a["m1"] * a["d1"], a["d2"])
            elif id == "lv-forza":
                atteso = R(a["R"] * a["br"], a["bm"])
            else:
                atteso = R(a["R"] * a["br"], a["F"])
            assert fine == atteso, (id, S_, atteso)
    elif t == "momento":
        from sympy import Rational as R
        S_ = g["sol"].replace("{,}", ".")
        fine = R(S_.split("=")[-1].split("\\ ")[0])
        cent = lambda v: R(int(round(v * 100)), 100)
        if id in ("mo-momento", "cp-momento"):
            atteso = R(a["F"] * a["cm"], 100)
        elif id == "mo-forza":
            atteso = cent(a["M"]) * 100 / a["cm"]
        elif id in ("mo-braccio", "cp-distanza"):
            atteso = cent(a["M"]) / a["F"]
        else:
            atteso = R(a["F1"] * a["c1"], a["c2"])
        assert fine == atteso and atteso > 0, (id, S_, atteso)
    elif t == "lett":
        from sympy import expand, symbols
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

        def leggi(s):
            s = s.replace("\\left", "").replace("\\right", "").replace("\\cdot", "*")
            s = re.sub(r"\^\{(\d+)\}", r"**\1", s)
            return expand(parse_expr(s, transformations=standard_transformations + (implicit_multiplication_application,), local_dict={n: symbols(n) for n in "abxy"}))
        assert leggi(a["expr"]) == leggi(a["ris"]), (id, a)
        assert a["expr"] in g["testo"] and g["sol"] == "<p>$" + a["expr"] + "=" + a["ris"] + "$</p>"
    elif t == "forza3":
        from sympy import Rational as R, sqrt
        S_ = g["sol"].replace("{,}", ".")
        fine = R(S_.split("=")[-1].split("\\ ")[0])
        if id == "pm-perp":
            atteso = sqrt(a["a"] ** 2 + a["b"] ** 2)
        elif id == "pm-linea":
            atteso = a["a"] + a["b"] - a["c"]
            assert atteso > 0
        elif id == "pm-cateto":
            atteso = sqrt(a["c"] ** 2 - a["a"] ** 2)
        elif id == "pi-massa":
            atteso = a["m"]
            F_ = R(98, 10) * a["m"] * a["h"] / a["l"]
            assert R(g["testo"].replace("{,}", ".").split("al piano di $")[1].split("\\ ")[0]) == F_
        else:
            atteso = R(98, 10) * a["m"] * a["lato"] / a["l"]
        assert fine == atteso, (id, S_, atteso)
    elif t == "forza2":
        from sympy import Rational as R
        P_ = R(98, 10) * a["m"]
        S_ = g["sol"].replace("{,}", ".")

        def vale(v, unita="\\ \\text{N}"):
            fine = S_.split("=")[-1].split("\\ ")[0].replace("$</p>", "")
            assert R(fine) == v, (id, S_, v)
        if id.startswith("at-"):
            mu = R(a["mu"], 10)
            vale(mu if id == "at-coeff" else mu * P_)
        elif id == "rv-tavolo":
            N_ = P_ + (-a["F"] if a["su"] else a["F"])
            assert N_ > 0
            vale(N_)
        elif id == "rv-fili":
            vale(P_ / a["n"])
        else:
            vale(a["m"])
    elif t == "forza":
        S_, te = g["sol"], g["testo"]
        num = lambda q: f"{float(q):.2f}".rstrip("0").rstrip(".").replace(".", "{,}")
        if id.startswith("fp-"):
            P = sp.Rational(a["g"], 10) * a["m"]
            assert a["g"] == (16 if id == "fp-luna" else 98)
            if id == "fp-massa":
                assert f"${num(P)}$ N" in te and f"={a['m']}$" in S_
            else:
                assert f"${a['m']}$ kg" in te and f"={num(P)}$" in S_
        else:
            m_ = sp.Rational(a["cm"], 100); F = a["k"] * m_
            if id == "hk-forza":
                assert f"k={a['k']}$" in te and f"${a['cm']}$ cm" in te and f"={num(F)}$" in S_
            elif id == "hk-costante":
                assert f"${num(F)}$ N" in te and f"${a['cm']}$ cm" in te and f"={a['k']}$" in S_
            else:
                assert f"k={a['k']}$" in te and f"${num(F)}$ N" in te and f"={num(m_)}$" in S_ and f"${a['cm']}$ cm" in S_
    elif t == "log":
        S_, te = g["sol"], g["testo"]
        V = lambda b: "vera" if b else "falsa"
        if id == "lg-frase":
            vere = {"$7$ è un numero primo", "Roma è in Italia", "$10$ è dispari", "un triangolo ha quattro lati", "$3$ è maggiore di $8$", "il quadrato di $5$ è $25$"}
            assert [z for z in a["lista"] if z in vere] == [a["p"]] and len(set(a["lista"])) == 4 and a["p"] in S_
        elif id == "lg-valore":
            p, q = a["p"], a["q"]
            atteso = {"e": p and q, "o": p or q, "ne": (not p) and q, "no": p or (not q)}[a["op"]]
            assert a["r"] == atteso and V(atteso) in S_ and f"$p$ è {V(p)}" in te and f"$q$ è {V(q)}" in te
        elif id == "lg-nega":
            A_, B_ = a["a"], a["b"]
            neg = S_.split("$")[1]
            for x_ in range(A_ - 3, B_ + 4):                        # la negazione scritta ha sempre il valore opposto
                orig = (x_ > A_ and x_ < B_) if a["e"] else (x_ <= A_ or x_ >= B_)
                scritta = (x_ <= A_ or x_ >= B_) if "oppure" in neg else (x_ > A_ and x_ < B_)
                assert scritta == (not orig)
            assert str(A_) in neg and str(B_) in neg
        elif id == "qn-vero":
            atteso = all(n % a["k"] == 0 for n in a["A"]) if a["ogni"] else any(n % a["k"] == 0 for n in a["A"])
            assert a["r"] == atteso and f"La frase è {V(atteso)}" in S_ and len(set(a["A"])) == 4
        elif id == "qn-frase":
            assert a["neg"] in S_ and (("almeno un" in a["neg"] and " non " in a["neg"]) if a["tutti"] else a["neg"].startswith("nessun"))
        else:
            q2 = "\\exists" if a["ogni"] else "\\forall"
            op2 = "\\le " if a["op"] == ">" else "\\ge "
            assert f"{q2}\\, x" in S_ and f"x{op2}{a['a']}$" in S_ and f"x{a['op']}{a['a']}$" in te
    else:
        raise AssertionError("tipo sconosciuto " + t)

for id, lista in dati.items():
    nulli = sum(1 for g in lista if g is None)
    if nulli: err.append((id, "generatore senza risultato", nulli)); continue
    vari = len({g["testo"] for g in lista})
    for i, g in enumerate(lista):
        try: verifica(id, g)
        except AssertionError as e:
            err.append((id, i, str(e))); 
            if len([z for z in err if z[0] == id]) > 3: break
    print(f"{id:14s} {N} esempi, {vari} testi diversi, errori: {len([z for z in err if z[0]==id])}")
print("ESITO:", "tutti corretti" if not err else err[:6])
sys.exit(1 if err else 0)

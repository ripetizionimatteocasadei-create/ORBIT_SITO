from comuni import *
from sympy import symbols, expand, factor

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, y, a, b = symbols("x y a b")


def uguali(*coppie):
    for p, q in coppie:
        assert expand(p - q) == 0, (p, q)


assert 7 * 13 + 7 * 87 == 7 * (13 + 87) == 700
uguali((6 * x ** 3 + 9 * x ** 2, 3 * x ** 2 * (2 * x + 3)),
       (12 * a ** 3 * b ** 2 - 18 * a ** 2 * b ** 3 + 6 * a ** 2 * b ** 2, 6 * a ** 2 * b ** 2 * (2 * a - 3 * b + 1)),
       (-4 * x ** 2 + 8 * x, -4 * x * (x - 2)),
       (x * (a + 2) + 5 * (a + 2), (a + 2) * (x + 5)),
       (x * (y - 3) - 2 * (3 - y), (y - 3) * (x + 2)),
       (a * x + a * y + b * x + b * y, (a + b) * (x + y)),
       (x ** 3 + 2 * x ** 2 + 3 * x + 6, (x + 2) * (x ** 2 + 3)),
       (2 * a * x - 6 * a - b * x + 3 * b, (x - 3) * (2 * a - b)),
       (x * y + 3 * x + 2 * y + 6, (x + 2) * (y + 3)),
       (3 * x ** 3 - 6 * x ** 2 + 3 * x - 6, 3 * (x - 2) * (x ** 2 + 1)),
       (a ** 2 + a * b + a + b, (a + b) * (a + 1)),
       (6 * x ** 2 + 10 * x, 2 * x * (3 * x + 5)),
       (x ** 3 - 4 * x ** 2 + 5 * x - 20, (x - 4) * (x ** 2 + 5)),
       (2 * x ** 3 + 6 * x ** 2 + 4 * x + 12, 2 * (x + 3) * (x ** 2 + 2)))
assert 19 * 23 + 19 * 77 == 1900

st = node_js("letterale.js", "{f: M.rcFigura(M.raccogli(2,3,'parziale')), l: M.rcLettura(M.raccogli(2,3,'parziale')), r: M.raccogli(2,3,'parziale')}")
assert st["r"]["F"] == "(x + 2)(x² + 3)"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cosa significa scomporre un polinomio?", "Scriverlo come prodotto di polinomi di grado più basso o di un monomio per un polinomio."),
    f("Quando si usa il raccoglimento totale?", "Quando tutti i termini hanno un fattore in comune, numerico o letterale."),
    f("Quando si usa il raccoglimento parziale?", "Quando non c'è un fattore comune a tutti, ma raggruppando i termini compare la stessa parentesi in ogni gruppo."),
    f("Come si controlla il risultato?", "Si moltiplicano i fattori: si deve ritrovare il polinomio di partenza."),
]

z = symbols("z")
assert 24 == 2 ** 3 * 3 and 36 == 2 ** 2 * 3 ** 2
uguali((24 * x ** 4 * y - 36 * x ** 3 * y ** 2, 12 * x ** 3 * y * (2 * x - 3 * y)), (x ** 2 + 3 * x, x * (x + 3)), (x ** 2 - 5 * x, x * (x - 5)),
       (a * x + a * y + a * z + 2 * x + 2 * y + 2 * z, (a + 2) * (x + y + z)))

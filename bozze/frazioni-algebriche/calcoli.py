from comuni import *
from sympy import symbols, cancel, expand

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, a, b = symbols("x a b")


def uguali(*coppie):
    for p, q in coppie:
        assert cancel(p - q) == 0, (p, q)


assert R(1, 2) + R(1, 3) == R(5, 6) and R(6, 8) == R(3, 4) and R(2, 3) / R(4, 5) == R(5, 6)
uguali(((x ** 2 - 9) / (x ** 2 + 3 * x), (x - 3) / x),
       ((x ** 2 - 4 * x + 4) / (x ** 2 - 4), (x - 2) / (x + 2)),
       ((2 * x - 6) / (3 - x), -2),
       (1 / (x - 1) + 1 / (x + 1), 2 * x / (x ** 2 - 1)),
       (3 / x - 2 / (x + 1), (x + 3) / (x * (x + 1))),
       (x / (x - 2) + 4 / (2 - x), (x - 4) / (x - 2)),
       (1 / (x + 1) + 1 / (x + 2), (2 * x + 3) / ((x + 1) * (x + 2))),
       (2 / (x - 3) - 12 / (x ** 2 - 9), 2 / (x + 3)),
       ((x ** 2 - 1) / (2 * x) * (4 * x ** 2) / (x + 1), 2 * x * (x - 1)),
       ((x + 3) / (x - 5) / ((x ** 2 - 9) / (x - 5)), 1 / (x - 3)),
       (((x - 2) / x) ** 2, (x ** 2 - 4 * x + 4) / x ** 2),
       (1 + 1 / x, (x + 1) / x),
       ((x ** 2 - 4) / (x ** 2 + 5 * x + 6), (x - 2) / (x + 3)),
       (2 / (x - 1) + 3 / (x + 1), (5 * x - 1) / (x ** 2 - 1)),
       ((x ** 2 - 16) / (x + 2) / (x - 4), (x + 4) / (x + 2)))
# controllo con x = 2
assert R(1, 1) + R(1, 3) == R(4, 3) == R(4, 3)

st = node_js("letterale.js", "{f: M.faFigura(M.frazalg(1,2,'somma')), l: M.faLettura(M.frazalg(1,2,'somma')), r: M.frazalg(1,2,'somma')}")
assert st["r"]["R"] == "(2x + 3) / ((x + 1)(x + 2))"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è una frazione algebrica?", "Un quoziente tra due polinomi in cui il denominatore non è il polinomio nullo e contiene la lettera."),
    f("Che cosa sono le condizioni di esistenza?", "I valori della lettera da escludere perché annullano un denominatore."),
    f("Si possono cancellare termini uguali sopra e sotto?", "No. Si semplificano solo i fattori, cioè ciò che moltiplica tutto il numeratore e tutto il denominatore."),
    f("Serve il denominatore comune anche per il prodotto?", "No. Per il prodotto si moltiplicano numeratori e denominatori; il denominatore comune serve per somme e differenze."),
]

d, v = symbols("d v")
uguali((d / v + d / (2 * v), 3 * d / (2 * v)), (2 * d / (3 * d / (2 * v)), 4 * v / 3))

uguali((1 / (x ** 2 - x) + 1 / (x ** 2 - 1), (2 * x + 1) / (x * (x - 1) * (x + 1))), (1 / (1 - x), -1 / (x - 1)), ((x - 5) / (5 - x), -1), ((1 + 1 / x) / (1 - 1 / x), (x + 1) / (x - 1)))
assert R(3, 2) / R(1, 2) == 3

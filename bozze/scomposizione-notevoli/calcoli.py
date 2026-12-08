from comuni import *
from sympy import symbols, expand, factor

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, y, a, b = symbols("x y a b")


def uguali(*coppie):
    for p, q in coppie:
        assert expand(p - q) == 0, (p, q)


assert 51 ** 2 - 49 ** 2 == 100 * 2 == 200
uguali((a ** 2 - b ** 2, (a - b) * (a + b)),
       (25 * x ** 2 - 16 * y ** 2, (5 * x - 4 * y) * (5 * x + 4 * y)),
       (x ** 4 - 81, (x - 3) * (x + 3) * (x ** 2 + 9)),
       ((x + 1) ** 2 - 4, (x - 1) * (x + 3)),
       (4 * x ** 2 + 12 * x + 9, (2 * x + 3) ** 2),
       (x ** 2 - 10 * x + 25, (x - 5) ** 2),
       (a ** 2 + b ** 2 + 1 + 2 * a * b + 2 * a + 2 * b, (a + b + 1) ** 2),
       (x ** 3 + 6 * x ** 2 + 12 * x + 8, (x + 2) ** 3),
       (x ** 3 - 3 * x ** 2 + 3 * x - 1, (x - 1) ** 3),
       (a ** 3 - b ** 3, (a - b) * (a ** 2 + a * b + b ** 2)),
       (a ** 3 + b ** 3, (a + b) * (a ** 2 - a * b + b ** 2)),
       (8 * x ** 3 + 27, (2 * x + 3) * (4 * x ** 2 - 6 * x + 9)),
       (18 * x ** 2 - 8, 2 * (3 * x - 2) * (3 * x + 2)),
       (3 * x ** 3 - 18 * x ** 2 + 27 * x, 3 * x * (x - 3) ** 2),
       (x ** 2 + 6 * x + 9 - y ** 2, (x + 3 - y) * (x + 3 + y)),
       (9 * x ** 2 - 25, (3 * x - 5) * (3 * x + 5)),
       (4 * x ** 2 - 20 * x + 25, (2 * x - 5) ** 2),
       (x ** 3 - 8, (x - 2) * (x ** 2 + 2 * x + 4)))
assert expand((x + 3) ** 2) != x ** 2 + 9

st = node_js("letterale.js", "{f: M.snFigura(M.scompone(3,2,'differenza')), l: M.snLettura(M.scompone(3,2,'differenza')), r: M.scompone(3,2,'differenza')}")
assert st["r"]["F"] == "(3x − 2)(3x + 2)"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Come si riconosce quale prodotto notevole usare?", "Contando i termini: due fanno pensare a quadrati o cubi sommati o sottratti, tre al quadrato di binomio, quattro al cubo di binomio."),
    f("La somma di due quadrati si scompone?", "Con i numeri che si studiano a scuola in prima superiore, no: la somma di due quadrati non si scrive come prodotto di binomi."),
    f("Che cos'è il falso quadrato?", "Il trinomio che compare nella scomposizione dei cubi: ha il prodotto delle basi preso una volta sola, non il doppio."),
    f("Che cosa si fa prima di cercare un prodotto notevole?", "Si raccoglie il fattore comune a tutti i termini, se c'è."),
]

assert [n * n for n in range(1, 13)] == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144] and [n ** 3 for n in range(1, 7)] == [1, 8, 27, 64, 125, 216]
uguali((49 * a ** 4 * b ** 2, (7 * a ** 2 * b) ** 2), (27 * x ** 6, (3 * x ** 2) ** 3), (x ** 6 - 64, (x ** 3 - 8) * (x ** 3 + 8)),
       (x ** 2 / 4 - R(1, 9), (x / 2 - R(1, 3)) * (x / 2 + R(1, 3))), (x ** 2 + x + R(1, 4), (x + R(1, 2)) ** 2), (x ** 2 - 9, (x - 3) * (x + 3)), (x ** 2 - 4, (x - 2) * (x + 2)))
assert 51 ** 2 - 49 ** 2 == (51 - 49) * (51 + 49) and 4 + 12 + 9 == 25
uguali((-x ** 2 + 16, (4 - x) * (4 + x)), (-x ** 2 + 2 * x - 1, -(x - 1) ** 2), ((x - 1) ** 2, (1 - x) ** 2))

from comuni import *
from sympy import symbols, expand, div, factor, factorint

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x = symbols("x")

A = 2 * x ** 3 - 3 * x ** 2 - 5 * x + 6
assert div(A, x - 2, x) == (2 * x ** 2 + x - 3, 0) and (2 * 2, -3 + 4, 2 * 1, -5 + 2, 2 * -3, 6 - 6) == (4, 1, 2, -3, -6, 0)
# termini mancanti e divisore x + 3
assert div(x ** 3 - 7 * x + 1, x + 3, x) == (x ** 2 - 3 * x + 2, -5) and (x ** 3 - 7 * x + 1).subs(x, -3) == -5
assert A.subs(x, 2) == 0 and A.subs(x, 1) == 0 and A.subs(x, -1) == 6 and A.subs(x, 3) == 18
assert factor(A) == (x - 2) * (x - 1) * (2 * x + 3)
# divisore 2x - 4
assert div(A, 2 * x - 4, x) == (x ** 2 + x / 2 - R(3, 2), 0)
# esempio svolto
B = x ** 3 - 6 * x ** 2 + 11 * x - 6
assert B.subs(x, 1) == 0 and div(B, x - 1, x) == (x ** 2 - 5 * x + 6, 0) and div(x ** 2 - 5 * x + 6, x - 2, x) == (x - 3, 0) and expand((x - 1) * (x - 2) * (x - 3)) == B
# prova tu e problema
assert div(x ** 3 + x ** 2 - 7 * x + 7, x - 2, x) == (x ** 2 + 3 * x - 1, 5)
assert (x ** 3 - 2 * x ** 2 + 3 * x - 5).subs(x, 2) == 1 and (x ** 3 + 2 * x ** 2 - 5 * x).subs(x, 1) == -2
assert (x ** 5 - 1).subs(x, 1) == 0 and div(x ** 5 - 1, x - 1, x) == (x ** 4 + x ** 3 + x ** 2 + x + 1, 0)

st = node_js("letterale.js", "{f: M.rfFigura(M.ruffini(-4,1,6,2)), l: M.rfLettura(M.ruffini(-4,1,6,2)), r: M.ruffini(-4,1,6,2)}")
assert st["r"]["sotto"] == [1, -2, -3, 0]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quando si può usare la regola di Ruffini?", "Quando il divisore è un binomio di primo grado con coefficiente uno davanti alla lettera, del tipo x meno k."),
    f("Che numero si mette nello schema se il divisore è x più 3?", "Si mette meno tre: il numero è quello che annulla il divisore."),
    f("Che cosa dice il teorema del resto?", "Il resto della divisione di un polinomio per x meno k è il valore del polinomio calcolato in k."),
    f("Che cosa dice il teorema di Ruffini?", "Un polinomio è divisibile per x meno k se e solo se il suo valore in k è zero."),
]

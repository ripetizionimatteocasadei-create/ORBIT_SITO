from comuni import *
from sympy import symbols, expand, simplify, Poly

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, a, b = symbols("x a b")

A, B = 3 * x ** 2 - 2 * x + 5, x ** 2 + 4 * x - 1
assert A + B == 4 * x ** 2 + 2 * x + 4 and A - B == 2 * x ** 2 - 6 * x + 6
assert expand(2 * x * (3 * x ** 2 - 5 * x + 1)) == 6 * x ** 3 - 10 * x ** 2 + 2 * x
assert expand((x + 3) * (2 * x - 5)) == 2 * x ** 2 + x - 15
assert simplify((6 * x ** 3 - 9 * x ** 2 + 3 * x) / (3 * x) - (2 * x ** 2 - 3 * x + 1)) == 0
assert Poly(4 * a ** 2 * b - 3 * a + 7, a, b).total_degree() == 3
assert expand((x + 2) ** 2) == x ** 2 + 4 * x + 4 and expand((x - 2) * (x + 2)) == x ** 2 - 4
assert expand((x - 1) * (x ** 2 + x + 1)) == x ** 3 - 1
# valore numerico
assert A.subs(x, 2) == 13 and B.subs(x, 2) == 11 and (A + B).subs(x, 2) == 24 and expand((x + 3) * (2 * x - 5)).subs(x, 2) == -5 == (2 + 3) * (4 - 5)
# esempio svolto
E = (2 * x - 1) * (x + 4) - x * (2 * x - 3) - (5 * x - 6)
assert expand((2 * x - 1) * (x + 4)) == 2 * x ** 2 + 7 * x - 4 and expand(E) == 5 * x + 2
# cornice
assert expand((x + 2) * (x + 2) - x * x) == 4 * x + 4

st = node_js("letterale.js", "{f: M.plFigura(M.polinomi(1,3,2,-5,'prodotto')), l: M.plLettura(M.polinomi(1,3,2,-5,'prodotto')), r: M.polinomi(1,3,2,-5,'prodotto')}")
assert st["r"]["coeff"] == [-15, 1, 2]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è un polinomio?", "È la somma algebrica di monomi. Con due termini si chiama binomio, con tre trinomio."),
    f("Qual è il grado di un polinomio?", "È il grado più alto tra quelli dei suoi monomi, dopo aver ridotto i termini simili."),
    f("Come si moltiplicano due polinomi?", "Si moltiplica ogni termine del primo per ogni termine del secondo, poi si riducono i monomi simili."),
    f("Il quadrato di una somma è la somma dei quadrati?", "No. Il quadrato di un binomio è il prodotto del binomio per sé stesso e contiene anche il doppio prodotto dei due termini."),
]

# tabella dei prodotti e proprietà
assert expand((x ** 2 - 2 * x + 3) * (x + 4)) == x ** 3 + 2 * x ** 2 - 5 * x + 12
assert B - A == -2 * x ** 2 + 6 * x - 6 and expand(x * (x + 1) * (x - 1)) == x ** 3 - x

assert 5 - 3 * x + x ** 2 == x ** 2 - 3 * x + 5

from comuni import *
from sympy import symbols, expand

DATI = Dati()
P, RAW = DATI.put, DATI.raw
a, b, c, x, y = symbols("a b c x y")

assert expand((a + b) ** 3) == a ** 3 + 3 * a ** 2 * b + 3 * a * b ** 2 + b ** 3
assert expand((a - b) ** 3) == a ** 3 - 3 * a ** 2 * b + 3 * a * b ** 2 - b ** 3
assert expand((x + 2) ** 3) == x ** 3 + 6 * x ** 2 + 12 * x + 8 and expand((2 * x - y) ** 3) == 8 * x ** 3 - 12 * x ** 2 * y + 6 * x * y ** 2 - y ** 3
assert expand((a + b + c) ** 2) == a ** 2 + b ** 2 + c ** 2 + 2 * a * b + 2 * a * c + 2 * b * c
assert expand((x + 2 * y - 3) ** 2) == x ** 2 + 4 * y ** 2 + 9 + 4 * x * y - 6 * x - 12 * y
assert expand((a + b) * (a ** 2 - a * b + b ** 2)) == a ** 3 + b ** 3 and expand((a - b) * (a ** 2 + a * b + b ** 2)) == a ** 3 - b ** 3
assert expand((x + 3) * (x ** 2 - 3 * x + 9)) == x ** 3 + 27 and expand((2 * x - 1) * (4 * x ** 2 + 2 * x + 1)) == 8 * x ** 3 - 1
# Tartaglia
assert expand((a + b) ** 4) == a ** 4 + 4 * a ** 3 * b + 6 * a ** 2 * b ** 2 + 4 * a * b ** 3 + b ** 4
assert expand((x + 1) ** 4) == x ** 4 + 4 * x ** 3 + 6 * x ** 2 + 4 * x + 1 and expand((x + 1) ** 5) == x ** 5 + 5 * x ** 4 + 10 * x ** 3 + 10 * x ** 2 + 5 * x + 1
# numeri
assert 11 ** 3 == 1331 == 1000 + 300 + 30 + 1 and 9 ** 3 == 729 == 1000 - 300 + 30 - 1 and 11 ** 4 == 14641 and (2 + 3) ** 3 == 125 and 2 ** 3 + 3 ** 3 == 35 and 3 * 4 * 3 + 3 * 2 * 9 == 90
# esempio svolto
E = (x + 1) ** 3 - (x - 1) * (x ** 2 + x + 1) - 3 * x * (x + 1)
assert expand(E) == 2
n = symbols("n")
assert expand((n + 1) ** 3 - n ** 3) == 3 * n ** 2 + 3 * n + 1

st = node_js("letterale.js", "{f: M.cbFigura(M.cubo(1,2,'cubo')), l: M.cbLettura(M.cubo(1,2,'cubo')), r: M.cubo(1,2,'cubo')}")
assert st["r"]["coeff"] == [8, 12, 6, 1]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Qual è la formula del cubo di binomio?", "Cubo del primo, triplo prodotto del quadrato del primo per il secondo, triplo prodotto del primo per il quadrato del secondo, cubo del secondo."),
    f("Che cos'è un falso quadrato?", "È un trinomio che somiglia a un quadrato di binomio ma ha al centro il prodotto semplice invece del doppio prodotto. Compare nella somma e nella differenza di cubi."),
    f("Quanti termini ha il quadrato di un trinomio?", "Sei: i tre quadrati e i tre doppi prodotti, prima di eventuali riduzioni."),
    f("A che cosa serve il triangolo di Tartaglia?", "Fornisce i coefficienti dello sviluppo delle potenze di un binomio: ogni numero è la somma dei due che gli stanno sopra."),
]

assert expand((x + 2) * (x ** 2 + 2 * x + 4)) == x ** 3 + 4 * x ** 2 + 8 * x + 8

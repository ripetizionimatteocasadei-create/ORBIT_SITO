from comuni import *
from sympy import symbols, expand, div

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x = symbols("x")

assert divmod(47, 5) == (9, 2)
assert div(x ** 2 + 5 * x + 7, x + 2, x) == (x + 3, 1) and expand(x * (x + 2)) == x ** 2 + 2 * x and expand((x ** 2 + 5 * x + 7) - (x ** 2 + 2 * x)) == 3 * x + 7 and expand(3 * (x + 2)) == 3 * x + 6
A, B = 2 * x ** 3 + x ** 2 - 3 * x + 4, x ** 2 - x + 1
assert div(A, B, x) == (2 * x + 3, 1 - 2 * x)
assert expand(2 * x * B) == 2 * x ** 3 - 2 * x ** 2 + 2 * x and expand(A - 2 * x * B) == 3 * x ** 2 - 5 * x + 4 and expand(3 * B) == 3 * x ** 2 - 3 * x + 3
assert expand(B * (2 * x + 3) + 1 - 2 * x) == A
assert A.subs(x, 2) == 18 and B.subs(x, 2) == 3 and 3 * 7 - 3 == 18
# termini mancanti
assert div(x ** 3 - 8, x - 2, x) == (x ** 2 + 2 * x + 4, 0) and div(x ** 4 + 1, x ** 2 + 1, x) == (x ** 2 - 1, 2)
# divisore non monico
assert div(6 * x ** 2 + x - 5, 2 * x + 1, x) == (3 * x - 1, -4)
# prova tu
assert div(2 * x ** 2 - x - 1, x - 2, x) == (2 * x + 3, 5) and div(x ** 3 + 3 * x ** 2 + 4 * x - 1, x ** 2 + x - 1, x) == (x + 2, 3 * x + 1) and expand((x + 3) * (2 * x - 1) + 4) == 2 * x ** 2 + 5 * x + 1
# problema
h = symbols("h")
assert div(x ** 2 + 5 * x + h, x + 2, x)[1] == h - 6

st = node_js("letterale.js", "{f: M.dvFigura(M.divisione(-2,5,'meno1')), l: M.dvLettura(M.divisione(-2,5,'meno1')), r: M.divisione(-2,5,'meno1')}")
assert st["r"]["q"] == [-1, 1, 1] and st["r"]["r"] == [4]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quando si può fare la divisione tra due polinomi?", "Quando il divisore non è il polinomio nullo. Se il suo grado supera quello del dividendo, il quoziente è zero e il resto è il dividendo."),
    f("Quando ci si ferma?", "Quando il polinomio che resta ha grado minore di quello del divisore, oppure è zero."),
    f("Che cosa significa che un polinomio è divisibile per un altro?", "Che la divisione ha resto zero: il dividendo è il prodotto del divisore per il quoziente."),
    f("Come si controlla una divisione?", "Moltiplicando divisore e quoziente e aggiungendo il resto: si deve ottenere il dividendo."),
]

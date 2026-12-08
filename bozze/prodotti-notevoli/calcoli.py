from comuni import *
from sympy import symbols, expand

DATI = Dati()
P, RAW = DATI.put, DATI.raw
a, b, x, y = symbols("a b x y")

assert expand((a + b) ** 2) == a ** 2 + 2 * a * b + b ** 2 and expand((a - b) ** 2) == a ** 2 - 2 * a * b + b ** 2
assert expand((a + b) * (a - b)) == a ** 2 - b ** 2
assert expand((x + 5) ** 2) == x ** 2 + 10 * x + 25 and expand((2 * x - 3 * y) ** 2) == 4 * x ** 2 - 12 * x * y + 9 * y ** 2
assert expand((-x - 4) ** 2) == x ** 2 + 8 * x + 16 == expand((x + 4) ** 2)
assert expand((3 * x + 7) * (3 * x - 7)) == 9 * x ** 2 - 49 and expand((x ** 2 + 2) * (x ** 2 - 2)) == x ** 4 - 4
assert expand((-2 * x + 5) * (2 * x + 5)) == 25 - 4 * x ** 2
# a mente
assert 21 ** 2 == 441 == 400 + 40 + 1 and 39 ** 2 == 1521 == 1600 - 80 + 1 and 47 * 53 == 2491 == 2500 - 9 and 102 ** 2 == 10404 and 98 * 102 == 9996 and 105 ** 2 == 11025 and 19 * 21 == 399
# numeri
assert (3 + 4) ** 2 == 49 and 3 ** 2 + 4 ** 2 == 25 and 2 * 3 * 4 == 24
# esempio svolto
E = (2 * x + 1) ** 2 - (x - 3) * (x + 3) - 3 * x * (x + 2)
assert expand(E) == -2 * x + 10
# prodotto di tre fattori e problema
assert expand((x - 1) * (x + 1) * (x ** 2 + 1)) == x ** 4 - 1
n = symbols("n")
assert expand((n + 1) ** 2 - n ** 2) == 2 * n + 1 and expand((n - 1) * (n + 1)) == n ** 2 - 1

st = node_js("letterale.js", "{f: M.pnFigura(M.notevole(1,5,'quadrato')), l: M.pnLettura(M.notevole(1,5,'quadrato')), r: M.notevole(1,5,'quadrato')}")
assert st["r"]["coeff"] == [25, 10, 1]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cosa sono i prodotti notevoli?", "Sono prodotti tra polinomi che ricorrono spesso e il cui risultato si può scrivere direttamente, senza fare tutti i passaggi."),
    f("Qual è la regola del quadrato di binomio?", "Quadrato del primo termine, più il doppio prodotto del primo per il secondo, più il quadrato del secondo, tenendo conto dei segni."),
    f("Quanto fa la somma di due termini per la loro differenza?", "Fa il quadrato del termine che mantiene il segno meno il quadrato del termine che lo cambia."),
    f("La somma di due quadrati si scompone allo stesso modo?", "No. La formula riguarda la differenza di due quadrati; la somma di quadrati, con i numeri reali, in generale non si scompone così."),
]

# travestimenti
assert expand((5 + x) * (x + 5) - (x + 5) ** 2) == 0 and expand((x - 4) * (4 - x) + (x - 4) ** 2) == 0
assert expand((x + R(1, 2)) ** 2) == x ** 2 + x + R(1, 4) and expand((x + y + 3) * (x + y - 3)) == x ** 2 + 2 * x * y + y ** 2 - 9

assert (2 - 1) ** 2 == 1

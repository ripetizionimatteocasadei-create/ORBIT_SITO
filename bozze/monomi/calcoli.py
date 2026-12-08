from comuni import *
from sympy import symbols, simplify, gcd, lcm, degree, Poly

DATI = Dati()
P, RAW = DATI.put, DATI.raw
a, b, x, y = symbols("a b x y")

assert 5 * x ** 2 * y - 8 * x ** 2 * y + x ** 2 * y == -2 * x ** 2 * y
assert (-3 * a ** 2 * b) * (4 * a * b ** 3) == -12 * a ** 3 * b ** 4
assert (-2 * x ** 3 * y) ** 3 == -8 * x ** 9 * y ** 3 and (-2 * x ** 3 * y) ** 2 == 4 * x ** 6 * y ** 2
assert simplify(12 * x ** 5 * y ** 3 / (-4 * x ** 2 * y)) == -3 * x ** 3 * y ** 2
assert simplify(6 * x ** 2 / (9 * x ** 2)) == R(2, 3)
assert Poly(-7 * a ** 3 * b ** 2, a, b).total_degree() == 5
assert gcd(12 * a ** 3 * b ** 2, 18 * a ** 2 * b ** 4) == 6 * a ** 2 * b ** 2 and lcm(12 * a ** 3 * b ** 2, 18 * a ** 2 * b ** 4) == 36 * a ** 3 * b ** 4
# esempio svolto
e = (2 * x * y ** 2) ** 3 / (4 * x * y ** 4) - 5 * x * y * (-x * y / 5) * 1 - 4 * x ** 2 * y ** 2
assert simplify(e - (2 * x ** 2 * y ** 2 + x ** 2 * y ** 2 - 4 * x ** 2 * y ** 2)) == 0 and simplify(e + x ** 2 * y ** 2) == 0
# problema e prova a numeri
assert (2 * a) * (3 * a) == 6 * a ** 2 and (6 * a) * (9 * a) == 54 * a ** 2 and 54 / 6 == 9
assert (3 * 2) ** 2 == 36 and 3 * 2 ** 2 == 12

st = node_js("letterale.js", "{f: M.mnFigura(M.monomi(-3,2,4,1,'prodotto')), l: M.mnLettura(M.monomi(-3,2,4,1,'prodotto')), r: M.monomi(-3,2,4,1,'prodotto')}")
assert st["r"]["ris"] == "−12x³"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è un monomio?", "È un'espressione in cui numeri e lettere sono legati soltanto da moltiplicazioni, con le lettere elevate a esponenti naturali."),
    f("Quando due monomi sono simili?", "Quando hanno la stessa parte letterale, cioè le stesse lettere con gli stessi esponenti. Il coefficiente può essere diverso."),
    f("Si possono sommare monomi non simili?", "La somma si scrive ma non si riduce a un solo monomio: il risultato è un polinomio."),
    f("Il quoziente di due monomi è sempre un monomio?", "No. Lo è quando ogni lettera del divisore compare nel dividendo con esponente maggiore o uguale."),
]

# problemi con aree e volumi
l, s = symbols("l s")
assert (2 * l) ** 2 == 4 * l ** 2 and (3 * s) ** 3 == 27 * s ** 3 and R(1, 2) * 4 * a * 5 * a == 10 * a ** 2

from comuni import *
from sympy import symbols, expand, gcd, lcm

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, a, b, y = symbols("x a b y")


def controlla(A, B, d, m):
    assert expand(gcd(A, B) - d) == 0, (A, B, gcd(A, B), d)
    assert expand(lcm(A, B) - m) == 0, (A, B, lcm(A, B), m)


assert gcd(12, 18) == 6 and lcm(12, 18) == 36 and 6 * 36 == 12 * 18 == 216
assert 12 == 2 ** 2 * 3 and 18 == 2 * 3 ** 2
controlla(12 * a ** 3 * b, 18 * a ** 2 * b ** 4, 6 * a ** 2 * b, 36 * a ** 3 * b ** 4)
controlla(x ** 2 - 9, x ** 2 + 6 * x + 9, x + 3, (x - 3) * (x + 3) ** 2)
controlla(2 * x ** 2 - 2, 4 * x ** 2 + 8 * x + 4, 2 * (x + 1), 4 * (x - 1) * (x + 1) ** 2)
controlla(x ** 2 + 5 * x + 6, x ** 2 - 4, x + 2, (x + 2) * (x + 3) * (x - 2))
controlla(x - 1, x + 1, 1, x ** 2 - 1)
controlla(x ** 2 - 1, x - 1, x - 1, x ** 2 - 1)
assert expand(1 - x + (x - 1)) == 0
assert expand(gcd(gcd(x ** 2 - x, x ** 2 - 1), x ** 2 - 2 * x + 1) - (x - 1)) == 0
assert expand(lcm(lcm(x ** 2 - x, x ** 2 - 1), x ** 2 - 2 * x + 1) - x * (x - 1) ** 2 * (x + 1)) == 0
controlla(x ** 2 - 16, x ** 2 + 7 * x + 12, x + 4, (x - 4) * (x + 4) * (x + 3))
controlla(x ** 2 - 4, x ** 2 + 5 * x + 6, x + 2, (x - 2) * (x + 2) * (x + 3))
controlla(x ** 2 - 25, x ** 2 + 6 * x + 5, x + 5, (x - 5) * (x + 5) * (x + 1))
controlla(x ** 2 - 6 * x + 9, x ** 2 - x - 6, x - 3, (x - 3) ** 2 * (x + 2))
assert expand((x + 3) * (x - 3) * (x + 3) ** 2 - (x ** 2 - 9) * (x ** 2 + 6 * x + 9)) == 0

st = node_js("letterale.js", "{f: M.mmFigura(M.comuni(3,3,'quadrati')), l: M.mmLettura(M.comuni(3,3,'quadrati')), r: M.comuni(3,3,'quadrati')}")
assert st["r"]["D"] == "(x + 3)" and st["r"]["M"] == "(x − 3)(x + 3)²"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Come si calcola il MCD tra polinomi?", "Si scompongono i polinomi e si moltiplicano i soli fattori comuni a tutti, ciascuno con l'esponente più piccolo."),
    f("Come si calcola il mcm tra polinomi?", "Si moltiplicano tutti i fattori, comuni e non comuni, ciascuno una volta sola con l'esponente più grande."),
    f("Che cosa vuol dire che due polinomi sono primi tra loro?", "Che non hanno fattori comuni diversi da un numero: il loro MCD è uno."),
    f("A che serve il mcm tra polinomi?", "A trovare il denominatore comune quando si sommano frazioni algebriche."),
]

assert expand(x ** 2 - x - 2 - (x - 2) * (x + 1)) == 0 and expand(x ** 2 + 3 * x - 10 - (x - 2) * (x + 5)) == 0

controlla(x ** 3 - x, x ** 3 - 2 * x ** 2 + x, x * (x - 1), x * (x - 1) ** 2 * (x + 1))

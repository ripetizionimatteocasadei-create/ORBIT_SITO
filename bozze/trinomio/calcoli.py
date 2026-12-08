from comuni import *
from sympy import symbols, expand, factor_list

DATI = Dati()
P, RAW = DATI.put, DATI.raw
x, a, b, y = symbols("x a b y")


def uguali(*coppie):
    for p, q in coppie:
        assert expand(p - q) == 0, (p, q)


uguali(((x + a) * (x + b), x ** 2 + (a + b) * x + a * b),
       ((x + 2) * (x + 3), x ** 2 + 5 * x + 6),
       (x ** 2 + 7 * x + 12, (x + 3) * (x + 4)),
       (x ** 2 - 8 * x + 15, (x - 3) * (x - 5)),
       (x ** 2 + 2 * x - 15, (x + 5) * (x - 3)),
       (x ** 2 - x - 12, (x - 4) * (x + 3)),
       (2 * x ** 2 + 7 * x + 3, (2 * x + 1) * (x + 3)),
       (2 * x ** 2 + x + 6 * x + 3, x * (2 * x + 1) + 3 * (2 * x + 1)),
       (3 * x ** 2 - 10 * x - 8, (3 * x + 2) * (x - 4)),
       (x ** 4 - 5 * x ** 2 + 4, (x - 1) * (x + 1) * (x - 2) * (x + 2)),
       (x ** 2 + 5 * x * y + 6 * y ** 2, (x + 2 * y) * (x + 3 * y)),
       (3 * x ** 2 - 3 * x - 18, 3 * (x - 3) * (x + 2)),
       (-x ** 2 + 4 * x + 5, -(x - 5) * (x + 1)),
       (x ** 2 + 6 * x + 9, (x + 3) ** 2),
       (x ** 2 - 9 * x + 20, (x - 4) * (x - 5)),
       (x ** 2 + 3 * x - 10, (x + 5) * (x - 2)),
       (2 * x ** 2 + 5 * x - 3, (2 * x - 1) * (x + 3)))
assert factor_list(x ** 2 + x + 1)[1] == [(x ** 2 + x + 1, 1)]
assert [(p, 12 // p, p + 12 // p) for p in (1, 2, 3)] == [(1, 12, 13), (2, 6, 8), (3, 4, 7)]

st = node_js("letterale.js", "{f: M.trFigura(M.trinomio(2,3,'1')), l: M.trLettura(M.trinomio(2,3,'1')), r: M.trinomio(2,3,'1')}")
assert st["r"]["F"] == "(x + 2)(x + 3)" and st["r"]["P"] == "x² + 5x + 6"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è il trinomio speciale?", "Un trinomio di secondo grado con primo coefficiente uno: si scompone cercando due numeri di cui si conoscono somma e prodotto."),
    f("Che cosa si fa se il primo coefficiente non è 1?", "Si cercano due numeri con somma uguale al coefficiente di mezzo e prodotto uguale al prodotto dei due coefficienti estremi, poi si raccoglie a coppie."),
    f("Tutti i trinomi si scompongono?", "No. Alcuni non hanno nessuna coppia di numeri adatta, per esempio x al quadrato più x più uno."),
    f("Come si controlla il risultato?", "Si moltiplicano i due binomi e si confronta con il trinomio di partenza."),
]

m_, n_, p_, q_ = symbols("m n p q")
uguali(((m_ * x + n_) * (p_ * x + q_), m_ * p_ * x ** 2 + (m_ * q_ + n_ * p_) * x + n_ * q_), (2 * x ** 2 + 6 * x + x + 3, (2 * x + 1) * (x + 3)), (x ** 2 + 14 * x - 72, (x + 18) * (x - 4)))
assert [72 // d - d for d in (1, 2, 3, 4)] == [71, 34, 21, 14]

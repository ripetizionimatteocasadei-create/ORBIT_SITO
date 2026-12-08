from comuni import *
from sympy import symbols, solve

DATI = Dati()
P, RAW = DATI.put, DATI.raw
a, b = symbols("a b")

# trave 4 m, 200 N, carico 400 N a 1 m
assert solve([a + b - 600, 4 * b - 200 * 2 - 400 * 1], [a, b]) == {a: 400, b: 200}
# polo in B e nel centro
assert 400 * 4 == 200 * 2 + 400 * 3 == 1600 and 400 * 2 == 400 * 1 + 200 * 2 == 800
# esempio svolto: trave 5 m, 300 N, carico 500 N a 2 m
assert solve([a + b - 800, 5 * b - 300 * R(5, 2) - 500 * 2], [a, b]) == {a: 450, b: 350} and 300 * R(5, 2) == 750 and 500 * 2 == 1000
# mensola con cavo verticale: asta 2 m, 100 N, insegna 80 N in fondo, cavo a 1.6 m
assert 100 * 1 + 80 * 2 == 260 and R(260) / R(16, 10) == R(325, 2) and 180 - R(325, 2) == R(35, 2)
# prova tu e problema: trave 4 m, 100 N, carico 200 N a 1 m
assert R(100, 2) + R(200 * 1, 4) == 100
assert (R(130) - 50) * 4 / 160 == 2
assert R(120 * (3 - 2), 2) == 60
assert R(600 * R(1, 1), 1) == 600 and 200 * 1 == 200 and R(200 * 1, 1) == 200

st = node_js("forze.js", "{f: M.erFigura(M.trave(400,100,200)), l: M.erLettura(M.trave(400,100,200)), r: M.trave(400,100,200)}")
assert st["r"]["RA"] == 400 and st["r"]["RB"] == 200
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quali sono le condizioni di equilibrio di un corpo rigido?", "Due insieme: la somma vettoriale delle forze è nulla e la somma dei momenti rispetto a un punto è nulla."),
    f("Rispetto a quale punto si calcolano i momenti?", "A qualsiasi punto, se la risultante delle forze è nulla. Conviene quello per cui passa una forza sconosciuta."),
    f("Perché non basta che la somma delle forze sia zero?", "Perché due forze opposte su rette diverse hanno risultante nulla ma fanno ruotare il corpo."),
    f("Dove si applica il peso del corpo?", "Nel baricentro, che per una trave uniforme è il punto di mezzo."),
]

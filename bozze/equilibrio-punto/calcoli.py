from comuni import *
from sympy import sqrt

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

assert sqrt(36 + 64) == 10 and 8 + 6 == 14 and 8 - 6 == 2
# componenti: tre forze e la quarta
assert 30 - 10 == 20 and 25 - 10 == 15 and sqrt(20 ** 2 + 15 ** 2) == 25
# lampada con due fili: salgono di 3 ogni 4 orizzontali
assert 3 * g == R(294, 10) and R(294, 10) / (2 * R(3, 5)) == R(245, 10) and R(245, 10) * R(4, 5) == R(196, 10) and R(245, 10) * R(3, 5) == R(147, 10)
# esempio svolto: 6 kg
assert 6 * g == R(588, 10) and R(588, 10) / R(6, 5) == 49 and 49 * R(3, 5) == R(294, 10) and 49 * R(4, 5) == R(392, 10)
# fili più piatti: 7 ogni 24
assert R(294, 10) / (2 * R(7, 25)) == R(525, 10)
# prova tu e problema
assert sqrt(9 ** 2 + 12 ** 2) == 15 and 40 + 20 - 15 == 45 and sqrt(13 ** 2 - 5 ** 2) == 12
assert 5 * g == 49 and R(147, 1) / 4 == R(3675, 100) and 49 * R(3, 4) == R(3675, 100) and 49 * R(5, 4) == R(6125, 100)

st = node_js("forze.js", "{f: M.pmFigura(M.punto(8,6,'perp')), l: M.pmLettura(M.punto(8,6,'perp')), r: M.punto(8,6,'perp')}")
assert st["r"]["R"] == 10
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quando un punto materiale è in equilibrio?", "Quando la somma vettoriale di tutte le forze che agiscono su di esso è nulla. Se era fermo, rimane fermo."),
    f("Che cos'è la forza equilibrante?", "È la forza che, aggiunta alle altre, rende nulla la somma. Ha la stessa intensità e direzione della risultante e verso opposto."),
    f("Che cos'è un punto materiale?", "È un modello: il corpo viene ridotto a un punto con la sua massa, trascurando forma e rotazioni."),
    f("Un corpo in equilibrio può muoversi?", "Sì: con somma delle forze nulla un corpo può anche procedere in linea retta a velocità costante. A scuola, nella statica, si studia il caso in cui è fermo."),
]

# disuguaglianza triangolare e tre forze a 120 gradi
from sympy import cos, sin, pi, simplify
assert 8 - 6 == 2 and 8 + 6 == 14
assert simplify(sum(10 * cos(2 * pi * k / 3) for k in range(3))) == 0 and simplify(sum(10 * sin(2 * pi * k / 3) for k in range(3))) == 0

from comuni import *
from sympy import sqrt, sin, cos, pi

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

assert 3 ** 2 + 4 ** 2 == 5 ** 2
# cassa di 10 kg su rampa 3-4-5
assert 10 * g == 98 and 98 * R(3, 5) == R(588, 10) and 98 * R(4, 5) == R(784, 10)
assert sqrt(R(588, 10) ** 2 + R(784, 10) ** 2) == 98 and R(3, 4) == R(75, 100)
# altezze diverse, rampa di 5 m
assert [98 * R(h, 5) for h in (0, 1, 2, 3, 4, 5)] == [0, R(196, 10), R(392, 10), R(588, 10), R(784, 10), 98]
# angoli
assert sin(pi / 6) == R(1, 2) and cos(pi / 6) == sqrt(3) / 2 and round(float(98 * cos(pi / 6)), 1) == 84.9 and round(float(98 * cos(pi / 4)), 1) == 69.3
# esempio svolto: carrello di 25 kg, rampa lunga 2,5 m alta 0,7 m
assert R(25, 10) ** 2 - R(7, 10) ** 2 == R(24, 10) ** 2 and 25 * g == 245 and 245 * R(7, 25) == R(686, 10) and 245 * R(24, 25) == R(2352, 10)
# con attrito
assert R(588, 10) - R(1, 2) * R(784, 10) == R(196, 10) and R(588, 10) + R(392, 10) == 98
# prova tu e problema
assert 20 * g * R(3, 5) == R(1176, 10) and 20 * g * R(4, 5) == R(1568, 10) and R(147, 1) * 5 / (3 * g) == 25
assert 400 * R(3, 5) == 240 and 400 * R(1, 8) == 50

st = node_js("forze.js", "{f: M.piFigura(M.piano(10,60,'liscio')), l: M.piLettura(M.piano(10,60,'liscio')), r: M.piano(10,60,'liscio')}")
assert abs(st["r"]["par"] - 58.8) < 1e-9 and abs(st["r"]["perp"] - 78.4) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quale forza serve per tenere fermo un corpo su un piano inclinato liscio?", "Una forza rivolta verso monte, parallela al piano, pari al peso moltiplicato per il rapporto tra altezza e lunghezza del piano."),
    f("La reazione del piano inclinato è uguale al peso?", "No. È uguale alla componente perpendicolare del peso, che vale il peso per il rapporto tra base e lunghezza, quindi è minore del peso."),
    f("La massa decide se un corpo scivola?", "Con il solo attrito no: conta il rapporto tra altezza e base confrontato con il coefficiente di attrito statico."),
    f("Perché una rampa lunga fa faticare di meno?", "A parità di altezza, allungando la rampa diminuisce il rapporto tra altezza e lunghezza, e con esso la forza necessaria. In cambio si percorre più strada."),
]

# lavoro e pendenza
assert 98 * 3 == 294 and R(588, 10) * 5 == 294 and R(3, 4) == R(75, 100) and R(3, 5) == R(6, 10)

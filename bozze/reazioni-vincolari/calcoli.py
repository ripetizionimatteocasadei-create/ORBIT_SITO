from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# il libro da 2 kg
assert 2 * g == R(196, 10) and R(196, 10) + 10 == R(296, 10) and R(196, 10) - 5 == R(146, 10) and 25 > R(196, 10)
# lampadario
assert 3 * g == R(294, 10) and R(294, 10) / 2 == R(147, 10)
# esempio svolto: valigia di 12 kg
assert 12 * g == R(1176, 10) and R(1176, 10) - 40 == R(776, 10) and R(1176, 10) + 30 == R(1476, 10)
# prova tu e due scatole impilate
assert 5 * g == 49 and 49 - 12 == 37 and 8 * g == R(784, 10) and R(784, 10) / 2 == R(392, 10) and R(196, 1) / g == 20
assert 4 * g == R(392, 10) and 6 * g == R(588, 10) and R(392, 10) + R(588, 10) == 98
# ascensore in equilibrio / bilancia: persona di 60 kg che si appoggia a un mobile con 50 N
assert 60 * g == 588 and 588 - 50 == 538 and round(float(R(538, 1) / g), 1) == 54.9

st = node_js("forze.js", "{f: M.rvFigura(M.vincolo(2,0,'appoggio')), l: M.rvLettura(M.vincolo(2,0,'appoggio')), r: M.vincolo(2,0,'appoggio')}")
assert abs(st["r"]["N"] - 19.6) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è un vincolo?", "È tutto ciò che limita i movimenti di un corpo: un pavimento, una parete, un filo, un chiodo, una rotaia."),
    f("La reazione del piano è sempre uguale al peso?", "No. Lo è su un piano orizzontale quando le uniche forze verticali sono peso e reazione. Con altre forze, o su un piano inclinato, il valore è diverso."),
    f("Perché la reazione si chiama anche forza normale?", "In geometria normale significa perpendicolare: senza attrito, la forza di un piano è perpendicolare alla sua superficie."),
    f("Peso e reazione del piano sono azione e reazione del terzo principio?", "No. Agiscono tutte e due sullo stesso corpo. La coppia della reazione del piano è la forza con cui il corpo preme sul piano."),
]

# tabella tiro/pressione sul libro
assert [R(196, 10) - F for F in (0, 4, R(96, 10), R(196, 10))] == [R(196, 10), R(156, 10), 10, 0]
assert [R(196, 10) + F for F in (4, 20, 50)] == [R(236, 10), R(396, 10), R(696, 10)]

# corpi appesi in fila
assert 3 * g == R(294, 10) and 1 * g == R(98, 10) and R(98, 10) + R(294, 10) == R(392, 10) == 4 * g
assert [2 * g, 5 * g, 6 * g] == [R(196, 10), 49, R(588, 10)]

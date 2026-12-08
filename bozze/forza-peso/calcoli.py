from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g_T, g_L, g_M, g_G = R(98, 10), R(16, 10), R(37, 10), R(248, 10)

assert 60 * g_T == 588 and 60 * g_L == 96 and 60 * g_M == 222 and 60 * g_G == 1488
assert 1 * g_T == R(98, 10) and R(100, 1000) * g_T == R(98, 100) and 5 * g_T == 49 and 10 * g_T == 98
assert R(49, 1) / g_T == 5 and R(588, 1) / g_T == 60 and round(float(g_T / g_L), 1) == 6.1
assert 2 * g_T == R(196, 10) and 250 * R(1, 1000) == R(1, 4) and R(1, 4) * g_T == R(245, 100)
# zaino e astronauta
assert 8 * g_T == R(784, 10) and 80 + 40 == 120 and 120 * g_T == 1176 and 120 * g_L == 192
# prova tu, errori, problema
assert 12 * g_T == R(1176, 10) and R(196, 1) / g_T == 20 and 30 * g_L == 48 and R(588, 1) / g_L == R(3675, 10)

st = node_js("forze.js", "{f: M.fpFigura(M.peso(60,98)), l: M.fpLettura(M.peso(60,98)), r: M.peso(60,98)}")
assert st["r"]["P"] == 588
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quando dico che peso sessanta chili sbaglio?", "Nel linguaggio di tutti i giorni è accettato, ma in fisica i chilogrammi misurano la massa. Il peso è una forza e si esprime in newton."),
    f("La bilancia di casa misura il peso o la massa?", "Misura la forza con cui premi sul piatto, ed è tarata per mostrare la massa corrispondente sulla Terra. Altrove la sua indicazione sarebbe sbagliata."),
    f("Il valore di g è uguale in tutta la Terra?", "No, cambia di poco con la latitudine e con l'altitudine. Negli esercizi si usa il valore medio."),
    f("In orbita gli astronauti non hanno peso?", "La gravità c'è ancora ed è solo un po' più debole. Sembrano senza peso perché loro e la navicella cadono insieme attorno alla Terra."),
]
assert [x * g_T for x in (R(2, 10), 1, 8, 15, 1000)] == [R(196, 100), R(98, 10), R(784, 10), 147, 9800] and 200 * g_T == 1960

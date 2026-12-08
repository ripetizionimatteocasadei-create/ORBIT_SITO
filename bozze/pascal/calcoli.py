from comuni import *
import math

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# torchio base: S1 = 10 cm2, S2 = 200 cm2, F1 = 50 N
assert R(50, 10) == 5 and 5 * 200 == 1000 and R(200, 10) == 20 and 50 * 20 == 1000
assert R(5) / R(1, 10000) == 50000
# corsa e lavoro
assert 10 * 20 == 200 * 1 == 200 and 50 * R(20, 100) == 1000 * R(1, 100) == 10
# sollevatore: auto da 1200 kg
assert 1200 * g == 11760 and R(11760, 40) == 294
# diametri
assert (R(10, 2) ** 2) == 25 and R(20, 2) ** 2 == 100 and R(100, 25) == 4 and 5 ** 2 == 25
# freni
assert R(100, 2) == 50 and 50 * 8 == 400
# prova tu e problema
assert R(40 * 100, 5) == 800 and R(4 * 900, 60) == 60 and 10 * 3 == 30
assert R(600, 30) == 20 and 1000 * g * 1 == 9800 and 9800 * R(2, 100) == 196

st = node_js("forze.js", "{f: M.psFigura(M.pascal(50,20,20)), l: M.psLettura(M.pascal(50,20,20)), r: M.pascal(50,20,20)}")
assert st["r"]["F2"] == 1000 and st["r"]["d2"] == 1
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cosa dice il principio di Pascal?", "Una variazione di pressione applicata a un fluido chiuso si trasmette invariata a tutti i suoi punti e alle pareti."),
    f("Il torchio idraulico crea energia?", "No. Moltiplica la forza ma divide lo spostamento nella stessa proporzione, quindi il lavoro resta uguale, se si trascurano gli attriti."),
    f("Si trasmette la forza o la pressione?", "La pressione. La forza su un pistone dipende dalla sua area."),
    f("Il principio vale anche per i gas?", "Sì, ma un gas si comprime molto: per trasmettere subito una spinta si usano i liquidi."),
]

assert R(600, 30) == 20 and 3 * 20 == 60 and 20 * 10 == 200 and R(200, 4) == 50

assert R(30, 2) == 15 and 15 * 10 == 150 and 15 * 50 == 750 and R(150, 10) == R(750, 50) == 15

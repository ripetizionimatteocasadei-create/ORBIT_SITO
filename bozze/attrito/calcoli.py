from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)
mus, mud = R(1, 2), R(3, 10)

# la cassa da 20 kg
assert 20 * g == 196 and mus * 196 == 98 and mud * 196 == R(588, 10)
assert 60 < 98 and 120 > 98 and 120 - R(588, 10) == R(612, 10)
# esempio svolto: libreria da 50 kg, coefficienti 0,4 e 0,25
assert 50 * g == 490 and R(4, 10) * 490 == 196 and R(1, 4) * 490 == R(1225, 10) and 150 < 196 < 220
assert 220 - R(1225, 10) == R(975, 10)
# libri sopra la cassa, prova tu, problema
assert 30 * g == 294 and mus * 294 == 147
assert 10 * g == 98 and R(6, 10) * 98 == R(588, 10) and R(4, 10) * 98 == R(392, 10) and R(49, 1) / 98 == R(1, 2)
assert R(735, 10) / (15 * g) == R(1, 2)
assert 2 * g == R(196, 10) and R(196, 10) / R(1, 2) == R(392, 10)     # libro premuto contro il muro

st = node_js("forze.js", "{f: M.atFigura(M.attrito(20,60,'legno')), l: M.atLettura(M.attrito(20,60,'legno')), r: M.attrito(20,60,'legno')}")
assert st["r"]["max"] == 98 and st["r"]["fermo"] and st["r"]["A"] == 60
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che differenza c'è tra attrito statico e dinamico?", "Lo statico agisce tra superfici che non scivolano l'una sull'altra e si adatta alla spinta fino a un massimo. Il dinamico agisce mentre scivolano e ha un valore praticamente costante."),
    f("L'attrito dipende dall'area di contatto?", "Nel modello usato a scuola no: dipende dal tipo di superfici e da quanto sono premute l'una contro l'altra."),
    f("Il coefficiente di attrito può essere maggiore di uno?", "Sì, per alcune coppie di materiali molto aderenti, come certe gomme. Non è un numero obbligato a stare tra zero e uno."),
    f("L'attrito si oppone sempre al movimento?", "Si oppone allo scivolamento tra le due superfici. Quando cammini, per esempio, l'attrito sotto la scarpa è rivolto in avanti e ti permette di avanzare."),
]

# tabella delle spinte
assert [F if F <= 98 else R(588, 10) for F in (0, 30, 90, 98, 100, 200)] == [0, 30, 90, 98, R(588, 10), R(588, 10)]

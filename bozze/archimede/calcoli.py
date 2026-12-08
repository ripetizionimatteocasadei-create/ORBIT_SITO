from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# cubo di lato 10 cm a 20 cm di profondità
assert 1000 * g * R(2, 10) == 1960 and 1000 * g * R(3, 10) == 2940 and R(1, 100) * 1960 == R(196, 10) and R(1, 100) * 2940 == R(294, 10)
assert R(294, 10) - R(196, 10) == R(98, 10) == 1000 * g * R(1, 1000)
# alluminio 2700, 2 dm3
assert 2700 * R(2, 1000) == R(54, 10) and R(54, 10) * g == R(5292, 100) and 1000 * R(2, 1000) * g == R(196, 10) and R(5292, 100) - R(196, 10) == R(3332, 100)
# ghiaccio
assert R(917, 1000) == R(917, 1000) and R(917, 1030) * 100 > 89 and R(917, 1030) * 100 < 90
# zattera
assert 600 * R(1, 2) == 300 and 1000 * R(1, 2) == 500 and 500 - 300 == 200
# esempio svolto: 600, 10 L
assert 600 * g * R(10, 1000) == R(588, 10) and 1000 * g * R(10, 1000) == 98 and R(600, 1000) * 10 == 6
# nave: 5000 t
assert R(5000000, 1030) > 4854 and R(5000000, 1030) < 4855
# prova tu e problema
assert 1000 * g * R(3, 1000) == R(294, 10) and R(750, 10) == 75 and (2700 - 1000) * g * R(2, 1000) == R(3332, 100)

st = node_js("forze.js", "{f: M.arFigura(M.archimede(600,10,1000)), l: M.arLettura(M.archimede(600,10,1000)), r: M.archimede(600,10,1000)}")
assert st["r"]["esito"] == "galleggia" and st["r"]["imm"] == 60
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cosa dice il principio di Archimede?", "Un corpo immerso in un fluido riceve una spinta verso l'alto pari al peso del fluido spostato."),
    f("La spinta dipende dal peso del corpo?", "No. Dipende dalla densità del fluido, da g e dal volume immerso."),
    f("Quando un corpo galleggia?", "Quando la sua densità media è minore di quella del fluido."),
    f("Perché una nave d'acciaio galleggia?", "Perché è cava: la densità media dello scafo con l'aria dentro è minore di quella dell'acqua."),
]

assert 800 * g * R(5, 1000) == R(392, 10) and R(5 * 800, 1000) == 4 and R(5 * 800, 1250) == R(32, 10) and R(5 * 800, 1600) == R(25, 10)
assert R(800, 1000) * 100 == 80 and R(800, 1250) * 100 == 64 and R(800, 1600) * 100 == 50

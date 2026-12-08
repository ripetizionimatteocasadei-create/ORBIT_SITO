from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# libro sul tavolo / scarpe e sci
assert R(600) / R(4, 100) == 15000 and R(600) / R(3, 10) == 2000
assert R(10) / R(1, 10000) == 100000
# puntina
assert R(20) / R(1, 10000) == 200000 and R(20) / R(1, 10000000) == 200000000
# Stevin: acqua 10 m
assert 1000 * g * 10 == 98000 and 98000 + 101300 == 199300 and 1000 * g * 1 == 9800 and 1000 * g * 2 == 19600
assert 1030 * g * 10 == 100940 and 920 * g * 10 == 90160 and 13600 * g * R(76, 100) == R(5064640, 50)
assert 13600 * g * R(76, 100) == R(1012928, 10)
# finestrella di un acquario: 3 m, 0.2 m^2
assert 1000 * g * 3 == 29400 and 29400 * R(2, 10) == 5880
# esempio svolto: sommozzatore 15 m in mare
assert 1030 * g * 15 == 151410 and 151410 + 101300 == 252710
# prova tu e problema
assert 1000 * g * 5 == 49000 and 920 * g * 4 == 36064 and R(12000, 4) == 3000
assert R(101300) / (1000 * g) == R(101300, 9800) and abs(float(R(101300, 9800)) - 10.34) < 0.01

st = node_js("forze.js", "{f: M.stFigura(M.stevin(10,1000)), l: M.stLettura(M.stevin(10,1000)), r: M.stevin(10,1000)}")
assert st["r"]["pl"] == 98000 and st["r"]["tot"] == 199300
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che differenza c'è tra forza e pressione?", "La forza si misura in newton; la pressione è la forza perpendicolare divisa per la superficie su cui si distribuisce e si misura in pascal."),
    f("Che cosa dice la legge di Stevin?", "La pressione dovuta a un liquido fermo è il prodotto di densità, accelerazione di gravità e profondità."),
    f("La pressione dipende dalla forma del recipiente?", "No. A parità di liquido dipende solo dalla profondità."),
    f("Si deve sommare la pressione atmosferica?", "Sì, se si chiede la pressione totale in un recipiente aperto; no, se si chiede solo quella dovuta al liquido."),
]

assert 1000 * g * (5 - 3) == 19600 and R(92, 100) * 1000 == 920

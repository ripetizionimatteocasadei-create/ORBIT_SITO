from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# la porta: 10 N a 80 cm e a 10 cm
assert 10 * R(8, 10) == 8 and 10 * R(1, 10) == 1 and R(8, 1) / R(1, 10) == 80
# obliqua a 30 gradi
assert R(8, 10) / 2 == R(4, 10) and 10 * R(4, 10) == 4
# somma dei momenti: +30*0,4 - 10*0,5
assert 30 * R(4, 10) == 12 and 10 * R(1, 2) == 5 and 12 - 5 == 7
# altalena: 30 kg a 2 m, 40 kg a 1,5 m
assert 30 * g == 294 and 40 * g == 392 and 294 * 2 == 588 and 392 * R(3, 2) == 588
# chiave inglese
assert R(30, 1) / R(15, 100) == 200 and R(30, 1) / R(3, 10) == 100 and 200 * R(15, 100) == 30
# tabella della distanza
assert [20 * R(c, 100) for c in (10, 20, 40, 80)] == [2, 4, 8, 16]
# esempio svolto: asta con tre forze
assert 12 * R(5, 10) == 6 and 20 * R(2, 10) == 4 and 5 * R(8, 10) == 4 and 6 - 4 - 4 == -2 and R(2, 1) / R(4, 10) == 5
# prova tu e problema
assert 25 * R(4, 10) == 10 and R(24, 1) / R(2, 10) == 120 and R(18, 1) / 60 == R(3, 10)
assert 200 * R(9, 10) == 180 and R(180, 1) / R(3, 10) == 600

st = node_js("forze.js", "{f: M.moFigura(M.momento(10,80,'perp')), l: M.moLettura(M.momento(10,80,'perp')), r: M.momento(10,80,'perp')}")
assert st["r"]["M"] == 8
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è il momento di una forza?", "È la grandezza che misura la capacità di una forza di far ruotare un corpo attorno a un punto. Si ottiene moltiplicando l'intensità della forza per il braccio."),
    f("Che cos'è il braccio?", "È la distanza tra il punto di rotazione e la retta lungo cui agisce la forza, misurata in perpendicolare."),
    f("In che unità si misura il momento?", "In newton per metro."),
    f("Quando il momento è nullo?", "Quando la forza è nulla, oppure quando la sua retta d'azione passa per il punto di rotazione, perché il braccio è zero."),
]

# schiaccianoci e borsa
assert 50 * R(12, 100) == 6 and R(6, 1) / R(3, 100) == 200 and R(12, 3) == 4 and 40 * R(1, 2) == 20 and 40 * R(1, 10) == 4

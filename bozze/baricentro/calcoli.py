from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

# manubrio: 6 kg e 2 kg, 80 cm
assert R(2 * 80, 8) == 20 and 80 - 20 == 60 and 6 * 20 == 2 * 60 == 120
# tre masse
assert R(1 * 0 + 2 * 30 + 2 * 80, 5) == 44
# tabella: 1 kg fisso e seconda massa crescente, asta 100
assert [R(100 * m, 1 + m) for m in (1, 3, 4, 9)] == [50, 75, 80, 90]
# nel piano: quattro masse uguali ai vertici 40x20; poi una raddoppiata
assert R(0 + 40 + 40 + 0, 4) == 20 and R(0 + 0 + 20 + 20, 4) == 10
assert R(0 + 40 + 2 * 40 + 0, 5) == 24 and R(0 + 0 + 2 * 20 + 20, 5) == 12
# esempio svolto: righello 100 cm di 0,2 kg con 0,3 kg a 90 cm
assert (R(2, 10) * 50 + R(3, 10) * 90) / R(5, 10) == 74
# prova tu e problema
assert R(3 * 40, 4) == 30 and R(2 * 30 + 2 * 80, 5) == 44 and R(4 * 30, 10) == 12
assert R(40 - 25, 1) == 15

st = node_js("forze.js", "{f: M.brFigura(M.baricentro(6,2,100)), l: M.brLettura(M.baricentro(6,2,100)), r: M.baricentro(6,2,100)}")
assert st["r"]["x"] == 25
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è il baricentro?", "È il punto in cui si può pensare applicato tutto il peso di un corpo. Si chiama anche centro di gravità."),
    f("Il baricentro sta sempre dentro il corpo?", "No. In un anello, in una ciambella o in una squadra può trovarsi in una zona vuota."),
    f("Come si trova sperimentalmente?", "Si appende il corpo per un punto e si traccia la verticale con un filo a piombo; si ripete con un altro punto. Le due linee si incontrano nel baricentro."),
    f("Quando un corpo appoggiato si ribalta?", "Quando la verticale che passa per il baricentro cade fuori dalla base di appoggio."),
]

assert 1 * (44 - 0) + 2 * (44 - 30) == 2 * (80 - 44) == 72

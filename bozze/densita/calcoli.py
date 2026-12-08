from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
n = lambda s: R(str(s))

assert R(270, 100) == n("2.7") and R(135, 50) == n("2.7")
assert n("7.9") * 1000 == 7900 and n("1.2") / 1000 == n("0.0012") and R(1, 1000) / R(1, 10**6) == 1000
assert [n("7.9") * V for V in (10, 20, 50, 100)] == [79, 158, 395, 790] and n("2.7") * 100 == 270
assert R(158, 20) == n("7.9") and R(54, 20) == n("2.7")
# widget: legno al massimo, ferro al minimo
assert n("0.7") * 500 == 350 and n("7.9") * 10 == 79
assert 62 - 50 == 12
# esempio: braccialetto
assert 46 - 40 == 6 and round(float(R(58, 6)), 1) == 9.7 and n("19.3") * 6 == n("115.8") and R(58, 6) / n("19.3") < n("0.51")
# prova tu
assert R(540, 200) == n("2.7") and n("7.9") * 30 == 237 and 100 / n("2.5") == 40
# errori
assert round(float(R(100, 270)), 2) == 0.37 and n("0.27") * 1000 == 270 and n("2.7") * 1000 == 2700
# problema nuovo
assert 4 * 3 * n("2.5") == 30 and n("1.2") * 30 == 36

st = node_js("misure.js", "{f: M.deFigura(M.densita(27,100)), l: M.deLettura(M.densita(27,100)), v: M.densita(27,100)}")
assert st["v"]["massa"] == "270" and not st["v"]["galleggia"]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Densità e peso specifico sono la stessa cosa?",
     "No. La densità è massa diviso volume; il peso specifico è peso diviso volume e si misura in newton al metro cubo.",
     "No. La densità è massa diviso volume; il peso specifico è peso diviso volume e si misura in newton al metro cubo."),
    ("Perché il ghiaccio galleggia sull'acqua?",
     "Perché l'acqua, gelando, aumenta di volume: la stessa massa occupa più spazio e la densità scende sotto quella del liquido.",
     "Perché l'acqua, gelando, aumenta di volume: la stessa massa occupa più spazio e la densità scende sotto quella del liquido."),
    ("La densità cambia sulla Luna?",
     "No, a parità di condizioni: massa e volume di un oggetto restano gli stessi. A cambiare è il peso.",
     "No, a parità di condizioni: massa e volume di un oggetto restano gli stessi. A cambiare è il peso."),
    ("Che cos'è la densità di un oggetto non omogeneo?",
     "È una densità media: la massa totale divisa per il volume totale, come nel caso di una nave piena d'aria.",
     "È una densità media: la massa totale divisa per il volume totale, come nel caso di una nave piena d'aria."),
]

from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
n = lambda s: R(str(s))
media = lambda v: sum(map(n, v)) / len(v)
semi = lambda v: (max(map(n, v)) - min(map(n, v))) / 2
su = lambda x, cifre: R(int((x * 10**cifre + R(1, 2)) // 1), 10**cifre)   # arrotonda per eccesso dal 5
sig = lambda s: len(s.replace(",", "").lstrip("0"))

t = ["0.41", "0.46", "0.42"]
assert media(t) == n("0.43") and semi(t) == n("0.025") and su(semi(t), 2) == n("0.03")
assert n("21.4") - n("0.1") == n("21.3") and n("21.4") + n("0.1") == n("21.5")
assert R(1, 10) == n("0.1") and R(1, 2000) == n("0.0005")
assert [sig(s) for s in ("347", "5,08", "0,0042", "3,50")] == [3, 3, 2, 3]
assert su(n("4.3728"), 2) == n("4.37") and su(n("4.376"), 2) == n("4.38") and su(n("0.0731"), 2) == n("0.07") and su(n("12.4682"), 2) == n("12.47")
assert n("4.2") * n("3.16") == n("13.272") and su(n("13.272"), 0) == 13 and n("12.3") + n("0.456") == n("12.756") and su(n("12.756"), 1) == n("12.8")
assert n("35.2") - n("0.3") == n("34.9") and n("35.2") + n("0.3") == n("35.5") and n("35.6") - n("0.2") == n("35.4") <= n("35.5") and n("35.6") + n("0.2") == n("35.8") and n("36.0") - n("0.2") > n("35.5")
# esempio
L = ["70.2", "70.5", "70.1", "70.4", "70.3"]
assert sum(map(n, L)) == n("351.5") and media(L) == n("70.3") and semi(L) == n("0.2") and su(semi(L) / media(L), 3) == n("0.003")
# prova tu
assert semi(["12.4", "11.8", "12.0"]) == n("0.3") and R(1, 50) * 100 == 2 and sig("0,0036") == 2
# errori e problema nuovo
assert R(1, 2) * 100 == 50 and R(10, 100) == n("0.10") and R(1, 100) == n("0.01")

st = node_js("misure.js", "{f: M.inFigura(M.incertezza(202,208,205),'dati'), l: M.inLettura(M.incertezza(202,208,205),'dati'), v: M.incertezza(202,208,205)}")
assert st["v"]["valore"] == 205 and st["v"]["errore"] == 3
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Errore e incertezza sono la stessa cosa?",
     "A scuola spesso si usano come sinonimi. Incertezza è il termine più preciso: non indica uno sbaglio, ma il margine entro cui il valore è noto.",
     "A scuola spesso si usano come sinonimi. Incertezza è il termine più preciso: non indica uno sbaglio, ma il margine entro cui il valore è noto."),
    ("Che differenza c'è tra errori casuali e sistematici?",
     "Quelli casuali fanno oscillare le misure sopra e sotto, e ripetendo si compensano in parte. Quelli sistematici le spostano tutte dalla stessa parte, per esempio con una bilancia che non parte da zero.",
     "Quelli casuali fanno oscillare le misure sopra e sotto, e ripetendo si compensano in parte. Quelli sistematici le spostano tutte dalla stessa parte, per esempio con una bilancia che non parte da zero."),
    ("Quante misure devo fare?",
     "Almeno tre o cinque a scuola. Con molte misure la semidispersione non basta più e si usano strumenti statistici.",
     "Almeno tre o cinque a scuola. Con molte misure la semidispersione non basta più e si usano strumenti statistici."),
    ("I numeri esatti hanno cifre significative?",
     "I conteggi e le definizioni, come i 60 secondi di un minuto, sono esatti: non limitano le cifre del risultato.",
     "I conteggi e le definizioni, come i 60 secondi di un minuto, sono esatti: non limitano le cifre del risultato."),
]

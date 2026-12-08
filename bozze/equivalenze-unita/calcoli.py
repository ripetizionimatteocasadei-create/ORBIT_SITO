from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
n = lambda s: R(str(s))
d = lambda k: sp.Integer(10) ** k
km, dm, cm, mm = d(3), d(-1), d(-2), d(-3)

assert n("3.5") / cm == 350 and n("3.5") * km == 3500 and 250 / km == n("0.25")
assert n("2.4") * 1000 == 2400 and R(750, 1000) == n("0.75") and n("1.5") * 1000 == 1500
# superfici e volumi
assert 1 / dm**2 == 100 and 1 / cm**2 == 10000 and n("2.3") / cm**2 == 23000 and 4500 * cm**2 == n("0.45") and 100**2 == 10000
assert 1 / dm**3 == 1000 and 1 / cm**3 == 1000000 and n("2.5") / dm**3 == 2500
# tempi
assert n("2.25") * 60 == 135 and R(90, 60) == n("1.5") and divmod(135, 60) == (2, 15)
# unità composte
assert R(72 * 1000, 3600) == 20 and R(36, 10) == R(3600, 1000)
assert n("0.001") / n("0.000001") == 1000 and n("2.7") * 1000 == 2700 and 4 * mm**3 == 4 * d(-9)
assert n("0.8") * km == 800 and 800 - 750 == 50 and n("0.25") * 1000 + 150 == 400 and R(400, 1000) == n("0.4")
# esempio: piscina
assert 160 * cm == n("1.6") and 25 * n("12.5") * n("1.6") == 500 and 500 * 1000 == 500000 and 500000 / sp.Integer(500) == 1000 and divmod(1000, 60) == (16, 40)
# prova tu
assert n("3.5") * km == 3500 and n("2.4") / cm**2 == 24000 and 90 / n("3.6") == 25
# errori
assert 3 / cm == 300 and 5 / dm**2 == 500 and n("1.5") * 60 == 90 and 36 * n("3.6") == n("129.6") and 36 / n("3.6") == 10
# problema nuovo
assert 15 * mm == n("0.015") and 80 * n("0.015") == n("1.2") and n("1.2") * 1000 == 1200

st = node_js("misure.js", "{f: M.umFigura(M.equivalenza(5,1)), l: M.umLettura(M.equivalenza(5,1)), v: M.equivalenza(5,1)}")
assert st["v"]["valore"] == "100"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Devo imparare a memoria la scala delle unità?",
     "Basta ricordare l'ordine dei prefissi e che ogni gradino vale dieci. Per superfici e volumi il fattore si eleva al quadrato o al cubo.",
     "Basta ricordare l'ordine dei prefissi e che ogni gradino vale dieci. Per superfici e volumi il fattore si eleva al quadrato o al cubo."),
    ("Un litro e un chilogrammo sono la stessa cosa?",
     "No: il litro misura un volume, il chilogrammo una massa. Per l'acqua un litro ha massa di circa un chilogrammo, per altre sostanze no.",
     "No: il litro misura un volume, il chilogrammo una massa. Per l'acqua un litro ha massa di circa un chilogrammo, per altre sostanze no."),
    ("Un'equivalenza cambia le cifre significative?",
     "No. Cambiare unità non rende la misura più precisa: se gli zeri aggiunti confondono, scrivi il risultato in notazione scientifica.",
     "No. Cambiare unità non rende la misura più precisa: se gli zeri aggiunti confondono, scrivi il risultato in notazione scientifica."),
    ("Perché il fattore tra km/h e m/s è 3,6?",
     "Perché un'ora ha 3600 secondi e un chilometro 1000 metri: il loro quoziente è 3,6.",
     "Perché un'ora ha 3600 secondi e un chilometro 1000 metri: il loro quoziente è 3,6."),
]

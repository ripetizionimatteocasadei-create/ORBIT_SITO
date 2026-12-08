from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
d = lambda k: sp.Integer(10) ** k
n = lambda s: R(str(s))
sci = lambda a, k: n(a) * d(k)

assert sci("3.9", -7) > sci("4.2", -8) and sci("4.2", -8) == n("0.000000042") and sci("3.9", -7) == n("0.00000039")
assert 45 * d(2) == sci("4.5", 3) == 4500
assert sci("1.5", 11) == 150000000000 and sci(7, -6) == n("0.000007")
# prodotti e quozienti
assert sci(2, 5) * sci(3, -2) == sci(6, 3) and sci(8, 7) / sci(2, 3) == sci(4, 4)
assert sci(5, 3) * sci(4, 2) == 20 * d(5) == sci(2, 6) and sci(2, 6) / sci(5, 2) == sci("0.4", 4) == sci(4, 3)
# somme
assert sci("3.2", 4) + sci(5, 3) == sci("3.2", 4) + sci("0.5", 4) == sci("3.7", 4) and d(2) / d(8) == R(1, 10**6)
# ordine di grandezza (soglia 5; l'altra soglia citata è la radice di 10)
ordine = lambda a, k: k + 1 if n(a) >= 5 else k
assert ordine(3, 4) == 4 and ordine(7, 4) == 5 and ordine(7, -6) == -5 and round(float(sp.sqrt(10)), 2) == 3.16 and d(0) / d(-3) == 1000
# stima
assert sci("4.1", 3) * sci("1.9", -5) == sci("7.79", -2)
# esempio: Sole - Terra
assert sci("1.5", 11) / sci(3, 8) == 500 and n("1.5") / 3 == n("0.5") and 8 < R(500, 60) < 9
# prova tu
assert n("0.00036") == sci("3.6", -4) and sci(6, 4) * sci(7, -9) == 42 * d(-5) == sci("4.2", -4) and ordine("6.4", 6) == 7
# errori
assert 35 * d(3) == sci("3.5", 4) and n("0.004") == sci(4, -3) and 45000 == sci("4.5", 4) and sci(2, 3) + sci(3, 3) == sci(5, 3)
# problema nuovo
assert 24 * 60 == 1440 and 1440 * 365 * 15 == 7884000 and 7884000 * 70 == 551880000 and ordine("5.5188", 8) == 9

st = node_js("misure.js", "{f: M.nsFigura(M.notazione(42,4),'scrittura'), l: M.nsLettura(M.notazione(42,4),'scrittura'), v: M.notazione(42,4)}")
assert st["v"]["esteso"] == "42 000"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Come si scrive lo zero in notazione scientifica?",
     "Non si scrive: nessuna parte numerica compresa tra 1 e 10, moltiplicata per una potenza di dieci, dà zero.",
     "Non si scrive: nessuna parte numerica compresa tra 1 e 10, moltiplicata per una potenza di dieci, dà zero."),
    ("E se il numero è negativo?",
     "Si scrive il segno meno davanti e poi la notazione scientifica del suo valore assoluto.",
     "Si scrive il segno meno davanti e poi la notazione scientifica del suo valore assoluto."),
    ("Ordine di grandezza ed esponente sono la stessa cosa?",
     "Non sempre. Coincidono quando la parte numerica è minore di 5; altrimenti l'ordine di grandezza ha un esponente più grande di uno.",
     "Non sempre. Coincidono quando la parte numerica è minore di 5; altrimenti l'ordine di grandezza ha un esponente più grande di uno."),
    ("Quante cifre devo tenere nella parte numerica?",
     "Dipende da quanto è precisa la misura. È il tema delle cifre significative, legato all'incertezza.",
     "Dipende da quanto è precisa la misura. È il tema delle cifre significative, legato all'incertezza."),
]

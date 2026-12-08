from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

assert 20 + 3 == 23 and 400 + 300 == 700 and sp.sqrt(400**2 + 300**2) == 500
assert 5 + 5 == 10 and 5 - 5 == 0 and 5 + 3 == 8 and 5 - 3 == 2
# scala del disegno: 1 cm = 10 N
assert R(45, 10) == R(9, 2) and 3 * 10 == 30 and R(25, 10) == R(5, 2) and 6 * 10 == 60
# giro di pista
assert 400 * 3 == 1200
# esempio: casa-scuola
assert 600 + 200 == 800 and 600 - 200 == 400 and R(800, 400) == 2
# prova tu
assert 50 + 20 == 70 and 50 - 20 == 30
# errori
assert 30 + 30 == 60
# problema nuovo: lancetta dei minuti di 10 cm in mezz'ora
assert 2 * 10 == 20 and round(float(sp.pi * 10), 1) == 31.4

st = node_js("vettori.js", "{f: M.svFigura(M.vettore(4,1,false)), l: M.svLettura(M.vettore(4,1,false)), o: M.vettore(4,1,true)}")
assert st["o"]["verso"] == "sud-ovest"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Il tempo ha un verso: è un vettore?", "No. Scorre in un solo senso, ma non punta in una direzione dello spazio: per descriverlo basta un numero con la sua unità."),
    f("Una grandezza con il segno meno è un vettore?", "Non necessariamente. Una temperatura sotto zero è negativa ma resta scalare: il segno dice da che parte della scala si trova, non una direzione nello spazio."),
    f("Il modulo di un vettore può essere negativo?", "No. Il modulo è una lunghezza: vale zero o un numero positivo. Il segno meno davanti a un vettore indica il verso opposto."),
    f("Che differenza c'è tra direzione e verso?", "La direzione è la retta su cui sta il vettore; il verso è uno dei due sensi di percorrenza di quella retta."),
]

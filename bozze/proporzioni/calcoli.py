from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
ok = lambda a, b, c, d: R(a, b) == R(c, d) and a * d == b * c

assert ok(2, 3, 8, 12) and ok(2, 8, 3, 12) and ok(12, 3, 8, 2) and ok(3, 2, 12, 8)
assert ok(5, 2, 20, 8) and ok(1, 2, 4, 8) and 2 * 12 == 24 and 3 * 8 == 24
assert ok(6, 8, 15, 20) and ok(7, 4, 21, 12) and R(300 * 10, 4) == 750
# frazioni nei termini
assert R(1, 2) / R(3, 4) == R(2, 3) and ok(2, 3, 6, 9)
# medio proporzionale
assert sp.sqrt(4 * 25) == 10 and ok(4, 10, 10, 25)
# comporre e scomporre con somma e differenza
assert R(40 * 3, 8) == 15 and 40 - 15 == 25 and R(15, 25) == R(3, 5) and R(12 * 7, 3) == 28 and 28 - 12 == 16 and R(16, 28) == R(4, 7)
# scala
assert 6 * 25000 == 150000 and R(150000, 100000) == R(3, 2)
# prova tu, errori, problema
assert R(5 * 12, 3) == 20 and sp.sqrt(4 * 9) == 6 and R(5 * 8, 2) == 20 and R(2 * 8, 5) == R(16, 5) and not R(5, 8) == R(8, 20)
assert R(180 * 2, 9) == 40 and R(180 * 3, 9) == 60 and R(180 * 4, 9) == 80

st = node_js("proporzioni.js", "{f: M.ppFigura(M.proporzione(2,3,4,'base')), l: M.ppLettura(M.proporzione(2,3,4,'base')), r: M.proporzione(2,3,4,'base')}")
assert st["r"]["t"] == [2, 3, 8, 12]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Un termine di una proporzione può essere zero?", "I conseguenti no, perché sono divisori. Nelle proprietà che portano altri termini al posto dei conseguenti, anche quelli devono essere diversi da zero."),
    f("Che differenza c'è tra rapporto e proporzione?", "Il rapporto è un quoziente tra due numeri; la proporzione è l'uguaglianza tra due rapporti."),
    f("Quante soluzioni ha il medio proporzionale?", "Nell'algebra due, opposte tra loro. Quando i termini sono lunghezze o quantità si tiene quella positiva."),
    f("Posso usare le proporzioni per ogni problema con due grandezze?", "No. Servono quando c'è proporzionalità, diretta o inversa: va controllato che cosa succede a una grandezza quando si raddoppia l'altra."),
]

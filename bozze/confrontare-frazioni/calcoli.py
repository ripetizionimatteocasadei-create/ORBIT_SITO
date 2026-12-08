from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

assert R(3, 4) > R(5, 7) and R(21, 28) > R(20, 28)
assert R(5, 9) > R(4, 9) and R(3, 5) > R(3, 8) and R(7, 12) > R(1, 2) > R(4, 9) and R(8, 9) > R(6, 7)
assert 1 - R(8, 9) == R(1, 9) and 1 - R(6, 7) == R(1, 7)
assert R(-3, 4) < R(-2, 3) and 3 * 3 == 9 and 2 * 4 == 8
# esempio: 5/8, 7/12, 2/3
assert [R(5, 8), R(7, 12), R(2, 3)] == [R(15, 24), R(14, 24), R(16, 24)] and R(7, 12) < R(5, 8) < R(2, 3)
# prova tu
assert R(4, 7) < R(3, 5) and 4 * 5 == 20 and 3 * 7 == 21
assert [R(3, 4), R(5, 6), R(7, 9)] == [R(27, 36), R(30, 36), R(28, 36)]
assert (R(1, 3) + R(1, 2)) / 2 == R(5, 12)
# errori
assert R(1, 8) < R(1, 3) and R(2, 3) < R(5, 7) and R(-1, 2) < R(-1, 3)
assert R(3, 8) == R(9, 24) < R(16, 24) == R(2, 3)
# problema nuovo: frazione con denominatore 10 tra 2/3 e 3/4
assert [k for k in range(1, 10) if R(2, 3) < R(k, 10) < R(3, 4)] == [7]
assert R(2, 3) == R(40, 60) and R(3, 4) == R(45, 60) and R(7, 10) == R(42, 60)

# sezione aggiunta
assert R(2, 5) == R(6, 15) < R(7, 15) and R(5, 11) > R(4, 9) and 5 * 9 == 45 and 4 * 11 == 44

# sezione aggiunta
assert R(5, 4) == 1 + R(1, 4) and R(-1, 2) < 0 < R(5, 4)

st = node_js("frazioni.js", "{f: M.cfFigura(M.confronta(3,4,5,7),'barre'), l: M.cfLettura(M.confronta(3,4,5,7)), s: M.confronta(3,4,5,7).segno}")
assert st["s"] == ">"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Il prodotto in croce funziona sempre?",
     "Funziona quando i due denominatori sono positivi. Se c'è un segno meno, scrivilo al numeratore prima di fare i prodotti.",
     "Funziona quando i due denominatori sono positivi. Se c'è un segno meno, scrivilo al numeratore prima di fare i prodotti."),
    ("Posso confrontare le frazioni con i numeri decimali?",
     "Sì: si divide numeratore per denominatore e si confrontano i risultati. Con i decimali periodici bisogna scrivere abbastanza cifre per vedere la prima differenza.",
     "Sì: si divide numeratore per denominatore e si confrontano i risultati. Con i decimali periodici bisogna scrivere abbastanza cifre per vedere la prima differenza."),
    ("Tra due frazioni ce n'è sempre un'altra?",
     "Sì. La loro media sta esattamente a metà. Ripetendo il ragionamento se ne trovano quante si vuole, cosa che con i numeri interi non succede.",
     "Sì. La loro media sta esattamente a metà. Ripetendo il ragionamento se ne trovano quante si vuole, cosa che con i numeri interi non succede."),
    ("Come si confrontano una frazione e un intero?",
     "Si scrive l'intero come frazione con lo stesso denominatore: 2 è uguale a 14/7, quindi 15/7 supera 2.",
     "Si scrive l'intero come frazione con lo stesso denominatore: 2 è uguale a 14/7, quindi 15/7 supera 2."),
]

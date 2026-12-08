from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
m = lambda cm: R(cm, 100)

# tabella: k = 50 N/m
assert [50 * m(x) for x in (2, 4, 6, 10)] == [1, 2, 3, 5] and R(1, 1) / m(2) == 50
assert 12 + 4 == 16 and 16 - 12 == 4 and 200 * m(3) == 6 and R(6, 200) == m(3)
assert R(2, 1) / 20 == m(10) and R(2, 1) / 200 == m(1)
# esempio: 300 g
assert R(3, 10) * R(98, 10) == R(294, 100) and R(294, 100) / m(6) == 49 and R(5, 10) * R(98, 10) == R(49, 10) and R(49, 10) / 49 == m(10) and 15 + 10 == 25
# dinamometro
assert 25 * m(8) == 2
# molle insieme
assert R(10, 100) == m(10) and R(10, 50) == m(20) and R(10, 200) == m(5)
# prova tu, errori, problema
assert 80 * m(5) == 4 and R(6, 1) / m(10) == 60 and R(3, 1) / 100 == m(3) and 50 * 4 == 200
assert (R(5, 1) - 2) / (m(18) - m(12)) == 50 and m(12) - R(2, 50) == m(8)

st = node_js("forze.js", "{f: M.hkFigura(M.molla(50,3),'molla'), l: M.hkLettura(M.molla(50,3)), r: M.molla(50,3)}")
assert st["r"]["cm"] == 6
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Perché nella legge di Hooke a volte compare un segno meno?", "Indica che la forza della molla ha verso opposto alla deformazione: se allunghi, tira indietro; se comprimi, spinge in fuori."),
    f("La costante elastica dipende dalla forza applicata?", "No, finché si resta nel campo elastico. Dipende da come è fatta la molla: materiale, spessore del filo, numero e diametro delle spire."),
    f("La legge di Hooke vale per ogni oggetto elastico?", "È una buona approssimazione per piccole deformazioni. Un elastico di gomma, per esempio, se ne discosta già presto."),
    f("Che cosa succede oltre il limite di elasticità?", "Togliendo la forza il corpo non torna alla forma iniziale, e la proporzionalità tra forza e deformazione non vale più."),
]
assert 40 * m(5) == 2 and 40 * m(15) == 6 and R(4, 40) == m(10) and R(6, 2) == R(15, 5)

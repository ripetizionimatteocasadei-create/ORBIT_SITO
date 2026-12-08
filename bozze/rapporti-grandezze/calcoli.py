from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

# rapporti
assert R(12, 18) == R(2, 3) and R(300, 40) == R(15, 2) and R(150, 2) == 75 and R(90, 45) == 2
# diretta: pane a 4 euro al chilo
assert [4 * x for x in (1, 2, 3, 5)] == [4, 8, 12, 20] and R(12, 3) == 4
# inversa: 120 km
assert [R(120, v) for v in (30, 40, 60, 120)] == [4, 3, 2, 1] and 30 * 4 == 120
# non proporzionale: taxi
assert [3 + 2 * x for x in (1, 2, 4)] == [5, 7, 11] and R(5, 1) != R(7, 2)
# quadrato
assert [4 * l for l in (2, 4)] == [8, 16] and [l * l for l in (2, 4)] == [4, 16]
# tabella da riconoscere
assert [R(y, x) for x, y in ((2, 7), (4, 14), (6, 21))] == [R(7, 2)] * 3 and [x * y for x, y in ((2, 18), (3, 12), (9, 4))] == [36] * 3
# esempio: stampante
assert R(90, 6) == 15 and 15 * 10 == 150 and R(240, 15) == 16 and 90 * 1 == 90 and R(150, 25) == 6
# prova tu, errori, problema
assert R(300, 40) == R(15, 2) and R(15, 5) * 8 == 24 and 3 * 8 == 24 and R(24, 6) == 4
assert R(6 * 4, 8) == 3 and 8 * 3 == 24

st = node_js("proporzioni.js", "{f: M.gpFigura(M.grandezze(2,3,'diretta')), l: M.gpLettura(M.grandezze(2,3,'diretta')), r: M.grandezze(2,3,'diretta')}")
assert st["r"]["y"] == 6
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Se una grandezza cresce quando cresce l'altra, sono direttamente proporzionali?", "Non basta. Serve che il rapporto tra i valori corrispondenti resti sempre lo stesso: al doppio dell'una deve corrispondere il doppio dell'altra."),
    f("La costante di proporzionalità ha un'unità di misura?", "Sì, quando le grandezze sono diverse: per esempio euro al chilogrammo oppure chilometri all'ora."),
    f("Che grafico ha la proporzionalità inversa?", "Un ramo di iperbole: una curva che scende e si avvicina agli assi senza toccarli."),
    f("Il rapporto tra due grandezze uguali per tipo ha unità?", "No. Se le esprimi nella stessa unità, questa si semplifica e resta un numero puro."),
]
assert 24 * 10 == 240 and R(240, 16) == 15

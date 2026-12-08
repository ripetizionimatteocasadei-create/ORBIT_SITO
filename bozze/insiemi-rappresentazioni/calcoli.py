from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

assert [x for x in range(1, 16) if x % 3 == 0] == [3, 6, 9, 12, 15]
assert [x for x in range(10) if x % 2 == 0] == [0, 2, 4, 6, 8]
assert len(set("mamma")) == 2 and len(set("matematica")) == 6
assert [x for x in range(1, 13) if 12 % x == 0] == [1, 2, 3, 4, 6, 12]
assert 2 ** 3 == 8 and 2 ** 2 == 4 and 2 ** 4 == 16
assert [x for x in range(0, 100) if x * x < 20] == [0, 1, 2, 3, 4]
assert [x for x in range(1, 20) if x % 2 == 0 and x % 2 == 1] == []
assert [x for x in range(1, 20) if x % 4 == 0 and x < 20] == [4, 8, 12, 16]
assert [x for x in range(-3, 3)] == [-3, -2, -1, 0, 1, 2]

st = node_js("insiemi.js", "{f: M.isFigura(M.multipli(3,15),'elenco'), l: M.isLettura(M.multipli(3,15),'elenco'), r: M.multipli(3,15)}")
assert st["r"]["el"] == [3, 6, 9, 12, 15]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("L'ordine degli elementi conta?", "No. Due elenchi con gli stessi elementi in ordine diverso descrivono lo stesso insieme."),
    f("L'insieme vuoto è un sottoinsieme di ogni insieme?", "Sì. Non esiste nessun suo elemento che possa stare fuori dall'altro insieme."),
    f("Che differenza c'è tra appartiene ed è contenuto?", "Appartiene collega un elemento a un insieme; è contenuto collega due insiemi tra loro."),
    f("Le persone simpatiche della classe formano un insieme?", "In senso matematico no: manca un criterio che permetta a tutti di decidere allo stesso modo chi ne fa parte."),
]

from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
c = lambda g: sp.cos(sp.pi * g / 180)
s = lambda g: sp.sin(sp.pi * g / 180)

assert [6 * 4 * c(g) for g in (0, 60, 90, 120, 180)] == [24, 12, 0, -12, -24]
assert [6 * 4 * s(g) for g in (0, 30, 90, 150, 180)] == [0, 12, 24, 12, 0]
assert 3 * 2 + 4 * 5 == 26 and 3 * 4 + 4 * (-3) == 0 and 3 * 5 - 4 * 2 == 7
# lavoro, momento
assert 50 * 8 * c(60) == 200 and 50 * 8 == 400 and 40 * R(25, 100) == 10 and R(25, 100) * 40 * s(30) == 5
# prova tu
assert 8 * 5 * c(60) == 20 and 10 * 3 * s(30) == 15 and 20 * 5 * c(180) == -100
# errori e problema
assert 5 * 4 * c(90) == 0 and 15 * R(80, 100) == 12 and 12 / R(30, 100) == 40

st = node_js("vettori.js", "{f: M.prFigura(M.prodotti(6,4,60),'scalare'), l: M.prLettura(M.prodotti(6,4,60),'scalare'), r: M.prodotti(6,4,60)}")
assert abs(st["r"]["scalare"] - 12) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Il prodotto scalare è un vettore?", "No. Il risultato è un numero con la sua unità, che può essere positivo, negativo o nullo."),
    f("Il prodotto vettoriale è commutativo?", "No. Scambiando l'ordine dei fattori si ottiene il vettore opposto: stesso modulo, verso contrario."),
    f("Quando si annullano i due prodotti?", "Con vettori non nulli, quello scalare si annulla se sono perpendicolari, quello vettoriale se sono paralleli."),
    f("Si può dividere per un vettore?", "No. Nessuno dei due prodotti ha un'operazione inversa che si comporti come la divisione tra numeri."),
]

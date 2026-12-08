from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
c = lambda g: sp.cos(sp.pi * g / 180)
s = lambda g: sp.sin(sp.pi * g / 180)
uno = lambda x: round(float(x), 1)

assert uno(10 * c(30)) == 8.7 and 10 * s(30) == 5 and 10 * c(60) == 5 and uno(10 * s(60)) == 8.7 and uno(10 * c(45)) == 7.1
assert (round(float(c(30)), 3), round(float(c(45)), 3)) == (0.866, 0.707)
assert sp.sqrt(8**2 + 6**2) == 10 and R(8, 10) == R(4, 5) and R(6, 10) == R(3, 5)
assert 20 * c(120) == -10 and uno(20 * s(120)) == 17.3
# somma per componenti
assert 10 + 10 * c(60) == 15 and uno(10 * s(60)) == 8.7 and sp.simplify(sp.sqrt(15**2 + (10 * s(60))**2) - sp.sqrt(300)) == 0 and uno(sp.sqrt(300)) == 17.3
# esempio: slitta
assert uno(40 * c(30)) == 34.6 and 40 * s(30) == 20 and uno(sp.sqrt(R(346, 10)**2 + 20**2)) == 40.0
# prova tu
assert 12 * c(60) == 6 and uno(12 * s(60)) == 10.4 and sp.sqrt(6**2 + 8**2) == 10 and (3 - 5, 4 + 1) == (-2, 5)
# errori, piano inclinato
assert 3 + 4 == 7 and sp.sqrt(3**2 + 4**2) == 5 and 100 * s(30) == 50 and uno(100 * c(30)) == 86.6

st = node_js("vettori.js", "{f: M.scFigura(M.componenti(10,30),'assi'), l: M.scLettura(M.componenti(10,30)), r: M.componenti(10,30)}")
assert abs(st["r"]["y"] - 5) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Le componenti di un vettore possono essere negative?", "Sì. Il segno dice se la componente punta nel verso positivo dell'asse oppure in quello contrario."),
    f("Una componente può essere più grande del modulo?", "Non con assi perpendicolari: ciascuna componente, in valore assoluto, vale al massimo quanto il modulo."),
    f("Il seno va sempre con la componente verticale?", "No. Dipende da quale angolo conosci: il coseno va con il cateto adiacente all'angolo, il seno con quello opposto."),
    f("Devo scegliere per forza assi orizzontale e verticale?", "No. Gli assi si scelgono come conviene; sul piano inclinato si usano un asse parallelo e uno perpendicolare al piano."),
]

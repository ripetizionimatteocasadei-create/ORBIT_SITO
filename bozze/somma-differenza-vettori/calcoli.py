from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

assert sp.sqrt(3**2 + 4**2) == 5 and 3 + 4 == 7 and 4 - 3 == 1
assert 12 + 8 == 20 and 12 - 8 == 4
assert sp.sqrt(6**2 + 8**2) == 10
# tre spostamenti
assert 5 + (-2) == 3 and sp.sqrt(3**2 + 4**2) == 5
# due vettori uguali a 120 gradi
assert sp.simplify(sp.sqrt(5**2 + 5**2 + 2 * 5 * 5 * sp.cos(2 * sp.pi / 3))) == 5
assert round(float(sp.sqrt(50)), 1) == 7.1
# differenza: velocita
assert 20 - 15 == 5 and 20 + 15 == 35 and sp.sqrt(20**2 + 15**2) == 25
# esempio: nuotatore
assert sp.sqrt(R(8, 10)**2 + R(6, 10)**2) == 1 and 40 / R(8, 10) == 50 and R(6, 10) * 50 == 30 and sp.sqrt(40**2 + 30**2) == 50
# prova tu
assert 20 - 12 == 8 and sp.sqrt(30**2 + 40**2) == 50 and 15 + 9 == 24
# errori
assert sp.sqrt(5**2 + 12**2) == 13 and 5 + 12 == 17

st = node_js("vettori.js", "{f: M.sdFigura(M.somma(4,3,90,false)), l: M.sdLettura(M.somma(4,3,90,false)), a: M.somma(4,3,0,false).r, b: M.somma(4,3,180,false).r, c: M.somma(5,5,120,false).r}")
assert st["a"] == 7 and abs(st["b"] - 1) < 1e-9 and abs(st["c"] - 5) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("La somma di due vettori può essere più corta di entrambi?", "Sì. Se i due vettori puntano quasi in versi opposti si compensano in gran parte, e il risultato è più corto di ciascuno."),
    f("Conta l'ordine in cui li metto punta-coda?", "No. La somma è commutativa: si percorre un cammino diverso ma si arriva nello stesso punto."),
    f("Quando posso usare il teorema di Pitagora?", "Quando i due vettori sono perpendicolari. In quel caso la somma è l'ipotenusa di un triangolo rettangolo."),
    f("La differenza di due vettori è commutativa?", "No. Scambiando l'ordine si ottiene il vettore opposto: stesso modulo, verso contrario."),
]

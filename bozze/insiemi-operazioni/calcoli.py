from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

A, B = {2, 4, 6, 8, 10, 12}, {3, 6, 9, 12}
U = set(range(1, 13))
assert A | B == {2, 3, 4, 6, 8, 9, 10, 12} and A & B == {6, 12} and A - B == {2, 4, 8, 10} and B - A == {3, 9}
assert U - A == {1, 3, 5, 7, 9, 11} and U - (A | B) == {1, 5, 7, 11} and (U - A) & (U - B) == U - (A | B)
assert len(A) == 6 and len(B) == 4 and len(A & B) == 2 and len(A | B) == 8 == 6 + 4 - 2
# classe: 25 alunni, 14 calcio, 11 nuoto, 5 entrambi
assert 14 + 11 - 5 == 20 and 25 - 20 == 5 and 14 - 5 == 9 and 11 - 5 == 6 and 9 + 5 + 6 + 5 == 25
# divisori
D12, D18 = {d for d in range(1, 13) if 12 % d == 0}, {d for d in range(1, 19) if 18 % d == 0}
assert D12 & D18 == {1, 2, 3, 6} and max(D12 & D18) == 6
# prova tu, problema
X, Y = {1, 3, 5, 7}, {5, 7, 9}
assert X | Y == {1, 3, 5, 7, 9} and X & Y == {5, 7} and X - Y == {1, 3}
assert 18 + 15 + 12 - 7 - 5 - 4 + 2 == 31 and 40 - 31 == 9

st = node_js("insiemi.js", "{f: M.uiFigura(M.operazione(2,3,'unione')), l: M.uiLettura(M.operazione(2,3,'unione')), r: M.operazione(2,3,'unione')}")
assert st["r"]["R"] == sorted(A | B)
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("La parola o dell'unione esclude chi sta in entrambi?", "No. In matematica è inclusiva: un elemento che sta in tutti e due gli insiemi appartiene all'unione."),
    f("La differenza tra due insiemi è commutativa?", "No. Togliere dal primo ciò che sta nel secondo dà in generale un risultato diverso dal contrario."),
    f("Che cosa vuol dire che due insiemi sono disgiunti?", "Che non hanno elementi in comune: la loro intersezione è l'insieme vuoto."),
    f("Il complementare dipende dall'insieme universo?", "Sì. Contiene ciò che sta nell'universo e fuori dall'insieme, quindi cambiando universo cambia il risultato."),
]

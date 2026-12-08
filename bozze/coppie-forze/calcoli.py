from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

# volante: 15 N per mano, 36 cm
assert 15 * R(36, 100) == R(54, 10) and 15 * R(18, 100) == R(27, 10) and R(27, 10) * 2 == R(54, 10) and R(54, 10) / R(36, 100) == 15
# indipendenza dal punto: perno a x metri dalla prima forza
for x in (0, R(1, 10), R(36, 100), R(1, 2), 1):
    assert 15 * x + 15 * (R(36, 100) - x) == R(54, 10)
assert 15 * R(10, 100) == R(15, 10) and 15 * R(26, 100) == R(39, 10) and 15 * R(50, 100) == R(75, 10) and 15 * R(14, 100) == R(21, 10) and R(75, 10) - R(21, 10) == R(54, 10)
# rubinetto e manubrio
assert 8 * R(6, 100) == R(48, 100) and 40 * R(1, 2) == 20
# stesso momento in tanti modi
assert [F * R(c, 100) for F, c in ((10, 60), (20, 30), (30, 20), (60, 10))] == [6] * 4
# esempio svolto
assert 25 * R(4, 10) == 10 and 40 * R(15, 100) == 6 and 10 - 6 == 4 and R(4, 1) / R(2, 10) == 20
# prova tu e problema
assert 20 * R(3, 10) == 6 and R(12, 1) / 30 == R(4, 10) and R(24 * 10, 40) == 6
assert 90 * R(6, 100) == R(54, 10) and R(54, 10) / R(24, 100) == R(225, 10)

st = node_js("forze.js", "{f: M.cpFigura(M.coppia(15,35,'antiorario')), l: M.cpLettura(M.coppia(15,35,'antiorario')), r: M.coppia(15,35,'antiorario')}")
assert abs(st["r"]["M"] - 5.25) < 1e-9
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è una coppia di forze?", "È l'insieme di due forze di uguale intensità, parallele e di verso opposto, applicate su rette diverse di uno stesso corpo rigido."),
    f("Quanto vale la risultante di una coppia?", "È nulla: la coppia non sposta il corpo nel suo insieme, tende soltanto a farlo ruotare."),
    f("Il momento di una coppia dipende dal punto scelto?", "No. Vale sempre l'intensità di una forza per la distanza tra le due rette d'azione, qualunque sia il punto."),
    f("Come si equilibra una coppia?", "Con un'altra coppia di momento uguale e verso di rotazione opposto. Una sola forza non basta."),
]

# tabelle del momento
assert [15 * R(d, 10) for d in (1, 2, 4, 8)] == [R(3, 2), 3, 6, 12] and [F * R(4, 10) for F in (5, 10, 20, 40)] == [2, 4, 8, 16] and 30 * R(4, 10) == 4 * (15 * R(2, 10))

assert R(100, 1) / R(4, 10) == 250 and R(100, 1) / R(1, 2) == 200

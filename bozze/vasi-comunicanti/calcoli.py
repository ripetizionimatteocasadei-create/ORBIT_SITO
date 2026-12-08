from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

assert 1000 * g * R(2, 10) == 1960 == 800 * g * R(25, 100)
assert R(1000 * 20, 800) == 25 and R(1000 * 136, 13600) == 10 and R(1000 * 27, 900) == 30
assert 25 - 20 == 5
# tubo a U: olio aggiunto in un tubo con acqua, sezioni uguali
assert R(1000 * 18, 900) == 20 and 20 - 18 == 2 and R(18, 2) == 9
# barometro / acqua e mercurio
assert R(76 * 13600, 1000) == R(10336, 10)
# serbatoio: dislivello 30 m
assert 1000 * g * 30 == 294000
# esempio svolto
assert R(800 * 15, 1000) == 12 and 1000 * g * R(12, 100) == 1176 == 800 * g * R(15, 100)
# prova tu e problema
assert R(1000 * 16, 800) == 20 and R(1000 * 10, 8) == 1250 and 98 * 30 == 2940
assert R(10 + 30, 2) == 20

st = node_js("forze.js", "{f: M.vcFigura(M.vasi(20,800)), l: M.vcLettura(M.vasi(20,800)), r: M.vasi(20,800)}")
assert st["r"]["h2"] == 25
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cosa dice il principio dei vasi comunicanti?", "In recipienti collegati che contengono uno stesso liquido in quiete, aperti all'aria, le superfici libere si dispongono alla stessa quota."),
    f("La forma o la larghezza dei recipienti conta?", "No, purché i tubi non siano così sottili da far agire la capillarità."),
    f("Che cosa succede con due liquidi diversi che non si mescolano?", "Le altezze, misurate dal livello di separazione, sono inversamente proporzionali alle densità."),
    f("Dove si usano i vasi comunicanti?", "Negli acquedotti con serbatoio in alto, nei sifoni degli scarichi, nei tubi di livello e nelle livelle ad acqua."),
]

assert 100 * 40 == 4000 and R(4000, 100 + 300) == 10

assert [R(40000, d) for d in (500, 800, 1000, 1250, 2000)] == [80, 50, 40, 32, 20]

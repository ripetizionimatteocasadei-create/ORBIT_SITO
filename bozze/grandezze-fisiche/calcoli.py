from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
d = lambda k: sp.Integer(10) ** k
cm, dm, mm, km = d(-2), d(-1), d(-3), d(3)   # in metri

# lunghezze
assert R(3, 2) == 15 * dm == 150 * cm
# metro: definizione tramite la velocità della luce
assert 299792458 * R(1, 299792458) == 1
# prefissi
assert 3 * km == 3000 and 8 * mm == R(8, 1000) and km / mm == d(6)
# aree, volumi, litro
assert cm**2 == d(-4) and 1 / cm**2 == 10000 and dm**3 == d(-3) and 1 / dm**3 == 1000
# tempo
assert R(5, 2) * 3600 == 9000 and R(5, 2) * 60 == 2 * 60 + 30
# somme e prodotti
assert 2 + 30 * cm == R(23, 10) and 4 * 10 == 40
# esempio: vasca 80 x 50 x 30 cm
assert [80 * cm / dm, 50 * cm / dm, 30 * cm / dm] == [8, 5, 3] and 8 * 5 * 3 == 120 and 120 * dm**3 == R(12, 100) and R(12, 100) * 1000 == 120 and 80 * 50 * 30 == 120000
# prova tu
assert R(45, 10) * km == R(45, 10) * d(3) and 20 * cm * 30 * cm == R(6, 100) and 3 * km + 250 == 3250
# errori
assert 600 * cm**2 == R(6, 100) and R(3, 2) * 60 == 90 and 3 * km + 200 == 3200
# problema nuovo
assert 24 * 3600 == 86400 and R(86400, 20) == 4320 and R(4320, 1000) == R(432, 100)

st = node_js("misure.js", "{f: M.siFigura(M.prefisso(2,'m')), l: M.siLettura(M.prefisso(2,'m')), v: M.prefisso(2,'m')}")
assert st["v"]["simbolo"] == "km" and st["v"]["valore"] == "1000"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Qual è la differenza tra grandezze fondamentali e derivate?",
     "Le fondamentali (o base) sono sette e hanno un campione proprio. Le derivate si ottengono da quelle base con moltiplicazioni e divisioni, come l'area o la velocità.",
     "Le fondamentali (o base) sono sette e hanno un campione proprio. Le derivate si ottengono da quelle base con moltiplicazioni e divisioni, come l'area o la velocità."),
    ("Il litro è un'unità del Sistema Internazionale?",
     "Non è un'unità del SI, ma è accettato nell'uso insieme a esse. Un litro è un decimetro cubo.",
     "Non è un'unità del SI, ma è accettato nell'uso insieme a esse. Un litro è un decimetro cubo."),
    ("Perché il chilogrammo ha un prefisso pur essendo un'unità base?",
     "Per ragioni storiche. I prefissi si attaccano comunque al grammo: si scrive milligrammo, non microchilogrammo.",
     "Per ragioni storiche. I prefissi si attaccano comunque al grammo: si scrive milligrammo, non microchilogrammo."),
    ("In che unità si misura la temperatura nel SI?",
     "In kelvin. I gradi Celsius si usano molto; la temperatura in kelvin si ottiene aggiungendo 273,15 a quella in gradi Celsius.",
     "In kelvin. I gradi Celsius si usano molto; la temperatura in kelvin si ottiene aggiungendo 273,15 a quella in gradi Celsius."),
]

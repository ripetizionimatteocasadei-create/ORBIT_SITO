from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer

assert [I(2)**k for k in (3, 2, 1, 0, -1, -2, -3)] == [8, 4, 2, 1, R(1, 2), R(1, 4), R(1, 8)]
assert I(2)**2 / I(2)**5 == R(1, 8) and I(5)**-2 == R(1, 25) and R(2, 3)**-2 == R(9, 4) and R(1, 4)**-1 == 4 and I(-2)**-3 == R(-1, 8) and I(-3)**-2 == R(1, 9)
# esempio: 2^-3 · 2^5 : 2^-1 e (3/2)^-2
assert I(2)**-3 * I(2)**5 / I(2)**-1 == 8 and R(3, 2)**-2 == R(4, 9) and 8 * R(4, 9) == R(32, 9)
# potenze di 10
assert I(10)**-3 == R(1, 1000) and 4 * I(10)**-3 == R(4, 1000)
# prova tu
assert I(5)**-2 == R(1, 25) and R(2, 3)**-3 == R(27, 8) and I(3)**-2 * I(3)**5 == 27
# errori
assert I(2)**-3 + I(2)**-3 == R(1, 4) and (I(2) + 3)**-1 == R(1, 5) and I(2)**-1 + I(3)**-1 == R(5, 6)
# problema nuovo: x tale che 2^x · 4^3 = 8
assert [x for x in range(-10, 11) if I(2)**x * I(4)**3 == 8] == [-3]

# sezione aggiunta
assert I(3)**4 * I(3)**-6 == R(1, 9) and I(5)**-1 / I(5)**-3 == 25 and (I(2)**-2)**3 == R(1, 64) and (I(2)**-2)**-3 == 64
assert I(2)**-3 * I(5)**-3 == R(1, 1000) and 1 / I(2)**-3 == 8 and 7 * I(10)**-5 == R(7, 100000) and 3 * I(10)**-4 > 8 * I(10)**-6 and 2 * I(10)**-3 * 4 * I(10)**-2 == 8 * I(10)**-5

assert I(4)**-1 + R(1, 3)**-2 - I(2)**-2 == 9

st = node_js("frazioni.js", "{f: M.pnFigura(2,-2), l: M.pnLettura(2,-2), v: M.potenza(2,-2)}")
assert st["v"] == [1, 4]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Un esponente negativo rende negativo il risultato?",
     "No. Indica il reciproco. Il segno del risultato dipende dal segno della base e dal fatto che l'esponente sia pari o dispari.",
     "No. Indica il reciproco. Il segno del risultato dipende dal segno della base e dal fatto che l'esponente sia pari o dispari."),
    ("Quanto fa 0 con esponente negativo?",
     "Non ha significato: servirebbe il reciproco di 0, cioè dividere per 0.",
     "Non ha significato: servirebbe il reciproco di 0, cioè dividere per 0."),
    ("Le proprietà delle potenze restano valide?",
     "Sì, tutte, con basi diverse da zero. L'esponente negativo è stato definito proprio perché restassero vere.",
     "Sì, tutte, con basi diverse da zero. L'esponente negativo è stato definito proprio perché restassero vere."),
    ("A che cosa servono le potenze di 10 con esponente negativo?",
     "A scrivere in modo breve i numeri molto piccoli, per esempio nelle misure di scienze: è la base della notazione scientifica.",
     "A scrivere in modo breve i numeri molto piccoli, per esempio nelle misure di scienze: è la base della notazione scientifica."),
]

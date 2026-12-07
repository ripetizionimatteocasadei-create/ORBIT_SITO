from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer


def lista(k, v):
    RAW(k, ",\\ ".join(str(x) for x in v), ", ".join(str(x) for x in v))


# aggancio: due luci, 6 e 8 secondi
assert sp.ilcm(6, 8) == 24 and sp.igcd(6, 8) == 2
P("A_M", I(24)); P("A_P", I(6 * 8)); P("A_K6", I(24 // 6)); P("A_K8", I(24 // 8))
lista("A_L6", range(6, 31, 6)); lista("A_L8", range(8, 33, 8))

# definizioni
lista("D_DIV", sp.divisors(24)); lista("D_MUL", [7 * k for k in range(0, 6)])
assert sp.isprime(13) and sp.divisors(13) == [1, 13]

# esempio svolto: 48 e 180
a, b = 48, 180
g, m = int(sp.igcd(a, b)), int(sp.ilcm(a, b))
assert (g, m) == (12, 720)
lista("E_DIV", sp.divisors(a))
no = [d for d in sp.divisors(a) if d > g]
assert all(b % d for d in no)
lista("E_NO", reversed(no))
lista("E_MUL", range(b, m + 1, b))
P("E_G", I(g)); P("E_M", I(m)); P("E_QA", I(a // g)); P("E_QB", I(b // g)); P("E_KA", I(m // a)); P("E_KB", I(m // b))
P("E_PROD", I(a * b)); assert g * m == a * b
P("E_R1", I(b % 48)); P("E_R2", I(2 * b % 48)); P("E_R3", I(3 * b % 48))

# prova tu (statica)
assert sp.igcd(36, 60) == 12 and sp.ilcm(12, 18) == 36 and sp.igcd(42, 70) == 14
P("P1_R", I(12)); P("P1_A", I(36 // 12)); P("P1_B", I(60 // 12))
P("P2_R", I(36)); P("P2_A", I(36 // 12)); P("P2_B", I(36 // 18))
P("P3_R", I(14)); P("P3_A", I(42 // 14)); P("P3_B", I(70 // 14))

# errori
assert sp.ilcm(4, 6) == 12 and 4 * 6 == 24 and sp.igcd(24, 36) == 12 and sp.igcd(9, 14) == 1 and sp.ilcm(9, 14) == 126
P("ER_M", I(12)); P("ER_P", I(24)); P("ER_G", I(12)); P("ER_C", I(126))

# problema nuovo: tra 100 e 150, a gruppi di 4, 5, 6 ne avanzano 3
m3 = sp.ilcm(4, 5, 6)
sol = [n for n in range(100, 151) if n % 4 == n % 5 == n % 6 == 3]
assert m3 == 60 and sol == [123]
P("N_M", m3); P("N_R", I(123)); P("N_120", I(120)); lista("N_MUL", [60, 120, 180])
P("N_Q4", I(123 // 4)); P("N_Q5", I(123 // 5)); P("N_Q6", I(123 // 6))

# FAQ
assert sp.igcd(12, 18, 30) == 6 and sp.ilcm(12, 18, 30) == 180

# widget: versione statica (12 e 18, divisori)
st = node_js("multipli.js", "{f: M.figuraHtml(M.calcola(12,18),'mcd'), l: M.letturaHtml(M.calcola(12,18),'mcd'), g: M.calcola(12,18).mcd}")
assert st["g"] == sp.igcd(12, 18)
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Qual è la differenza tra MCD e mcm?",
     "Il MCD è il più grande tra i divisori comuni, quindi non supera il più piccolo dei due numeri. Il mcm è il più piccolo tra i multipli comuni (escluso lo $0$), quindi è almeno grande quanto il maggiore.",
     "Il MCD è il più grande tra i divisori comuni, quindi non supera il più piccolo dei due numeri. Il mcm è il più piccolo tra i multipli comuni (escluso lo 0), quindi è almeno grande quanto il maggiore."),
    ("Come si calcolano MCD e mcm di tre numeri?",
     "Con la stessa idea: cerchi il più grande divisore di tutti e tre, o il più piccolo multiplo di tutti e tre. Per $12$, $18$ e $30$ il MCD è $6$ e il mcm è $180$.",
     "Con la stessa idea: cerchi il più grande divisore di tutti e tre, o il più piccolo multiplo di tutti e tre. Per 12, 18 e 30 il MCD è 6 e il mcm è 180."),
    ("Che cosa vuol dire che due numeri sono primi tra loro?",
     "Che l'unico divisore comune è $1$, quindi il MCD vale $1$. Non serve che siano numeri primi: $9$ e $14$ non lo sono, ma sono primi tra loro, e il loro mcm è il prodotto $126$.",
     "Che l'unico divisore comune è 1, quindi il MCD vale 1. Non serve che siano numeri primi: 9 e 14 non lo sono, ma sono primi tra loro, e il loro mcm è il prodotto 126."),
    ("Lo zero è un multiplo di tutti i numeri?",
     "Sì: $0=n\\cdot 0$ per ogni $n$. Proprio per questo nel minimo comune multiplo si cerca il più piccolo multiplo comune diverso da $0$, altrimenti la risposta sarebbe sempre $0$.",
     "Sì: 0 = n · 0 per ogni n. Proprio per questo nel minimo comune multiplo si cerca il più piccolo multiplo comune diverso da 0, altrimenti la risposta sarebbe sempre 0."),
]

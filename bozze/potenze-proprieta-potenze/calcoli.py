from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer

# aggancio: foglio piegato. 3 pieghe -> 2^3 strati, altre 4 pieghe -> 2^3 · 2^4
assert I(2)**3 == 8 and I(2)**4 == 16 and I(2)**3 * I(2)**4 == I(2)**7 == 128
P("A_3", I(2)**3); P("A_4", I(2)**4); P("A_7", I(2)**7)
assert I(2)**10 == 1024
P("A_10", I(2)**10)

# definizione e segno
P("D_34", I(3)**4)
P("S_P", I(-2)**4); P("S_D", I(-2)**3); P("S_M", -I(2)**4)
assert I(-2)**4 == 16 and I(-2)**3 == -8 and -I(2)**4 == -16

# esponente zero: a^3 : a^3
assert sp.Symbol("a", nonzero=True)**3 / sp.Symbol("a", nonzero=True)**3 == 1
P("Z_5", I(5)**0)

# esempio svolto: 3^5 · 3^4 : (3^2)^3
num = I(3)**5 * I(3)**4; den = (I(3)**2)**3
assert num / den == I(3)**3 == 27
P("E_NUM", num); P("E_DEN", den); P("E_R", num / den)
P("E_35", I(3)**5); P("E_34", I(3)**4); P("E_9", I(3)**2)
# secondo esempio: 2^5 · 5^5 = 10^5
assert I(2)**5 * I(5)**5 == I(10)**5 == 100000
P("E2_R", I(10)**5); P("E2_A", I(2)**5); P("E2_B", I(5)**5)

# prova tu (statica)
p1 = I(2)**5 * I(2)**3 / I(2)**4; assert p1 == I(2)**4 == 16
P("P1_R", p1)
p2 = (I(3)**2)**3 / I(3)**4; assert p2 == I(3)**2 == 9
P("P2_R", p2)
p3 = I(5)**3 * I(2)**3; assert p3 == I(10)**3 == 1000
P("P3_R", p3)

# errori
assert I(2)**12 == 4096 and I(2)**7 == 128
P("ER1_G", I(2)**7); P("ER1_S", I(2)**12)
assert I(2)**3 * I(3)**2 == 72 and I(6)**5 == 7776
P("ER3_G", I(2)**3 * I(3)**2); P("ER3_S", I(6)**5)
assert (I(2) + 3)**2 == 25 and I(2)**2 + I(3)**2 == 13
P("ER4_G", (I(2) + 3)**2); P("ER4_S", I(2)**2 + I(3)**2)
P("ER5", I(7)**0)

# problema nuovo: quanti zeri ha 25^4 · 4^5?
N = I(25)**4 * I(4)**5
assert N == I(5)**8 * I(2)**10 == I(4) * I(10)**8 == 400000000
assert str(N).rstrip("0") == "4" and len(str(N)) - 1 == 8
P("N_R", N); P("N_Z", I(8))
# controllo grossolano: 25^4 = 390625, 4^5 = 1024
P("N_A", I(25)**4); P("N_B", I(4)**5)

# FAQ: a^m + a^n
assert I(2)**3 + I(2)**3 == 2 * I(2)**3 == I(2)**4 == 16 and I(2)**3 + I(2)**4 == 24 != I(2)**7
assert I(-1)**7 == -1 and I(-1)**10 == 1

# widget: versione statica (prodotto 2^3 · 2^4), generata da potenze.js
st = node_js("potenze.js", "{f: M.figuraHtml(M.proprieta(2,3,4,'prodotto')), l: M.letturaHtml(M.proprieta(2,3,4,'prodotto')), k: M.proprieta(2,3,4,'prodotto').k, v: M.proprieta(2,3,4,'prodotto').valore}")
assert st["k"] == 7 and st["v"] == txt(I(2)**7)
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Perché una potenza con esponente zero vale 1?",
     "Guarda $a^3:a^3$. Con la regola del quoziente fa $a^{3-3}=a^0$; ma un numero diviso per se stesso fa $1$. Perché le due strade diano lo stesso risultato, si pone $a^0=1$, per ogni base $a$ diversa da $0$.",
     "Guarda a³ : a³. Con la regola del quoziente fa a^(3−3) = a⁰; ma un numero diviso per se stesso fa 1. Perché le due strade diano lo stesso risultato, si pone a⁰ = 1, per ogni base a diversa da 0."),
    ("Quanto fa 0 elevato a 0?",
     "A scuola si dice che $0^0$ non ha significato: la regola $a^0=1$ vale solo per $a\\neq 0$, e d'altra parte $0^n=0$ per ogni $n\\geq 1$. Le due regole danno risposte diverse, quindi $0^0$ resta senza valore.",
     "A scuola si dice che 0⁰ non ha significato: la regola a⁰ = 1 vale solo per a ≠ 0, e d'altra parte 0ⁿ = 0 per ogni n ≥ 1. Le due regole danno risposte diverse, quindi 0⁰ resta senza valore."),
    ("Come si calcolano le potenze di −1?",
     "Guarda l'esponente: se è pari il risultato è $1$, se è dispari è $-1$. Per esempio $(-1)^{10}=1$ e $(-1)^7=-1$. Vale lo stesso per ogni base negativa: esponente pari dà un risultato positivo, dispari un risultato negativo.",
     "Guarda l'esponente: se è pari il risultato è 1, se è dispari è −1. Per esempio (−1)¹⁰ = 1 e (−1)⁷ = −1. Vale lo stesso per ogni base negativa: esponente pari dà un risultato positivo, dispari un risultato negativo."),
    ("C'è una proprietà per la somma di due potenze?",
     "No: $a^m+a^n$ non si semplifica in una sola potenza, per esempio $2^3+2^4=24$, mentre $2^7=128$. Solo se le potenze sono uguali puoi raccogliere: $2^3+2^3=2\\cdot 2^3=2^4$.",
     "No: aᵐ + aⁿ non si semplifica in una sola potenza, per esempio 2³ + 2⁴ = 24, mentre 2⁷ = 128. Solo se le potenze sono uguali puoi raccogliere: 2³ + 2³ = 2 · 2³ = 2⁴."),
]

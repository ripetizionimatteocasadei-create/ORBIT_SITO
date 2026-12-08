from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer
F = sp.factorint

assert F(60) == {2: 2, 3: 1, 5: 1} and 6 * 10 == 4 * 15 == 2 * 30 == 60
primi = list(sp.primerange(2, 50))
RAW("D_PRIMI", ",\\ ".join(map(str, primi)), ", ".join(map(str, primi)))
assert not sp.isprime(1) and F(91) == {7: 1, 13: 1}

# esempio svolto
assert F(360) == {2: 3, 3: 2, 5: 1}
P("E_C", I(8 * 9 * 5)); assert 8 * 9 * 5 == 360
assert F(84) == {2: 2, 3: 1, 7: 1} and sp.igcd(360, 84) == 12 and sp.ilcm(360, 84) == 2520
P("E_G", I(12)); P("E_M", I(2520))
assert sp.isprime(97) and 7**2 < 97 < 11**2

assert 360 % 18 == 0 and 360 % 16 != 0 and 360 % 14 != 0

# prova tu (statica)
assert F(180) == {2: 2, 3: 2, 5: 1}
assert F(72) == {2: 3, 3: 2} and F(120) == {2: 3, 3: 1, 5: 1} and sp.igcd(72, 120) == 24 and sp.ilcm(72, 120) == 360
P("P2_G", I(24)); P("P2_M", I(360))
assert F(90) == {2: 1, 3: 2, 5: 1} and 90 * 10 == 30**2
P("P3_Q", I(900))

# errori, problema nuovo
assert F(48) == {2: 4, 3: 1} and not any(sp.isprime(n) for n in (51, 57, 91))
f10 = sp.factorial(10)
assert F(f10) == {2: 8, 3: 4, 5: 2, 7: 1} and f10 == 3628800
P("N_F", f10); P("N_Z", I(2))

st = node_js("fattori.js", "{f: M.figuraHtml(M.scomponi(60),'colonna'), l: M.letturaHtml(M.scomponi(60)), t: M.scomponi(60).testo}")
assert st["t"] == "2² · 3 · 5"
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Perché 1 non è un numero primo?",
     "Un numero primo ha esattamente due divisori diversi, $1$ e se stesso; $1$ ne ha uno solo. E se fosse primo, la scomposizione non sarebbe più unica: potresti aggiungere tutti i fattori $1$ che vuoi.",
     "Un numero primo ha esattamente due divisori diversi, 1 e se stesso; 1 ne ha uno solo. E se fosse primo, la scomposizione non sarebbe più unica: potresti aggiungere tutti i fattori 1 che vuoi."),
    ("Quando posso smettere di cercare un divisore?",
     "Quando il quadrato del primo che stai provando supera il numero. Per $97$ bastano $2$, $3$, $5$ e $7$, perché $11^2=121$ è più grande di $97$: nessuno lo divide, quindi $97$ è primo.",
     "Quando il quadrato del primo che stai provando supera il numero. Per 97 bastano 2, 3, 5 e 7, perché 11² = 121 è più grande di 97: nessuno lo divide, quindi 97 è primo."),
    ("L'ordine delle divisioni cambia il risultato?",
     "No. Puoi cominciare da fattori diversi, ma alla fine trovi gli stessi primi con gli stessi esponenti. Cambia solo la strada: lo garantisce il teorema fondamentale dell'aritmetica.",
     "No. Puoi cominciare da fattori diversi, ma alla fine trovi gli stessi primi con gli stessi esponenti. Cambia solo la strada: lo garantisce il teorema fondamentale dell'aritmetica."),
    ("I numeri primi finiscono?",
     "No, sono infiniti: lo dimostrò già Euclide. Diventano però più radi man mano che i numeri crescono.",
     "No, sono infiniti: lo dimostrò già Euclide. Diventano però più radi man mano che i numeri crescono."),
]

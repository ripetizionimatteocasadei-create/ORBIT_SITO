from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer

assert 8 - 2 * 3 == 2 and (8 - 2) * 3 == 18
P("A_G", I(2)); P("A_S", I(18))
assert I(24) / -6 * 2 == -8 and I(24) / (-6 * 2) == -2
P("O_G", I(-8)); P("O_S", I(-2))

# esempio svolto
v = (20 - sp.Rational(3 * (4 - 6)**2 - 2, 5)) * -3
assert v == -54 and 3 * 4 - 2 == 10
P("E_R", v)

# secondo esempio
assert (-2)**3 == -8 and 4 * (-3)**2 == 36 and 10 // -5 == -2 and -8 + 36 - (-2) == 30

# ripasso segni
assert 12 * 3 == (-12) * (-3) == 36 and 12 * (-3) == -36 and -12 // 3 == -4 and 12 + (-3) == 12 - (+3) == 9 and 12 - (-3) == 15 and -12 - 3 == -15

assert -(3 - 7) == -3 + 7
# prova tu (statica)
assert 7 - 3 * (2 - 8) == 25
P("P1_R", I(25))
assert (-5)**2 - 3**2 * 2 + 12 // -4 == 4
P("P2_R", I(4))
assert (14 - (3 - 7) * 4) == 30 and 30 // -5 == -6
P("P3_R", I(-6))

# errori
assert -3**2 == -9 and (-3)**2 == 9 and 5 - (3 - 7) == 9 and 5 - 3 - 7 == -5 and 2 + 3 * (-4) == -10 and (2 + 3) * -4 == -20
P("ER3_G", I(9)); P("ER3_S", I(-5)); P("ER1_G", I(-10)); P("ER1_S", I(-20))

# problema nuovo
assert 2 * 3 - 8 // 2 + 2 == 4 and 2 * (3 - 8 // 2) + 2 == 0
P("N_B", I(4))

st = node_js("espressioni.js", "(function(){var r=M.risolvi(M.ESEMPI.tonde); return {f: M.figuraHtml(r, r.passi.length-1), l: M.letturaHtml(r, r.passi.length-1), v: r.valore};})()")
assert st["v"] == 12 - 3 * (2 - 5) == 21
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Viene prima la moltiplicazione o la divisione?",
     "Nessuna delle due: hanno la stessa precedenza e si eseguono nell'ordine in cui compaiono, da sinistra a destra. Lo stesso vale per addizione e sottrazione.",
     "Nessuna delle due: hanno la stessa precedenza e si eseguono nell'ordine in cui compaiono, da sinistra a destra. Lo stesso vale per addizione e sottrazione."),
    ("Si possono usare solo parentesi tonde?",
     "Sì, il significato non cambia: tonde, quadre e graffe servono a distinguere a colpo d'occhio i livelli. Conta quale coppia è dentro l'altra.",
     "Sì, il significato non cambia: tonde, quadre e graffe servono a distinguere a colpo d'occhio i livelli. Conta quale coppia è dentro l'altra."),
    ("Quando posso togliere una parentesi?",
     "Quando dentro è rimasto un solo numero. Se è negativo e prima c'è un'operazione, la parentesi serve ancora, oppure applichi la regola dei segni.",
     "Quando dentro è rimasto un solo numero. Se è negativo e prima c'è un'operazione, la parentesi serve ancora, oppure applichi la regola dei segni."),
    ("Posso fare più calcoli nello stesso passaggio?",
     "Sì, se sono indipendenti, per esempio due prodotti separati da un più. Non unire invece due operazioni in cui la seconda ha bisogno del risultato della prima: è lì che si perdono i segni.",
     "Sì, se sono indipendenti, per esempio due prodotti separati da un più. Non unire invece due operazioni in cui la seconda ha bisogno del risultato della prima: è lì che si perdono i segni."),
]

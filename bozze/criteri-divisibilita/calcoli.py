from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer
somma = lambda n: sum(int(c) for c in str(n))

# aggancio: 4731 caramelle in 3 sacchetti
assert 4731 % 3 == 0 and somma(4731) == 15
P("A_S", I(somma(4731))); P("A_Q", I(4731 // 3))
P("A_M", I(4 * 999 + 7 * 99 + 3 * 9)); assert 4 * 999 + 7 * 99 + 3 * 9 + 15 == 4731

# esempio svolto: 3570
n = 3570
assert [d for d in (2, 3, 4, 5, 6, 9, 10, 11) if n % d == 0] == [2, 3, 5, 6, 10]
assert somma(n) == 15 and n % 100 == 70 and 0 - 7 + 5 - 3 == -5
P("E_S", I(15)); P("E_ALT", I(-5)); P("E_Q2", I(n // 2)); P("E_Q3", I(n // 3)); P("E_Q5", I(n // 5)); P("E_Q6", I(n // 6)); P("E_Q10", I(n // 10))
P("E_R4", I(n % 4)); P("E_R9", I(n % 9))

# prova tu (statica)
assert [d for d in (2, 3, 4, 5, 9) if 4725 % d == 0] == [3, 5, 9]
P("P1_S", I(somma(4725)))
buone = [c for c in range(10) if int(f"47{c}2") % 9 == 0]
assert buone == [5] and somma(4752) == 18
P("P2_C", I(5)); P("P2_S", I(18))
assert 2728 % 11 == 0 and 8 - 2 + 7 - 2 == 11
P("P3_A", I(11)); P("P3_Q", I(2728 // 11))

# errori
assert 13 % 3 != 0 and 24 % 8 == 0 and 18 % 9 == 0 and 12 % 4 == 0 and 12 % 8 != 0 and 36 % 6 == 0 and 14 % 4 != 0
assert 12 % 2 == 0 and 12 % 4 == 0 and 12 % 8 != 0
P("ER2_R", I(1014 % 4)); assert 1014 % 4 == 2 and somma(1014) == 6

# problema nuovo: 5a3b divisibile per 45
sol = [(a, b) for a in range(10) for b in range(10) if int(f"5{a}3{b}") % 45 == 0]
assert sol == [(1, 0), (5, 5)], sol
assert somma(5130) == 9 and somma(5535) == 18
P("N_A", I(5130)); P("N_B", I(5535)); P("N_QA", I(5130 // 45)); P("N_QB", I(5535 // 45))

# FAQ
assert 1001 % 7 == 0 and 7920 % 8 == 0 and 920 % 8 == 0

# widget: versione statica (4731 e divisore 3), generata da divisibilita.js
st = node_js("divisibilita.js", "{f: M.figuraHtml(M.controlla(4731,3)), l: M.letturaHtml(M.controlla(4731,3)), ok: M.controlla(4731,3).divisibile}")
assert st["ok"] is True
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Esiste un criterio di divisibilità per 7?",
     "Esiste, ma è meno comodo degli altri: nella pratica si fa prima a eseguire la divisione. Per questo a scuola di solito non viene richiesto.",
     "Esiste, ma è meno comodo degli altri: nella pratica si fa prima a eseguire la divisione. Per questo a scuola di solito non viene richiesto."),
    ("Come si controlla la divisibilità per 8?",
     "Guarda le ultime tre cifre: il numero è divisibile per $8$ se lo è il numero che formano. Il motivo è che $1000$ è multiplo di $8$. Per esempio $7920$ lo è, perché lo è $920$.",
     "Guarda le ultime tre cifre: il numero è divisibile per 8 se lo è il numero che formano. Il motivo è che 1000 è multiplo di 8. Per esempio 7920 lo è, perché lo è 920."),
    ("Un numero divisibile per 2 e per 4 è divisibile per 8?",
     "No: $12$ è divisibile per $2$ e per $4$ ma non per $8$. Si possono unire due criteri solo quando i divisori sono primi tra loro, come $2$ e $3$ per il $6$, oppure $5$ e $9$ per il $45$.",
     "No: 12 è divisibile per 2 e per 4 ma non per 8. Si possono unire due criteri solo quando i divisori sono primi tra loro, come 2 e 3 per il 6, oppure 5 e 9 per il 45."),
    ("Se un criterio dice no, qual è il resto?",
     "Con $3$ e $9$ la somma delle cifre dà lo stesso resto del numero: $3570$ ha somma $15$, e infatti diviso per $9$ dà resto $6$, come $15$.",
     "Con 3 e 9 la somma delle cifre dà lo stesso resto del numero: 3570 ha somma 15, e infatti diviso per 9 dà resto 6, come 15."),
]

from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

assert R(3, 8) == R(375, 1000) and R(1, 3) * 3 == 1 and R(5, 6) == R(8, 10) + R(3, 90)
assert R(375, 1000) == R(3, 8) and R(12, 10) == R(6, 5)
# periodici semplici
assert R(7, 9) == R(7, 9) and R(27, 99) == R(3, 11) and R(23 - 2, 9) == R(7, 3)
# misto 1,2(36)
assert R(1236 - 12, 990) == R(68, 55) and 1224 == 1236 - 12
assert R(68, 55) == R(12, 10) + R(36, 990)
# dimostrazione x = 0,(27)
x = R(27, 99); assert 100 * x - x == 27
y = R(1236 - 12, 990); assert 1000 * y - 10 * y == 1224
# prova tu
assert R(21, 9) == R(7, 3) and R(16 - 1, 90) == R(1, 6)
# errori, problema
assert R(9, 9) == 1 and R(3, 9) + R(6, 9) == 1 and R(1, 7) == R(142857, 999999) and 100 % 6 == 4
assert "142857"[(100 - 1) % 6] == "8"

# sezione aggiunta
assert R(1, 11) == R(9, 99) and len(set(pow(10, k, 7) for k in range(6))) == 6

# sezione aggiunta
assert R(6, 9) == R(2, 3) and R(2, 3) * 9 == 6 and R(66, 100) * 9 == R(594, 100)

st = node_js("frazioni.js", "{f: M.dcFigura(M.decimale(5,6),'divisione'), l: M.dcLettura(M.decimale(5,6)), g: M.generatrice(M.decimale(5,6))}")
assert R(st["g"]["num"], st["g"]["den"]) == R(5, 6)
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Perché le cifre a un certo punto si ripetono?",
     "Nella divisione per un numero d i resti possibili sono solo quelli minori di d. Se il resto non diventa zero, prima o poi ne torna uno già visto, e da lì le cifre ricominciano.",
     "Nella divisione per un numero d i resti possibili sono solo quelli minori di d. Se il resto non diventa zero, prima o poi ne torna uno già visto, e da lì le cifre ricominciano."),
    ("Quanto fa 0 virgola 9 periodico?",
     "Fa esattamente 1: la regola dà 9/9. Non è un'approssimazione, sono due scritture dello stesso numero.",
     "Fa esattamente 1: la regola dà 9/9. Non è un'approssimazione, sono due scritture dello stesso numero."),
    ("Esistono decimali che non sono né limitati né periodici?",
     "Sì, per esempio la radice quadrata di 2 o pi greco. Non si possono scrivere come frazione e si chiamano numeri irrazionali.",
     "Sì, per esempio la radice quadrata di 2 o pi greco. Non si possono scrivere come frazione e si chiamano numeri irrazionali."),
    ("Posso fare i conti con i periodici troncati?",
     "Meglio di no: troncando si introduce un errore. Si passa alla frazione generatrice, si calcola e solo alla fine, se serve, si torna al decimale.",
     "Meglio di no: troncando si introduce un errore. Si passa alla frazione generatrice, si calcola e solo alla fine, se serve, si torna al decimale."),
]

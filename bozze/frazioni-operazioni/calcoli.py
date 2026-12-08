from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw

# aggancio: 1/2 + 1/3
assert R(1, 2) + R(1, 3) == R(5, 6) and R(2, 5) != R(5, 6)
# equivalenti e semplificazione
assert R(2, 4) == R(3, 6) == R(1, 2) and R(36, 48) == R(3, 4)
# regole
assert R(3, 4) + R(1, 6) == R(11, 12) and R(3, 4) - R(1, 6) == R(7, 12)
assert R(2, 3) * R(4, 5) == R(8, 15) and R(3, 4) / R(1, 8) == 6
assert R(4, 9) * R(3, 8) == R(1, 6)
# esempio: (5/6 - 1/4) : 7/3 + 1/2
assert R(5, 6) - R(1, 4) == R(7, 12) and R(7, 12) / R(7, 3) == R(1, 4) and R(1, 4) + R(1, 2) == R(3, 4)
# prova tu
assert R(2, 3) + R(1, 4) == R(11, 12) and R(5, 6) / R(10, 9) == R(3, 4) and 120 * R(1, 3) == 40 and 80 * R(1, 4) == 20 and 80 - 20 == 60
# errori
assert R(1, 4) + R(2, 4) == R(3, 4) and 3 * R(2, 5) == R(6, 5) and R(2, 3) / R(4, 5) == R(5, 6)
# problema nuovo: 1/2 + 1/4 + 1/8 + 1/16
s = R(1, 2) + R(1, 4) + R(1, 8) + R(1, 16)
assert s == R(15, 16) and 1 - s == R(1, 16)

# sezione aggiunta
assert 2 - R(3, 5) == R(7, 5) == 1 + R(2, 5) and R(-2, 3) == -R(2, 3) == R(2, -3)

# sezione aggiunta
assert R(3, 5) / R(9, 10) * R(3, 4) == R(1, 2)

st = node_js("frazioni.js", "{f: M.opFigura(M.opera(1,2,1,3,'+')), l: M.opLettura(M.opera(1,2,1,3,'+')), r: M.opera(1,2,1,3,'+').ris}")
assert st["r"] == [5, 6]
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])

FAQ = [
    ("Perché per sommare serve il denominatore comune e per moltiplicare no?",
     "Sommare vuol dire contare pezzi: si può fare solo se i pezzi sono della stessa grandezza. Moltiplicare vuol dire prendere una parte di una parte, e il taglio successivo crea da sé i pezzi nuovi.",
     "Sommare vuol dire contare pezzi: si può fare solo se i pezzi sono della stessa grandezza. Moltiplicare vuol dire prendere una parte di una parte, e il taglio successivo crea da sé i pezzi nuovi."),
    ("Devo usare per forza il minimo comune multiplo?",
     "No, va bene qualunque multiplo comune, anche il prodotto dei denominatori. Con il minimo i numeri restano più piccoli e c'è meno da semplificare alla fine.",
     "No, va bene qualunque multiplo comune, anche il prodotto dei denominatori. Con il minimo i numeri restano più piccoli e c'è meno da semplificare alla fine."),
    ("Perché il denominatore non può essere zero?",
     "Il denominatore dice in quante parti uguali si divide l'intero: dividere in zero parti non ha significato. Il numeratore invece può essere zero, e la frazione vale zero.",
     "Il denominatore dice in quante parti uguali si divide l'intero: dividere in zero parti non ha significato. Il numeratore invece può essere zero, e la frazione vale zero."),
    ("Che cos'è un numero razionale?",
     "È un numero che si può scrivere come frazione di due interi con denominatore diverso da zero. Frazioni equivalenti rappresentano lo stesso numero razionale.",
     "È un numero che si può scrivere come frazione di due interi con denominatore diverso da zero. Frazioni equivalenti rappresentano lo stesso numero razionale."),
]

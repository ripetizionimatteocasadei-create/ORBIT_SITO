from comuni import *
from sympy import isprime

DATI = Dati()
P, RAW = DATI.put, DATI.raw

A = [2, 4, 6, 8, 9]
assert not all(x % 2 == 0 for x in A) and any(x % 2 == 0 for x in A) and [x for x in A if x % 2] == [9]
# esempio svolto
B = [3, 5, 7, 11, 13]
assert all(isprime(x) for x in B) and not any(x % 2 == 0 for x in B) and all(x % 2 for x in B)
# il quadrato non è sempre maggiore del numero
assert 0 ** 2 == 0 and 1 ** 2 == 1 and all(n * n >= n for n in range(200)) and all(n * n > n for n in range(2, 200))
# ordine dei quantificatori
assert all(any(y > x for y in range(x, x + 2)) for x in range(100))
# n^2 + n + 41: primo fino a 39, non a 40
assert all(isprime(n * n + n + 41) for n in range(40)) and 40 * 40 + 40 + 41 == 41 ** 2 == 1681

st = node_js("logica.js", "{f: M.qnFigura(M.quantificatore(2,2,'ogni')), l: M.qnLettura(M.quantificatore(2,2,'ogni'))}")
RAW("W_FIG", "", st["f"])
RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Quali sono i due quantificatori?", "Il quantificatore universale, che si legge «per ogni», e il quantificatore esistenziale, che si legge «esiste almeno un»."),
    f("Qual è la negazione di «tutti»?", "È «almeno uno non». La negazione di «tutti sono presenti» è «almeno uno non è presente», non «nessuno è presente»."),
    f("Qual è la negazione di «nessuno»?", "È «almeno uno». La negazione di «nessuno ha risposto» è «almeno uno ha risposto»."),
    f("Che cos'è un controesempio?", "È un caso particolare che non rispetta la proprietà. Ne basta uno solo per dimostrare che una frase con «per ogni» è falsa."),
]

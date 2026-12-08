from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
pc = lambda p, n: R(p, 100) * n

assert pc(30, 80) == 24 and pc(20, 150) == 30 and pc(10, 340) == 34 and pc(5, 340) == 17 and pc(15, 340) == 51 and pc(1, 340) == R(34, 10)
assert pc(25, 48) == 12 and pc(50, 48) == 24 and pc(75, 48) == 36
assert R(18, 24) == R(75, 100)
assert 80 * R(7, 10) == 56 and 50 * R(112, 100) == 56
# sconti successivi, su e giù
assert 100 * R(8, 10) * R(9, 10) == 72 and 100 - 72 == 28 and 100 * R(12, 10) == 120 and 120 * R(8, 10) == 96
# scorporo IVA
assert 122 / R(122, 100) == 100 and 122 - pc(22, 122) == R(9516, 100)
# punti percentuali
assert 25 - 20 == 5 and R(5, 20) == R(25, 100)
# esempio
assert pc(30, 90) == 27 and 90 - 27 == 63 and pc(10, 63) == R(63, 10) and 63 - R(63, 10) == R(567, 10) and 90 - R(567, 10) == R(333, 10) and R(333, 900) == R(37, 100)
# prova tu, errori, problema
assert pc(25, 120) == 30 and R(18 * 100, 15) == 120 and pc(20, 60) == 12 and 63 / R(9, 10) == 70 and 63 * R(11, 10) == R(693, 10) and 60 * R(125, 100) == 75 and 75 * R(8, 10) == 60

st = node_js("proporzioni.js", "{f: M.pcFigura(M.percento(30,80,'parte')), l: M.pcLettura(M.percento(30,80,'parte')), r: M.percento(30,80,'parte')}")
assert st["r"]["parte"] == 24
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Una percentuale può superare cento?", "Sì. Significa che la parte è più grande della quantità presa come riferimento, per esempio un prezzo che è più del doppio di prima."),
    f("Due sconti si possono sommare?", "No. Il secondo si calcola sul prezzo già ridotto, quindi lo sconto complessivo è minore della somma dei due."),
    f("Che cosa sono i punti percentuali?", "Sono la differenza tra due percentuali. Passare dal venti al venticinque per cento è un aumento di cinque punti, che in proporzione vale un quarto in più."),
    f("Come calcolo una percentuale a mente?", "Parti dal dieci per cento, spostando la virgola di un posto, e costruisci le altre raddoppiando, dimezzando e sommando."),
]

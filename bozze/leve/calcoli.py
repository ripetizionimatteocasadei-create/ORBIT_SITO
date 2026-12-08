from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
g = R(98, 10)

# il masso: 600 N, bracci 20 e 100 cm
assert R(600 * 20, 100) == 120 and R(600, 120) == 5 and 120 * 100 == 600 * 20 == 12000
# carriola, pinzette, schiaccianoci, forbici
assert R(500 * 40, 120) == R(500, 3) and R(600 * 40, 120) == 200 and R(2 * 9, 3) == 6 and R(40 * 15, 3) == 200
# tabella braccio motore con R=600 br=20
assert [R(600 * 20, b) for b in (20, 40, 60, 120)] == [600, 300, 200, 100]
# avambraccio: 20 N a 32 cm, muscolo a 4 cm
assert R(20 * 32, 4) == 160 and R(160, 20) == 8
# guadagno e spostamento
assert 5 * 2 == 10
# esempio svolto: carriola 60 kg a 40 cm, manici a 140 cm
assert 60 * g == 588 and 588 * 40 == 23520 and R(23520, 140) == 168 and 588 - 168 == 420
# prova tu e problema
assert R(200 * 10, 50) == 40 and R(150 * 20, 30) == 100
assert R(30 * 150, 100) == 45 and R(45 * 98, 10) == 441

st = node_js("forze.js", "{f: M.lvFigura(M.leva(100,20,60)), l: M.lvLettura(M.leva(100,20,60)), r: M.leva(100,20,60)}")
assert st["r"]["F"] == 12
RAW("W_FIG", "", st["f"]); RAW("W_LETTURA", "", st["l"])


def f(q, r):
    return (q, r, r)


FAQ = [
    f("Che cos'è una leva?", "È un corpo rigido che può ruotare attorno a un punto fisso, il fulcro, sul quale agiscono una forza motrice e una forza resistente."),
    f("Quando una leva è in equilibrio?", "Quando il momento della forza motrice è uguale, in intensità, al momento della forza resistente e di verso opposto."),
    f("Come si distinguono i tre generi?", "Guardando che cosa sta in mezzo: il fulcro nel primo genere, la resistenza nel secondo, la forza motrice nel terzo."),
    f("Una leva svantaggiosa è inutile?", "No. Richiede più forza, ma permette movimenti ampi, rapidi o delicati, come con le pinzette."),
]

assert R(100, 20) == 5 and R(140, 40) == R(35, 10) and R(4, 32) == R(125, 1000)

assert 300 * 2 == 400 * R(3, 2) == 600 and 2 * 9 == 6 * 3 == 18 and 40 * 15 == 200 * 3 == 600

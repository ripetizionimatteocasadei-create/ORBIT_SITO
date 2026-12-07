from comuni import *

DATI = Dati()
P, RAW = DATI.put, DATI.raw
I = sp.Integer

# aggancio: 25 · 37 · 4 e 98 + 57 + 2
assert I(25) * 4 == 100 and I(25) * 37 * 4 == 3700 and I(25) * 37 == 925
P("A_P1", I(25) * 37); P("A_PR", I(25) * 37 * 4); P("A_C", I(25) * 4)
assert I(98) + 57 + 2 == 157 and I(98) + 2 == 100 and I(98) + 57 == 155
P("A_S1", I(98) + 57); P("A_SR", I(98) + 57 + 2)

# da N a Z: 3 - 5
P("Z_D", I(3) - 5)

# regola dei segni (addizione e moltiplicazione)
P("S_1", I(7) + (-10)); P("S_2", I(-7) + (-10)); P("S_3", I(5) - (-3)); P("S_4", I(-6) - 4)
P("M_1", I(-3) * 4); P("M_2", I(-3) * (-4))

# esempio svolto: (-4) · 13 · (-25)
e1 = I(-4) * 13 * (-25); assert e1 == 1300
P("E_C", I(-4) * (-25)); P("E_R", e1)
P("E_O1", I(-4) * 13); P("E_O2", I(-4) * 13 * (-25))
# distributiva: 13 · 99 = 13 · (100 - 1)
assert I(13) * 99 == I(13) * 100 - 13 == 1287
P("D_1", I(13) * 100); P("D_R", I(13) * 99); P("D_CK", I(13) * 99 + 13)

# invariantiva
assert I(53) - 18 == (53 + 2) - (18 + 2) == 35 and I(240) / 16 == I(240 // 8) / 2 == 15
P("INV_S", I(53) - 18); P("INV_D", I(240) / 16)

# errori
assert I(5) - 3 == 2 and I(3) - 5 == -2
assert I(2) * (3 * 4) == 24 and (I(2) * 3) * (2 * 4) == 48
P("ER_D1", I(2) * (3 * 4)); P("ER_D2", (I(2) * 3) * (2 * 4))
assert I(20) - (-6) == 26 and I(20) - 6 == 14
P("ER_S1", I(20) - (-6)); P("ER_S2", I(20) - 6)
assert (I(24) / 4) / 2 == 3 and I(24) / (I(4) / 2) == 12
P("ER_A1", (I(24) / 4) / 2); P("ER_A2", I(24) / (I(4) / 2))

# prova tu (versione statica; con JavaScript i numeri cambiano)
p1 = I(-25) * 17 * 4; assert p1 == -1700
P("P1_C", I(-25) * 4); P("P1_R", p1)
p2 = I(36) * 101; assert p2 == I(36) * 100 + 36 == 3636
P("P2_A", I(36) * 100); P("P2_R", p2)
p3 = I(-8) + 15 - (-6) - 11; assert p3 == 2
P("P3_R", p3)

# problema nuovo: 1 + 2 + ... + 100
n = sp.symbols("n", integer=True, positive=True)
S = sp.summation(n, (n, 1, 100)); assert S == 5050 == 50 * 101
P("G_S", S); P("G_C", I(50)); P("G_P", I(101))
assert sp.summation(n, (n, 1, 10)) == 55 == 5 * 11
P("G10", sp.summation(n, (n, 1, 10)))
assert sp.summation(n, (n, 1, 1000)) == 500500
P("G1000", sp.summation(n, (n, 1, 1000)))

# FAQ: meno per meno
assert I(-1) * (1 + (-1)) == 0 == I(-1) * 1 + I(-1) * (-1)

# widget: versione statica dell'esempio iniziale (sottrazione con 8, 3, 2), generata da proprieta.js
st = node_js("proprieta.js", "{r: M.confronta(8,3,2,'-'), h: M.righeHtml(M.confronta(8,3,2,'-')), l: M.lettura(M.confronta(8,3,2,'-'),'-')}")
assert [x["esito"] for x in st["r"]] == ["diversi"] * 3
assert (st["r"][0]["vsTxt"], st["r"][0]["vdTxt"]) == (txt(I(8) - 3), txt(I(3) - 8))
assert (st["r"][1]["vsTxt"], st["r"][1]["vdTxt"]) == (txt((I(8) - 3) - 2), txt(I(8) - (3 - 2)))
RAW("W_RIGHE", "", st["h"]); RAW("W_LETTURA", "", st["l"])
P("W_C1", (I(8) - 3) - 2); P("W_C2", I(8) - (3 - 2))

# figura: (+7) + (-10) sulla retta dei numeri (partenza 0, freccia a +7, poi 10 passi indietro)
def svg_retta(a, b, alt):
    import html as _h
    fine = a + b
    lo, hi = min(0, fine, a) - 1, max(0, fine, a) + 1
    W_, H_, m = 480, 170, 22
    X = lambda v: m + (v - lo) / (hi - lo) * (W_ - 2 * m)
    y0 = 118
    t = "".join(f'<line class="g-axis" x1="{X(v):.1f}" y1="{y0 - 6}" x2="{X(v):.1f}" y2="{y0 + 6}"/>'
                f'<text x="{X(v):.1f}" y="{y0 + 32}" font-size="20" text-anchor="middle">{num_it(v)}</text>' for v in range(lo, hi + 1))
    fr1 = f'<path class="r-fr1" d="M{X(0):.1f} {y0 - 14} Q{(X(0) + X(a)) / 2:.1f} {y0 - 70} {X(a):.1f} {y0 - 14}" marker-end="url(#r-pt1)"/>'
    fr2 = f'<path class="r-fr2" d="M{X(a):.1f} {y0 - 14} Q{(X(a) + X(fine)) / 2:.1f} {y0 - 110} {X(fine):.1f} {y0 - 14}" marker-end="url(#r-pt2)"/>'
    lab = (f'<text class="r-l1" x="{(X(0) + X(a)) / 2:.1f}" y="{y0 - 22}" font-size="20" text-anchor="middle">+{a}</text>'
           f'<text class="r-l2" x="{(X(a) + X(fine)) / 2:.1f}" y="{y0 - 70}" font-size="20" text-anchor="middle">{num_it(b)}</text>')
    pt = f'<circle class="eq-radice" cx="{X(fine):.1f}" cy="{y0}" r="7"/>'
    return (f'<svg viewBox="0 0 {W_} {H_}" role="img" aria-label="{_h.escape(alt)}" width="{W_}" height="{H_}">'
            '<defs><marker id="r-pt1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="r-m1"/></marker>'
            '<marker id="r-pt2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="r-m2"/></marker></defs>'
            f'<line class="g-axis" x1="{m - 10}" y1="{y0}" x2="{W_ - m + 10}" y2="{y0}"/>{t}{fr1}{fr2}{lab}{pt}</svg>')

assert I(7) + (-10) == -3
RAW("R_SVG", "", svg_retta(7, -10, "Retta dei numeri interi da −4 a 8. Una freccia parte da 0 e arriva a +7; una seconda freccia torna indietro di 10 passi, da +7 a −3, dove c'è il punto di arrivo."))

FAQ = [
    ("Lo zero è un numero naturale?",
     "Nella maggior parte dei libri di scuola sì: $\\mathbb{N}=\\{0,1,2,3,\\dots\\}$. Alcuni testi partono da $1$ e scrivono $\\mathbb{N}_0$ quando vogliono includere lo zero. Guarda la convenzione del tuo libro: le proprietà delle operazioni non cambiano.",
     "Nella maggior parte dei libri di scuola sì: N = {0, 1, 2, 3, …}. Alcuni testi partono da 1 e scrivono N₀ quando vogliono includere lo zero. Guarda la convenzione del tuo libro: le proprietà delle operazioni non cambiano."),
    ("Perché meno per meno fa più?",
     "Perché vogliamo che la proprietà distributiva valga anche con i negativi. Da $1+(-1)=0$ segue $(-1)\\cdot[1+(-1)]=0$; con la distributiva il primo membro diventa $(-1)\\cdot 1+(-1)\\cdot(-1)=-1+(-1)\\cdot(-1)$. Perché faccia $0$, $(-1)\\cdot(-1)$ deve valere $+1$.",
     "Perché vogliamo che la proprietà distributiva valga anche con i negativi. Da 1 + (−1) = 0 segue (−1)·[1 + (−1)] = 0; con la distributiva il primo membro diventa (−1)·1 + (−1)·(−1) = −1 + (−1)·(−1). Perché faccia 0, (−1)·(−1) deve valere +1."),
    ("Si può dividere per zero?",
     "No. $0:5=0$, perché $0\\cdot 5=0$. Ma $5:0$ è impossibile: nessun numero moltiplicato per $0$ dà $5$. E $0:0$ è indeterminato: qualunque numero moltiplicato per $0$ dà $0$, quindi non c'è un risultato unico.",
     "No. 0 : 5 = 0, perché 0 · 5 = 0. Ma 5 : 0 è impossibile: nessun numero moltiplicato per 0 dà 5. E 0 : 0 è indeterminato: qualunque numero moltiplicato per 0 dà 0, quindi non c'è un risultato unico."),
    ("Che cos'è il valore assoluto di un numero intero?",
     "È il numero senza il segno, cioè la sua distanza da $0$ sulla retta dei numeri: $|-7|=7$ e $|+7|=7$. Serve nella regola dell'addizione: con segni discordi si sottraggono i valori assoluti e si tiene il segno di quello con valore assoluto maggiore.",
     "È il numero senza il segno, cioè la sua distanza da 0 sulla retta dei numeri: |−7| = 7 e |+7| = 7. Serve nella regola dell'addizione: con segni discordi si sottraggono i valori assoluti e si tiene il segno di quello con valore assoluto maggiore."),
]

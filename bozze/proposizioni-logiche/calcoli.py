import pathlib
from comuni import *
from sympy.logic.boolalg import And, Or, Not, Implies, Equivalent, truth_table, simplify_logic
from sympy.logic.inference import satisfiable
from sympy import symbols

DATI = Dati()
P, RAW = DATI.put, DATI.raw

p, q = symbols("p q")


def tautologia(e):
    return not satisfiable(Not(e))


assert tautologia(Equivalent(Not(And(p, q)), Or(Not(p), Not(q))))
assert tautologia(Equivalent(Not(Or(p, q)), And(Not(p), Not(q))))
assert tautologia(Equivalent(Implies(p, q), Or(Not(p), q)))
assert tautologia(Equivalent(Implies(p, q), Implies(Not(q), Not(p))))
assert not tautologia(Equivalent(Implies(p, q), Implies(q, p)))
assert tautologia(Equivalent(Not(Implies(p, q)), And(p, Not(q))))
assert tautologia(Or(p, Not(p)))

righe = [(a, b) for a in (True, False) for b in (True, False)]


def tavola(nomi, funzioni):
    V = lambda x: r"\text{V}" if x else r"\text{F}"
    corpo = r"\\".join("&".join(V(bool(f.subs({p: a, q: b}))) for f in funzioni) for a, b in righe)
    return r"<p>$$\begin{array}{cc|" + "c" * (len(nomi) - 2) + "}" + "&".join(nomi) + r"\\ \hline " + corpo + r"\end{array}$$</p>"


# le tavole scritte nel sorgente devono coincidere con quelle calcolate
_sorgente = (pathlib.Path(__file__).parent / "sorgente.html").read_text(encoding="utf-8")
assert tavola(["p", "q", r"p\land q", r"p\lor q", r"\lnot p", r"p\Rightarrow q"], [p, q, And(p, q), Or(p, q), Not(p), Implies(p, q)]) in _sorgente
assert tavola(["p", "q", r"\lnot(p\land q)", r"\lnot p\lor\lnot q"], [p, q, Not(And(p, q)), Or(Not(p), Not(q))]) in _sorgente

# esempio guidato: x = 6
x = 6
ep, eq = x % 2 == 0, x % 3 == 0
assert ep and eq
x2 = 8
assert x2 % 2 == 0 and x2 % 3 != 0

st = node_js("logica.js", "{f: M.lgFigura(M.connettivo(1,0,'e')), l: M.lgLettura(M.connettivo(1,0,'e'))}")
RAW("W_FIG", "", st["f"])
RAW("W_LETTURA", "", st["l"])


def f(q_, r):
    return (q_, r, r)


FAQ = [
    f("Che cos'è una proposizione logica?", "È una frase di cui si può stabilire senza ambiguità se è vera o falsa. Domande, ordini, esclamazioni e opinioni personali non lo sono."),
    f("Quando la congiunzione di due proposizioni è vera?", "Soltanto quando le due proposizioni sono vere entrambe. Basta che una sia falsa perché la congiunzione sia falsa."),
    f("La «o» della logica esclude il caso in cui sono vere entrambe?", "No. La disgiunzione è vera anche quando le due proposizioni sono vere tutte e due. La «o» che esclude questo caso si chiama disgiunzione esclusiva."),
    f("Come si nega una proposizione composta con «e»?", "Si negano le due parti e la «e» diventa «o». È una delle due leggi di De Morgan."),
]

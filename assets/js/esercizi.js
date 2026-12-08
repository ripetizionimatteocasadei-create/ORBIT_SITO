// ORBIT — esercizi "Prova tu" sempre diversi.
// L'HTML della pagina contiene già un esercizio completo (con indizi e soluzione): è quello che vedono motori di ricerca e chi non ha JavaScript.
// Quando l'esercizio entra nello schermo, questo script lo sostituisce con una versione con numeri nuovi, scelti a caso ma sempre "puliti"
// (soluzioni intere o frazioni semplici), e aggiunge il pulsante "Un altro esercizio simile".
// I generatori sono funzioni pure: ogni risposta è verificata con sympy da bozze/strumenti/verifica_esercizi.py.
(function (root) {
  "use strict";

  // ---------------------------------------------------------------- utilità
  function prng(seed) {                       // mulberry32: serve ai test; in pagina si usa Math.random
    var a = seed >>> 0;
    return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  function ri(r, lo, hi) { return lo + Math.floor(r() * (hi - lo + 1)); }
  function pick(r, v) { return v[Math.floor(r() * v.length)]; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function F(n, d) { if (d === undefined) { d = 1; } if (d < 0) { n = -n; d = -d; } var g = gcd(n, d); return { n: n / g, d: d / g }; }
  function cmp(f, g) { return f.n * g.d - g.n * f.d; }
  function tf(f) { return f.d === 1 ? String(f.n) : (f.n < 0 ? "-" : "") + "\\frac{" + Math.abs(f.n) + "}{" + f.d + "}"; }
  function num(x, k) { var s = (Math.round(x * Math.pow(10, k)) / Math.pow(10, k)).toFixed(k).replace(/0+$/, "").replace(/\.$/, ""); return s.replace(".", "{,}"); }
  function numT(x, k) { return num(x, k).replace("{,}", ","); }          // per il testo normale (fuori da $...$)
  function term(co, pot, primo) {
    if (co === 0) { return ""; }
    var seg = co < 0 ? "-" : (primo ? "" : "+"), ab = Math.abs(co);
    var cifra = (ab === 1 && pot !== "") ? "" : String(ab);
    return seg + cifra + pot;
  }
  function poly(a, b, c, v) {                                              // a x^2 + b x + c in TeX
    v = v || "x";
    var s = term(a, v + "^2", true), t = term(b, v, s === ""), u = term(c, "", s === "" && t === "");
    return (s + t + u) || "0";
  }
  function par(n) { return n < 0 ? "(" + n + ")" : String(n); }
  var OPT = { ">": ">", "<": "<", ">=": "\\geq", "<=": "\\leq" };
  var INV = { ">": "<", "<": ">", ">=": "<=", "<=": ">=" };

  // radici di a x^2 + b x + c quando il discriminante è un quadrato perfetto (>=0)
  function radici(a, b, c) {
    var d = b * b - 4 * a * c, s = Math.round(Math.sqrt(d));
    if (d < 0 || s * s !== d) { return null; }
    var x = [F(-b - s, 2 * a), F(-b + s, 2 * a)].sort(cmp);
    return { d: d, s: s, r: x };
  }

  // insieme delle soluzioni di a x^2 + b x + c  op  0 (a != 0, discriminante quadrato perfetto o negativo): lista di intervalli
  function insieme(a, b, c, op) {
    var stretta = (op === ">" || op === "<"), pos = (op === ">" || op === ">="), inc = !stretta;
    var d = b * b - 4 * a * c, I = function (lo, hi, il, ih) { return { lo: lo, hi: hi, incLo: il, incHi: ih }; };
    if (d > 0) {
      var q = radici(a, b, c), r1 = q.r[0], r2 = q.r[1], fuori = (a > 0) === pos;
      return fuori ? [I(null, r1, false, inc), I(r2, null, inc, false)] : [I(r1, r2, inc, inc)];
    }
    if (d === 0) {
      var r0 = F(-b, 2 * a), conc = (a > 0) === pos;
      if (conc) { return inc ? [I(null, null, false, false)] : [I(null, r0, false, false), I(r0, null, false, false)]; }
      return inc ? [I(r0, r0, true, true)] : [];
    }
    return ((a > 0) === pos) ? [I(null, null, false, false)] : [];
  }
  function insiemeTex(v) {
    if (v.length === 0) { return "\\text{nessuna soluzione}"; }
    if (v.length === 1 && v[0].lo === null && v[0].hi === null) { return "\\text{ogni numero reale}"; }
    if (v.length === 2 && v[0].lo === null && v[1].hi === null && cmp(v[0].hi, v[1].lo) === 0 && !v[0].incHi && !v[1].incLo) { return "x\\neq " + tf(v[0].hi); }
    return v.map(function (t) {
      if (t.lo !== null && t.hi !== null && cmp(t.lo, t.hi) === 0) { return "x=" + tf(t.lo); }
      if (t.lo === null) { return "x" + (t.incHi ? "\\leq " : "<") + tf(t.hi); }
      if (t.hi === null) { return "x" + (t.incLo ? "\\geq " : ">") + tf(t.lo); }
      return tf(t.lo) + (t.incLo ? "\\leq " : "<") + "x" + (t.incHi ? "\\leq " : "<") + tf(t.hi);
    }).join("\\ \\text{oppure}\\ ");
  }
  function ivSerializza(v) { return v.map(function (t) { return { lo: t.lo, hi: t.hi, incLo: t.incLo, incHi: t.incHi }; }); }

  // ---------------------------------------------------------------- generatori: ogni funzione riceve r() e restituisce
  // { testo, i1, i2, sol, ans }  (stringhe con $...$ per le formule; ans = risposta in forma controllabile)

  // equazione con due radici distinte, una intera e una frazionaria: (x - r1)(a x - p) = 0
  function genEq2Radici(r) {
    for (var k = 0; k < 200; k++) {
      var a = pick(r, [2, 3, 4]), r1 = pick(r, [-4, -3, -2, -1, 1, 2, 3, 4]), p = pick(r, [-7, -5, -3, -1, 1, 2, 3, 5, 7]);
      if (gcd(p, a) !== 1) { continue; }
      var b = -(p + a * r1), c = p * r1;
      if (Math.abs(b) > 14 || Math.abs(c) > 20 || b === 0 || c === 0) { continue; }
      var q = radici(a, b, c), m4 = -4 * a * c;
      var delta = "$\\Delta=" + par(b) + "^2-4\\cdot " + a + "\\cdot" + par(c) + "=" + b * b + (m4 >= 0 ? "+" : "-") + Math.abs(m4) + "=" + q.d + "$";
      return {
        testo: "$" + poly(a, b, c) + "=0$",
        i1: "Scrivi $a$, $b$, $c$ con il loro segno. Attenzione a $b$: qui è $" + b + "$" + (b < 0 ? ", non $" + Math.abs(b) + "$." : "."),
        i2: "Nel discriminante compare $-4ac$ con $c=" + c + "$: " + (c < 0 ? "sono due segni meno insieme. Che segno ha il risultato di quel termine?" : "il termine $4ac$ viene sottratto. Che segno ha $-4ac$ in questo caso?"),
        sol: "<p>" + delta + ", quindi $x=\\dfrac{" + (-b) + "\\pm " + q.s + "}{" + 2 * a + "}$: $x_1=" + tf(q.r[0]) + "$ e $x_2=" + tf(q.r[1]) + "$.</p>",
        ans: { tipo: "eq", a: a, b: b, c: c, delta: q.d, radici: q.r }
      };
    }
  }
  // equazione con discriminante nullo: (m x + s n)^2 = 0
  function genDoppia(r, v) {
    for (var k = 0; k < 200; k++) {
      var m = pick(r, [2, 3, 4, 5, 6, 7]), n = pick(r, [1, 2, 3, 4, 5, 6, 7, 8, 9]), s = pick(r, [1, -1]);
      if (gcd(m, n) !== 1) { continue; }
      var a = m * m, b = 2 * s * m * n, c = n * n, x = F(-s * n, m);
      return {
        testo: "$" + poly(a, b, c) + "=0$",
        i1: v === "eq" ? "Prima di calcolare: $" + a + "x^2$ e $" + c + "$ sono dei quadrati. Ti ricordano qualcosa?" : "Prima di calcolare: $" + a + "x^2$ e $" + c + "$ sono dei quadrati. Come potrebbe essere il discriminante?",
        i2: v === "eq" ? "Calcola $\\Delta$ e guarda il suo valore. Che tipo di soluzione ottieni?" : "Calcola $" + par(b) + "^2-4\\cdot " + a + "\\cdot " + c + "$ e guarda il risultato. Cosa ti dice sul numero di soluzioni?",
        sol: "<p>$\\Delta=" + par(b) + "^2-4\\cdot " + a + "\\cdot " + c + "=" + b * b + "-" + 4 * a * c + "=0$: una sola soluzione, $x=-\\dfrac{b}{2a}=" + tf(x) + "$. Non è un caso: $" + poly(a, b, c) + "=(" + m + "x" + (s > 0 ? "+" : "-") + n + ")^2$, un quadrato che vale zero solo quando $" + m + "x" + (s > 0 ? "+" : "-") + n + "=0$.</p>",
        ans: { tipo: "eq", a: a, b: b, c: c, delta: 0, radici: [x] }
      };
    }
  }
  // equazione senza soluzioni reali
  function genNessuna(r, v) {
    for (var k = 0; k < 200; k++) {
      var a = pick(r, [1, 1, 1, 2]), b = pick(r, [-6, -5, -4, -3, -2, 2, 3, 4, 5, 6]), c = ri(r, 1, 14), d = b * b - 4 * a * c;
      if (d >= 0 || d < -40) { continue; }
      var compl = (a === 1 && b % 2 === 0) ? " Si vede anche senza discriminante: $" + poly(a, b, c) + "=(x" + (b / 2 < 0 ? "-" : "+") + Math.abs(b / 2) + ")^2+" + (c - b * b / 4) + "$, un quadrato più un numero positivo non può mai fare zero." : "";
      return {
        testo: "$" + poly(a, b, c) + "=0$",
        i1: v === "eq" ? "Non toccare la formula risolutiva: calcola solo $\\Delta$ e guarda se è positivo, zero o negativo." : "Calcola solo $\\Delta$ e guarda il suo segno. Non serve la formula intera.",
        i2: v === "eq" ? "$\\Delta=" + par(b) + "^2-4\\cdot " + a + "\\cdot " + c + "$. Se esce negativo, cosa puoi concludere e cosa <em>non</em> puoi scrivere?" : "$\\Delta=" + par(b) + "^2-4\\cdot " + a + "\\cdot " + c + "$. Come scrivi la conclusione se esce negativo?",
        sol: "<p>$\\Delta=" + b * b + "-" + 4 * a * c + "=" + d + "$: nessuna soluzione reale, e ti fermi lì." + compl + "</p>",
        ans: { tipo: "eq", a: a, b: b, c: c, delta: d, radici: [] }
      };
    }
  }
  // discriminante con radici intere dello stesso segno di parità (b pari): x^2 - (r1+r2) x + r1 r2
  function genDiDue(r) {
    for (var k = 0; k < 300; k++) {
      var r1 = ri(r, -9, 11), r2 = ri(r, -9, 11);
      if (r1 >= r2 || (r1 + r2) % 2 !== 0 || r1 === 0 || r2 === 0 || r1 + r2 === 0) { continue; }
      var b = -(r1 + r2), c = r1 * r2, q = radici(1, b, c), d4 = q.d / 4;
      return {
        testo: "$" + poly(1, b, c) + "=0$",
        i1: "Qui $b=" + b + "$ è pari: puoi usare anche $\\dfrac{\\Delta}{4}$. Qual è il segno di $-4ac$?",
        i2: "$\\Delta=" + par(b) + "^2-4\\cdot 1\\cdot " + par(c) + "$. Attenzione " + (b < 0 ? "al quadrato di un numero negativo: il risultato è positivo." : "ai segni nel prodotto $4ac$."),
        sol: "<p>$\\Delta=" + b * b + (-4 * c >= 0 ? "+" : "-") + Math.abs(4 * c) + "=" + q.d + "$, positivo: due soluzioni. $x=\\dfrac{" + (-b) + "\\pm " + q.s + "}{2}$, cioè $x=" + tf(q.r[0]) + "$ e $x=" + tf(q.r[1]) + "$. Con $\\dfrac{\\Delta}{4}=" + d4 + "$ ottieni lo stesso risultato.</p>",
        ans: { tipo: "eq", a: 1, b: b, c: c, delta: q.d, radici: q.r }
      };
    }
  }
  // disequazioni
  function genDqFuori(r) {
    for (var k = 0; k < 300; k++) {
      var a = pick(r, [1, 2, 3]), r1 = pick(r, [-4, -3, -2, -1, 1, 2, 3, 4]), p = pick(r, [-7, -5, -3, -1, 1, 2, 3, 5, 7]);
      if (gcd(p, a) !== 1 && a > 1) { continue; }
      var xx = a === 1 ? r1 * 1 : null;
      var b, c, cc;
      if (a === 1) { var r2 = pick(r, [-4, -3, -2, -1, 1, 2, 3, 4]); if (r2 === r1) { continue; } b = -(r1 + r2); c = r1 * r2; } else { b = -(p + a * r1); c = p * r1; }
      if (Math.abs(b) > 14 || Math.abs(c) > 20 || b === 0 || c === 0) { continue; }
      var op = pick(r, [">", "<", ">=", "<="]), q = radici(a, b, c), v = insieme(a, b, c, op), m4 = -4 * a * c;
      var fuori = (op === ">" || op === ">=");
      return {
        testo: "$" + poly(a, b, c) + OPT[op] + "0$",
        i1: "$a=" + a + "$ è positivo, quindi non serve invertire il verso. Cerca le radici dell'equazione associata.",
        i2: "Con $" + (fuori ? OPT[op] : OPT[op]) + " 0$ e $a>0$ la soluzione sta " + (fuori ? "fuori dalle radici" : "tra le radici") + ". Attenzione al segno di $-4ac$: " + (c < 0 ? "$c$ è negativo." : "$c$ è positivo."),
        sol: "<p>$\\Delta=" + par(b) + "^2" + (m4 >= 0 ? "+" : "-") + Math.abs(m4) + "=" + q.d + "$, $x=\\dfrac{" + (-b) + "\\pm " + q.s + "}{" + 2 * a + "}$, quindi $x_1=" + tf(q.r[0]) + "$ e $x_2=" + tf(q.r[1]) + "$. Soluzione: $" + insiemeTex(v) + "$.</p>",
        ans: { tipo: "dq", a: a, b: b, c: c, op: op, delta: q.d, radici: q.r, intervalli: ivSerializza(v) }
      };
    }
  }
  function genDqANeg(r) {
    for (var k = 0; k < 300; k++) {
      var r1 = ri(r, -5, 3), r2 = ri(r, -3, 6);
      if (r1 >= r2 || r2 - r1 > 8) { continue; }
      var a = -1, b = r1 + r2, c = -r1 * r2;
      if (b === 0 || c === 0) { continue; }
      var op = pick(r, [">", "<", ">=", "<="]), opN = INV[op], v = insieme(a, b, c, op);
      var b2 = -b, c2 = -c, q = radici(1, b2, c2), dentro = (opN === "<" || opN === "<=");
      return {
        testo: "$" + poly(a, b, c) + OPT[op] + "0$",
        i1: "Qui $a=-1$. Come prima cosa moltiplica per $-1$: cosa succede al simbolo $" + OPT[op] + "$?",
        i2: "Ora hai $" + poly(1, b2, c2) + OPT[opN] + "0$. Con $" + OPT[opN] + "0$ cerchi la parte " + (dentro ? "sotto o sull'asse" : "sopra o sull'asse") + ": come si dispone rispetto alle radici?",
        sol: "<p>Dopo il passaggio la disequazione è $" + poly(1, b2, c2) + OPT[opN] + "0$, con $\\Delta=" + q.d + "$ e radici $" + tf(q.r[0]) + "$ e $" + tf(q.r[1]) + "$. La soluzione è $" + insiemeTex(v) + "$.</p>",
        ans: { tipo: "dq", a: a, b: b, c: c, op: op, delta: q.d, radici: q.r, intervalli: ivSerializza(v) }
      };
    }
  }
  function genDqDelta0(r) {
    var kk = pick(r, [-8, -7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8]), a = 1, b = -2 * kk, c = kk * kk, op = pick(r, [">", "<", ">=", "<="]), v = insieme(a, b, c, op);
    var k0 = F(kk);
    return {
      testo: "$" + poly(a, b, c) + OPT[op] + "0$",
      i1: "Calcola prima $\\Delta$. Che tipo di caso è?",
      i2: "Se $\\Delta=0$ la parabola tocca l'asse in un solo punto e sta sopra l'asse altrove. Cosa cambia con il simbolo $" + OPT[op] + "$ nel punto di contatto?",
      sol: "<p>$\\Delta=" + par(b) + "^2-4\\cdot 1\\cdot " + c + "=0$ e la radice è $x=" + kk + "$. Soluzione: $" + insiemeTex(v) + "$. Si vede anche scrivendo $" + poly(a, b, c) + "=(x" + (kk < 0 ? "+" : "-") + Math.abs(kk) + ")^2$, un quadrato, sempre positivo o nullo.</p>",
      ans: { tipo: "dq", a: a, b: b, c: c, op: op, delta: 0, radici: [k0], intervalli: ivSerializza(v) }
    };
  }
  // velocità
  function tempoTesto(t) { var h = Math.floor(t), m = Math.round((t - h) * 60); return h + " h" + (m ? " " + m + " min" : ""); }
  function genCiclista(r) {
    for (var k = 0; k < 300; k++) {
      var v = pick(r, [18, 27, 36, 45, 54, 63, 72, 81]), t = pick(r, [1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5]), D = v * t;
      if (D !== Math.round(D)) { continue; }
      var ms = v / 3.6, minuti = Math.round((t - Math.floor(t)) * 60);
      return {
        testo: "Un ciclista percorre $" + D + "$ km in $" + tempoTesto(t) + "$. Qual è la sua velocità media in km/h e in m/s?",
        i1: minuti ? "Prima converti il tempo in ore: $" + minuti + "$ min sono mezz'ora. Quanto fa $" + tempoTesto(t) + "$ in ore?" : "Il tempo è già in ore. Prima di dividere, stima: quale ordine di grandezza ti aspetti per la velocità di un ciclista?",
        i2: "Dividi i chilometri per le ore. Per passare a m/s dividi per $3{,}6$.",
        sol: "<p>$" + tempoTesto(t) + "=" + num(t, 1) + "$ h. $v_m=\\dfrac{" + D + "}{" + num(t, 1) + "}=" + v + "$ km/h. In m/s: $" + v + ":3{,}6=" + num(ms, 1) + "$ m/s.</p>",
        ans: { tipo: "ciclista", D: D, t: t, vkmh: v, vms: ms }
      };
    }
  }
  function genTreno(r) {
    var coppie = [[30, 60], [40, 60], [60, 120], [40, 120], [20, 60], [60, 90], [30, 90], [45, 90], [36, 60], [50, 75], [20, 30], [24, 40], [48, 80], [75, 150], [25, 50]];
    for (var k = 0; k < 400; k++) {
      var D = pick(r, [60, 90, 120, 150, 180, 240, 300, 360, 420]), cp = pick(r, coppie), v1 = cp[0], v2 = cp[1];
      if (r() < 0.5) { var tmp = v1; v1 = v2; v2 = tmp; }
      if (D % v1 !== 0 || D % v2 !== 0) { continue; }
      var ta = D / v1, tr = D / v2, T = ta + tr, vm = 2 * D / T;
      if (vm !== Math.round(vm) || vm === (v1 + v2) / 2) { continue; }
      return {
        testo: "Un treno percorre $" + D + "$ km a $" + v1 + "$ km/h, poi torna indietro per gli stessi $" + D + "$ km a $" + v2 + "$ km/h. Qual è la velocità media sull'intero percorso (distanza totale diviso tempo totale)? E la velocità media in termini di spostamento?",
        i1: "Non fare la media dei due numeri $" + v1 + "$ e $" + v2 + "$. Calcola prima il tempo dell'andata e il tempo del ritorno.",
        i2: "La distanza totale è $" + 2 * D + "$ km. Per lo spostamento: dove si trova il treno alla fine rispetto alla partenza?",
        sol: "<p>Andata: $" + D + ":" + v1 + "=" + ta + "$ h. Ritorno: $" + D + ":" + v2 + "=" + tr + "$ h. Tempo totale $" + T + "$ h, distanza totale $" + 2 * D + "$ km: $v=\\dfrac{" + 2 * D + "}{" + T + "}=" + vm + "$ km/h. Non $" + num((v1 + v2) / 2, 1) + "$ km/h, che sarebbe la media dei due numeri. Lo spostamento complessivo è $0$ perché il treno torna al punto di partenza, quindi la velocità media in termini di spostamento è $0$ km/h.</p>",
        ans: { tipo: "treno", D: D, v1: v1, v2: v2, vmedia: vm, vspostamento: 0 }
      };
    }
  }
  function genQuadratica(r) {
    var k = pick(r, [1, 2, 3, 4, 5, 6, 7, 8, 9]), t0 = pick(r, [1, 2, 3, 4, 5]);
    var s = function (t100) { return k * t100 * t100 / 10000; };                // t espresso in centesimi di secondo
    var T = t0 * 100, s0 = s(T), s1 = s(T + 10), s2 = s(T + 1);
    var vm1 = (s1 - s0) / 0.1, vm2 = (s2 - s0) / 0.01, vi = 2 * k * t0;
    return {
      testo: "Un oggetto si muove con $s(t)=" + (k === 1 ? "" : k) + "t^2$ ($s$ in m, $t$ in s). Calcola la velocità media tra $t=" + t0 + "$ s e $t=" + num(t0 + 0.1, 1) + "$ s, poi tra $t=" + t0 + "$ s e $t=" + num(t0 + 0.01, 2) + "$ s. A quale valore si avvicinano?",
      i1: "Calcola $s(" + t0 + ")$ e $s(" + num(t0 + 0.1, 1) + ")$. Poi dividi lo spostamento per $\\Delta t=0{,}1$ s.",
      i2: "Ripeti con $t=" + num(t0 + 0.01, 2) + "$ s e $\\Delta t=0{,}01$ s. Quanto cambia il risultato rispetto al primo?",
      sol: "<p>$s(" + t0 + ")=" + num(s0, 4) + "$ m. Con $t=" + num(t0 + 0.1, 1) + "$: $s=" + num(s1, 4) + "$ m, $\\Delta s=" + num(s1 - s0, 4) + "$ m, $v_m=\\dfrac{" + num(s1 - s0, 4) + "}{0{,}1}=" + num(vm1, 3) + "$ m/s. Con $t=" + num(t0 + 0.01, 2) + "$: $s=" + num(s2, 4) + "$ m, $\\Delta s=" + num(s2 - s0, 4) + "$ m, $v_m=\\dfrac{" + num(s2 - s0, 4) + "}{0{,}01}=" + num(vm2, 3) + "$ m/s. I valori si avvicinano a $" + vi + "$ m/s, la velocità istantanea in $t=" + t0 + "$ s.</p>",
      ans: { tipo: "quadratica", k: k, t0: t0, vm1: vm1, vm2: vm2, vi: vi }
    };
  }

  // ---------------------------------------------------------------- numeri naturali e interi
  function pn(v) { return v < 0 ? "(" + v + ")" : String(v); }             // fattore con segno tra parentesi
  function ps(v) { return "(" + (v < 0 ? "" : "+") + v + ")"; }           // intero con segno esplicito: (+15), (-8)
  function shuffle(r, v) { v = v.slice(); for (var i = v.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = v[i]; v[i] = v[j]; v[j] = t; } return v; }

  // calcolo a mente con commutativa e associativa: p · k · q con p · q = 100 o 1000
  function genOpMente(r) {
    for (var t = 0; t < 200; t++) {
      var cp = pick(r, [[25, 4], [125, 8], [50, 2], [20, 5], [250, 4], [4, 25]]), k = ri(r, 3, 49);
      if (k % 10 === 0 || k === cp[0] || k === cp[1]) { continue; }
      var s = [pick(r, [1, -1]), pick(r, [1, 1, -1]), pick(r, [1, -1])];
      var p = s[0] * cp[0], q = s[2] * cp[1], kk = s[1] * k, coppia = p * q, val = coppia * kk;
      var neg = s.filter(function (x) { return x < 0; }).length;
      return {
        testo: "Calcola a mente: $" + pn(p) + "\\cdot " + pn(kk) + "\\cdot " + pn(q) + "$",
        i1: "Non serve partire da sinistra: la moltiplicazione è commutativa e associativa. Quali due fattori, moltiplicati tra loro, danno un numero “tondo”?",
        i2: "Prima il segno: " + (neg === 0 ? "non ci sono fattori negativi." : (neg === 1 ? "c'è 1 fattore negativo" : "ci sono " + neg + " fattori negativi") + ": il risultato è " + (neg % 2 ? "negativo" : "positivo") + ".") + " Poi $" + cp[0] + "\\cdot " + cp[1] + "=" + cp[0] * cp[1] + "$.",
        sol: "<p>Cambio l'ordine e raggruppo: $" + pn(p) + "\\cdot " + pn(q) + "=" + coppia + "$, poi $" + pn(coppia) + "\\cdot " + pn(kk) + "=" + val + "$.</p>",
        ans: { tipo: "intero", valore: val }
      };
    }
  }
  // calcolo a mente con la distributiva: n · 99, n · 101, n · 98, n · 102, n · 999, n · 1001
  function genOpDistrib(r) {
    var m = pick(r, [99, 101, 98, 102, 999, 1001]), n = ri(r, 12, 89);
    var tondo = m < 500 ? 100 : 1000, d = m - tondo, val = n * m;
    var scomp = tondo + (d < 0 ? "-" : "+") + Math.abs(d);
    return {
      testo: "Calcola a mente: $" + n + "\\cdot " + m + "$",
      i1: "$" + m + "$ è vicino a un numero “tondo”. Puoi scriverlo come una somma o una differenza?",
      i2: "$" + m + "=" + scomp + "$. Ora usa la proprietà distributiva: moltiplica $" + n + "$ per ciascun termine.",
      sol: "<p>$" + n + "\\cdot " + m + "=" + n + "\\cdot(" + scomp + ")=" + n * tondo + (d < 0 ? "-" : "+") + n * Math.abs(d) + "=" + val + "$.</p>",
      ans: { tipo: "intero", valore: val }
    };
  }
  // somma algebrica di interi con parentesi e segni
  function genOpSegni(r) {
    for (var t = 0; t < 200; t++) {
      var v = [], o = [], k;
      for (k = 0; k < 4; k++) { var x = ri(r, 1, 20) * pick(r, [1, -1]); v.push(x); o.push(k === 0 ? "+" : pick(r, ["+", "-"])); }
      var tot = 0, piatto = "";
      for (k = 0; k < 4; k++) {
        var eff = o[k] === "-" ? -v[k] : v[k]; tot += eff;
        piatto += (k === 0 ? (eff < 0 ? "-" : "") : (eff < 0 ? "-" : "+")) + Math.abs(eff);
      }
      if (Math.abs(tot) > 25 || tot === 0) { continue; }
      var testo = ps(v[0]);
      for (k = 1; k < 4; k++) { testo += o[k] + ps(v[k]); }
      var meno = o.filter(function (s, i) { return i > 0 && s === "-"; }).length;
      return {
        testo: "Calcola: $" + testo + "$",
        i1: "Togli le parentesi una alla volta: un segno $+$ davanti alla parentesi lascia il segno del numero, un segno $-$ lo cambia." + (meno ? "" : " Qui davanti alle parentesi ci sono solo segni $+$."),
        i2: "Dopo aver tolto le parentesi hai $" + piatto + "$. Somma prima tutti i positivi, poi tutti i negativi.",
        sol: "<p>$" + testo + "=" + piatto + "=" + tot + "$.</p>",
        ans: { tipo: "intero", valore: tot }
      };
    }
  }
  function pb(a) { return a < 0 ? "(" + a + ")" : String(a); }               // base di una potenza
  function pt(a, k) { return pb(a) + "^{" + k + "}"; }
  function pv(a, k) { var v = 1; for (var i = 0; i < k; i++) { v *= a; } return v; }
  // prodotto e quoziente di potenze con la stessa base: a^m · a^n : a^p
  function genPotUna(r) {
    for (var t = 0; t < 200; t++) {
      var a = pick(r, [2, 3, 5, 10, -2, -3]), m = ri(r, 2, 9), n = ri(r, 2, 9), p = ri(r, 2, 12), k = m + n - p;
      if (k < 1 || k > (Math.abs(a) === 2 ? 6 : (Math.abs(a) === 10 ? 5 : 4)) || p === m || p === n) { continue; }
      var val = pv(a, k);
      return {
        testo: "Scrivi come una sola potenza e calcola: $" + pt(a, m) + "\\cdot " + pt(a, n) + ":" + pt(a, p) + "$",
        i1: "Le tre potenze hanno la stessa base $" + pb(a) + "$. Cosa succede agli esponenti quando moltiplichi? E quando dividi?",
        i2: "Prima il prodotto: $" + pt(a, m) + "\\cdot " + pt(a, n) + "=" + pt(a, m + n) + "$. Ora dividi per $" + pt(a, p) + "$.",
        sol: "<p>$" + pt(a, m) + "\\cdot " + pt(a, n) + ":" + pt(a, p) + "=" + pt(a, m + n - p) + "=" + val + "$ (esponente $" + m + "+" + n + "-" + p + "=" + k + "$)." + (a < 0 ? " Il segno: base negativa con esponente " + (k % 2 ? "dispari, risultato negativo." : "pari, risultato positivo.") : "") + "</p>",
        ans: { tipo: "intero", valore: val }
      };
    }
  }
  // potenza di potenza: (a^m)^n : a^p  oppure  (a^m)^n · a^p
  function genPotPdp(r) {
    for (var t = 0; t < 300; t++) {
      var a = pick(r, [2, 3, 5, 10, -2]), m = ri(r, 2, 5), n = ri(r, 2, 4), div = r() < 0.6, p = ri(r, 1, 10);
      var k = div ? m * n - p : m * n + p, max = Math.abs(a) === 2 ? 7 : 4;
      if (k < 1 || k > max) { continue; }
      var val = pv(a, k), s = div ? ":" : "\\cdot ";
      return {
        testo: "Scrivi come una sola potenza e calcola: $(" + pt(a, m) + ")^{" + n + "}" + s + pt(a, p) + "$",
        i1: "Comincia dalla parentesi: $(" + pt(a, m) + ")^{" + n + "}$ vuol dire $" + n + "$ fattori uguali a $" + pt(a, m) + "$. Quanti fattori $" + pb(a) + "$ ci sono in tutto?",
        i2: "$(" + pt(a, m) + ")^{" + n + "}=" + pt(a, m * n) + "$. Ora " + (div ? "dividi per" : "moltiplica per") + " $" + pt(a, p) + "$: gli esponenti si " + (div ? "sottraggono." : "sommano."),
        sol: "<p>$(" + pt(a, m) + ")^{" + n + "}" + s + pt(a, p) + "=" + pt(a, m * n) + s + pt(a, p) + "=" + pt(a, k) + "=" + val + "$.</p>",
        ans: { tipo: "intero", valore: val }
      };
    }
  }
  // potenze con lo stesso esponente: x^n · y^n = (x·y)^n  oppure  x^n : y^n = (x:y)^n
  function genPotStessoEsp(r) {
    for (var t = 0; t < 200; t++) {
      var molt = r() < 0.5, n = ri(r, 2, 5), x, y, b;
      if (molt) { var c = pick(r, [[5, 2], [2, 5], [25, 4], [4, 25], [20, 5], [50, 2]]); x = c[0] * pick(r, [1, 1, -1]); y = c[1]; b = x * y; }
      else { var d = pick(r, [[12, 4], [15, 5], [14, 7], [18, 6], [21, 7], [16, 8], [30, 10]]); x = d[0] * pick(r, [1, 1, -1]); y = d[1]; b = x / y; }
      if (Math.abs(pv(b, n)) > 1000000 || (Math.abs(b) === 2 && n < 3)) { continue; }
      var val = pv(b, n), s = molt ? "\\cdot " : ":";
      return {
        testo: "Calcola senza fare le singole potenze: $" + pt(x, n) + s + pt(y, n) + "$",
        i1: "Le basi sono diverse, ma l'esponente è lo stesso: $" + n + "$. C'è una proprietà che lo usa?",
        i2: "$" + pt(x, n) + s + pt(y, n) + "=(" + pb(x) + s + y + ")^{" + n + "}$. Quanto fa $" + pb(x) + s + y + "$?",
        sol: "<p>$" + pt(x, n) + s + pt(y, n) + "=(" + pb(x) + s + y + ")^{" + n + "}=" + pt(b, n) + "=" + val + "$.</p>",
        ans: { tipo: "intero", valore: val }
      };
    }
  }

  // ---------------------------------------------------------------- multipli, divisori, MCD e mcm
  function divs(n) { var v = []; for (var d = 1; d <= n; d++) { if (n % d === 0) { v.push(d); } } return v; }
  function coppia(r) {                       // a = g·x, b = g·y con x, y primi tra loro: MCD = g, mcm = g·x·y
    for (;;) {
      var g = pick(r, [4, 6, 8, 9, 12, 14, 15, 16, 18]), x = ri(r, 2, 7), y = ri(r, 2, 7);
      if (x < y && gcd(x, y) === 1) { return { a: g * x, b: g * y, g: g, x: x, y: y, m: g * x * y }; }
    }
  }
  function listaMultipli(c) { var v = []; for (var k = 1; k <= c.x; k++) { v.push(c.b * k); } return v.join(",\\ "); }
  function genMdMcd(r) {
    var c = coppia(r);
    return {
      testo: "Trova il massimo comune divisore di $" + c.a + "$ e $" + c.b + "$.",
      i1: "Scrivi i divisori del numero più piccolo, $" + c.a + "$. Cercali a coppie: ogni divisore ne porta con sé un altro.",
      i2: "I divisori di $" + c.a + "$ sono $" + divs(c.a).join(",\\ ") + "$. Parti dal più grande: qual è il primo che divide anche $" + c.b + "$?",
      sol: "<p>Il più grande divisore di $" + c.a + "$ che divide anche $" + c.b + "$ è $" + c.g + "$. Controllo: $" + c.a + ":" + c.g + "=" + c.x + "$ e $" + c.b + ":" + c.g + "=" + c.y + "$, e i due quozienti non hanno altri divisori comuni oltre a $1$.</p>",
      ans: { tipo: "mcd", a: c.a, b: c.b, valore: c.g }
    };
  }
  function genMdMcm(r) {
    var c = coppia(r);
    return {
      testo: "Due autobus partono insieme dal capolinea. Uno riparte ogni $" + c.a + "$ minuti, l'altro ogni $" + c.b + "$ minuti. Dopo quanti minuti ripartono di nuovo insieme?",
      i1: "Il primo parte dopo un multiplo di $" + c.a + "$ minuti, il secondo dopo un multiplo di $" + c.b + "$. Che cosa deve essere il momento in cui partono insieme?",
      i2: "Serve il più piccolo multiplo comune. Scrivi i multipli di $" + c.b + "$ e fermati al primo divisibile per $" + c.a + "$.",
      sol: "<p>Multipli di $" + c.b + "$: $" + listaMultipli(c) + "$. Il primo divisibile per $" + c.a + "$ è $" + c.m + "$: ripartono insieme dopo $" + c.m + "$ minuti. Infatti $" + c.m + ":" + c.a + "=" + c.y + "$ e $" + c.m + ":" + c.b + "=" + c.x + "$.</p>",
      ans: { tipo: "mcm", a: c.a, b: c.b, valore: c.m }
    };
  }
  function genMdSacchetti(r) {
    var c = coppia(r);
    return {
      testo: "Hai $" + c.a + "$ penne e $" + c.b + "$ matite. Vuoi preparare sacchetti tutti uguali, usando ogni pezzo. Qual è il numero massimo di sacchetti, e cosa contiene ciascuno?",
      i1: "Il numero dei sacchetti deve dividere le penne senza resto. E le matite?",
      i2: "Cerchi il più grande numero che divide sia $" + c.a + "$ sia $" + c.b + "$: è il loro MCD.",
      sol: "<p>I sacchetti sono al massimo $" + c.g + "$, il MCD. In ciascuno ci sono $" + c.a + ":" + c.g + "=" + c.x + "$ penne e $" + c.b + ":" + c.g + "=" + c.y + "$ matite.</p>",
      ans: { tipo: "sacchetti", a: c.a, b: c.b, valore: c.g, x: c.x, y: c.y }
    };
  }
  // ---------------------------------------------------------------- criteri di divisibilità
  function cifre(n) { return String(n).split("").map(Number); }
  function sommaC(n) { return cifre(n).reduce(function (s, x) { return s + x; }, 0); }
  function elenco(v) { return v.length === 1 ? "$" + v[0] + "$" : v.slice(0, -1).map(function (x) { return "$" + x + "$"; }).join(", ") + " e $" + v[v.length - 1] + "$"; }
  function genCdQuali(r) {
    for (;;) {
      var n = ri(r, 102, 999) * pick(r, [2, 3, 4, 5, 6, 9, 10]);
      var si = [2, 3, 4, 5, 9].filter(function (d) { return n % d === 0; });
      if (si.length < 1 || si.length > 4) { continue; }
      var s = sommaC(n), u = n % 10, due = n % 100;
      return {
        testo: "Senza fare le divisioni: per quali tra $2$, $3$, $4$, $5$ e $9$ è divisibile il numero $" + n + "$?",
        i1: "Dividi i criteri in due famiglie: quelli che guardano la fine del numero e quelli che sommano le cifre.",
        i2: "L'ultima cifra è $" + u + "$, le ultime due formano $" + due + "$, la somma delle cifre è $" + s + "$.",
        sol: "<p>È divisibile per " + elenco(si) + ". Ultima cifra $" + u + "$, ultime due cifre $" + due + "$, somma delle cifre $" + cifre(n).join("+") + "=" + s + "$.</p>",
        ans: { tipo: "criteri", n: n, si: si }
      };
    }
  }
  function genCdCifra(r) {
    var d = pick(r, [3, 9]), p = ri(r, 11, 98), q = ri(r, 0, 9), base = sommaC(p) + q, sol = [];
    for (var c = 0; c <= 9; c++) { if ((base + c) % d === 0) { sol.push(c); } }
    var primo = p * 100 + sol[0] * 10 + q;
    return {
      testo: "Quali cifre puoi mettere al posto del quadratino in $" + p + "\\square " + q + "$ per avere un numero divisibile per $" + d + "$?",
      i1: "Il criterio per $" + d + "$ guarda la somma delle cifre. Quanto fa la somma di quelle che conosci?",
      i2: "Le cifre note sommano $" + base + "$. Quali valori da $0$ a $9$, aggiunti a $" + base + "$, danno un multiplo di $" + d + "$?",
      sol: "<p>Le cifre possibili sono " + elenco(sol) + ". Per esempio con $" + sol[0] + "$ ottieni $" + primo + "$, la cui somma delle cifre è $" + base + "+" + sol[0] + "=" + (base + sol[0]) + "$.</p>",
      ans: { tipo: "cifra", p: p, q: q, d: d, cifre: sol }
    };
  }
  function genCdUndici(r) {
    var si = r() < 0.5, n;
    do { n = si ? 11 * ri(r, 100, 900) : ri(r, 1100, 9899); } while ((n % 11 === 0) !== si);
    var c = cifre(n).reverse(), alt = 0, t = "";
    c.forEach(function (x, i) { alt += i % 2 ? -x : x; t += (i === 0 ? "" : (i % 2 ? "-" : "+")) + x; });
    return {
      testo: "Il numero $" + n + "$ è divisibile per $11$? Rispondi senza fare la divisione.",
      i1: "Parti dalla cifra delle unità e vai verso sinistra, alternando il segno: più, meno, più, meno.",
      i2: "Il conto da fare è $" + t + "$.",
      sol: "<p>$" + t + "=" + alt + "$, che " + (si ? "è" : "non è") + " un multiplo di $11$: la risposta è " + (si ? "sì" : "no") + ".</p>",
      ans: { tipo: "undici", n: n, si: si }
    };
  }

  // ---------------------------------------------------------------- scomposizione in fattori primi
  function fatt(n) { var v = [], p = 2; while (n > 1) { if (n % p === 0) { var k = 0; while (n % p === 0) { n /= p; k++; } v.push([p, k]); } p++; } return v; }
  function ftex(v) { return v.map(function (f) { return f[0] + (f[1] > 1 ? "^{" + f[1] + "}" : ""); }).join("\\cdot "); }
  function daEsp(e) { return Math.pow(2, e[0]) * Math.pow(3, e[1]) * Math.pow(5, e[2]) * Math.pow(7, e[3]); }
  function genFfScomponi(r) {
    for (;;) {
      var n = daEsp([ri(r, 0, 4), ri(r, 0, 3), ri(r, 0, 2), ri(r, 0, 1)]), v = fatt(n);
      if (n < 60 || n > 2000 || v.length < 2) { continue; }
      return {
        testo: "Scomponi in fattori primi il numero $" + n + "$.",
        i1: "Parti dal più piccolo numero primo che lo divide. I criteri di divisibilità ti dicono subito se è $2$, $3$ o $5$.",
        i2: "Il primo passo è $" + n + ":" + v[0][0] + "=" + n / v[0][0] + "$. Ora ripeti con il quoziente, fino ad arrivare a $1$.",
        sol: "<p>$" + n + "=" + ftex(v) + "$.</p>",
        ans: { tipo: "fattori", n: n, fattori: v }
      };
    }
  }
  function genFfMcd(r) {
    for (;;) {
      var a = daEsp([ri(r, 1, 4), ri(r, 0, 2), ri(r, 0, 1), 0]), b = daEsp([ri(r, 0, 3), ri(r, 1, 3), ri(r, 0, 1), ri(r, 0, 1)]);
      var g = gcd(a, b), m = a / g * b;
      if (a < 24 || b < 24 || a > 400 || b > 400 || a === b || g < 4 || g === a || g === b) { continue; }
      return {
        testo: "Con la scomposizione in fattori primi, trova MCD e mcm di $" + a + "$ e $" + b + "$.",
        i1: "Scomponi i due numeri e scrivi i fattori uguali uno sotto l'altro.",
        i2: "$" + a + "=" + ftex(fatt(a)) + "$ e $" + b + "=" + ftex(fatt(b)) + "$. Per il MCD: solo i fattori comuni, con l'esponente più piccolo.",
        sol: "<p>MCD: $" + ftex(fatt(g)) + "=" + g + "$. mcm: $" + ftex(fatt(m)) + "=" + m + "$.</p>",
        ans: { tipo: "mcdf", a: a, b: b, mcd: g, mcm: m }
      };
    }
  }
  function genFfQuadrato(r) {
    for (;;) {
      var n = daEsp([ri(r, 0, 5), ri(r, 0, 4), ri(r, 0, 3), ri(r, 0, 1)]), v = fatt(n);
      var k = v.reduce(function (s, f) { return f[1] % 2 ? s * f[0] : s; }, 1);
      if (n < 12 || n > 1500 || k === 1 || k === n) { continue; }
      var q = n * k, radice = Math.round(Math.sqrt(q));
      return {
        testo: "Qual è il più piccolo numero per cui devi moltiplicare $" + n + "$ per ottenere un quadrato perfetto?",
        i1: "In un quadrato perfetto, che cosa succede agli esponenti della scomposizione?",
        i2: "$" + n + "=" + ftex(v) + "$. Quali esponenti sono dispari?",
        sol: "<p>Serve moltiplicare per $" + k + "$: $" + n + "\\cdot " + k + "=" + q + "=" + radice + "^{2}$.</p>",
        ans: { tipo: "quadrato", n: n, k: k }
      };
    }
  }
  // ---------------------------------------------------------------- espressioni con i numeri interi
  function nz(r, m) { return ri(r, 2, m) * pick(r, [1, -1]); }
  function genExSegni(r) {                    // a - b·(c - d)
    for (;;) {
      var a = nz(r, 20), b = ri(r, 2, 6), c = ri(r, 1, 9), d = ri(r, 2, 12), p = c - d, m = b * p, v = a - m;
      if (p >= 0 || v === 0) { continue; }
      var t = a + "-" + b + "\\cdot (" + c + "-" + d + ")";
      return {
        testo: "Calcola: $" + t + "$",
        i1: "Che cosa si calcola per primo: la sottrazione fuori, il prodotto o la parentesi?",
        i2: "La parentesi vale $" + p + "$. Ora viene la moltiplicazione: che segno ha?",
        sol: "<p>$" + t + "=" + a + "-" + b + "\\cdot (" + p + ")=" + a + "-(" + m + ")=" + a + "+" + (-m) + "=" + v + "$.</p>",
        ans: { tipo: "intero", valore: v }
      };
    }
  }
  function genExPotenze(r) {                  // (-a)^2 - b^2 · c + d : (-e)
    for (;;) {
      var a = ri(r, 2, 7), b = ri(r, 2, 5), c = ri(r, 2, 4), e = ri(r, 2, 6), q = ri(r, 2, 9), d = e * q;
      var v = a * a - b * b * c - q;
      if (v === 0) { continue; }
      var t = "(-" + a + ")^{2}-" + b + "^{2}\\cdot " + c + "+" + d + ":(-" + e + ")";
      return {
        testo: "Calcola: $" + t + "$",
        i1: "Prima le potenze. Attenzione: in $(-" + a + ")^{2}$ il meno è dentro la parentesi.",
        i2: "Dopo le potenze hai $" + a * a + "-" + b * b + "\\cdot " + c + "+" + d + ":(-" + e + ")$. Adesso prodotto e quoziente.",
        sol: "<p>$" + t + "=" + a * a + "-" + b * b + "\\cdot " + c + "+" + d + ":(-" + e + ")=" + a * a + "-" + b * b * c + "-" + q + "=" + v + "$.</p>",
        ans: { tipo: "intero", valore: v }
      };
    }
  }
  function genExQuadre(r) {                   // [a - (b - c)·d] : e
    for (;;) {
      var b = ri(r, 1, 6), c = ri(r, 7, 12), d = ri(r, 2, 5), e = pick(r, [2, 3, 4, 5, -2, -3, -4]), q = nz(r, 9);
      var p = b - c, m = p * d, dentro = q * e, a = dentro + m;
      if (a === 0 || Math.abs(a) > 60) { continue; }
      var es = e < 0 ? "(" + e + ")" : String(e);
      var t = "[" + a + "-(" + b + "-" + c + ")\\cdot " + d + "]:" + es;
      return {
        testo: "Calcola: $" + t + "$",
        i1: "Le parentesi si risolvono dalla più interna. Qual è?",
        i2: "La tonda vale $" + p + "$. Dentro la quadra viene prima il prodotto.",
        sol: "<p>$" + t + "=[" + a + "-(" + p + ")\\cdot " + d + "]:" + es + "=[" + a + "+" + (-m) + "]:" + es + "=" + (dentro < 0 ? "(" + dentro + ")" : dentro) + ":" + es + "=" + q + "$.</p>",
        ans: { tipo: "intero", valore: q }
      };
    }
  }

  // ---------------------------------------------------------------- frazioni e numeri razionali
  function fx(f) { return f.d === 1 ? String(f.n) : (f.n < 0 ? "-" : "") + "\\dfrac{" + Math.abs(f.n) + "}{" + f.d + "}"; }
  function fq(n, d) { return "\\dfrac{" + n + "}{" + d + "}"; }
  function propria(r, max) { for (;;) { var d = ri(r, 3, max), n = ri(r, 1, d - 1); if (gcd(n, d) === 1) { return { n: n, d: d }; } } }
  function qa(f) { return { tipo: "q", valore: [f.n, f.d] }; }
  function genFrSomma(r) {
    for (;;) {
      var a = propria(r, 12), b = propria(r, 12), meno = r() < 0.5, k = a.d / gcd(a.d, b.d) * b.d;
      var x = a.n * (k / a.d), y = b.n * (k / b.d), tot = meno ? x - y : x + y;
      if (a.d === b.d || k > 60 || tot === 0) { continue; }
      var s = meno ? "-" : "+", f = F(tot, k), t = fx(a) + s + fx(b);
      return { testo: "Calcola: $" + t + "$", i1: "I denominatori sono diversi. Qual è il loro minimo comune multiplo?",
        i2: "Il denominatore comune è $" + k + "$: trasforma le due frazioni prima di operare.",
        sol: "<p>$" + t + "=" + fq(x, k) + s + fq(y, k) + "=" + fq(tot, k) + (tot !== f.n ? "=" + fx(f) : "") + "$.</p>", ans: qa(f) };
    }
  }
  function genFrProdotto(r) {
    for (;;) {
      var a = propria(r, 12), b = propria(r, 12), div = r() < 0.5;
      var n = a.n * (div ? b.d : b.n), d = a.d * (div ? b.n : b.d), f = F(n, d);
      if (f.d === 1 || f.n === n) { continue; }
      var t = fx(a) + (div ? ":" : "\\cdot ") + fx(b);
      return { testo: "Calcola e semplifica: $" + t + "$", i1: div ? "Dividere per una frazione equivale a moltiplicare per un'altra frazione. Quale?" : "Prima di moltiplicare, guarda se puoi semplificare in croce.",
        i2: "Il prodotto, prima di semplificare, è $" + fq(n, d) + "$.",
        sol: "<p>$" + t + "=" + fq(n, d) + "=" + fx(f) + "$.</p>", ans: qa(f) };
    }
  }
  function genFrResto(r) {
    for (;;) {
      var a = propria(r, 6), b = propria(r, 6), tot = pick(r, [60, 90, 120, 150, 180, 240, 300]);
      var primo = tot * a.n / a.d, resto = tot - primo, secondo = resto * b.n / b.d, v = resto - secondo;
      if (primo % 1 || secondo % 1) { continue; }
      return { testo: "Un libro ha $" + tot + "$ pagine. Leggi $" + fx(a) + "$ del libro, poi $" + fx(b) + "$ delle pagine rimaste. Quante pagine mancano?",
        i1: "La seconda frazione si riferisce a tutto il libro o a ciò che resta?",
        i2: "Dopo la prima lettura restano $" + resto + "$ pagine.",
        sol: "<p>Prima lettura: $" + tot + "\\cdot " + fx(a) + "=" + primo + "$ pagine. Restano $" + tot + "-" + primo + "=" + resto + "$. Poi $" + resto + "\\cdot " + fx(b) + "=" + secondo + "$. Mancano $" + resto + "-" + secondo + "=" + v + "$ pagine.</p>",
        ans: { tipo: "resto", tot: tot, a: [a.n, a.d], b: [b.n, b.d], valore: v } };
    }
  }
  function genCfCoppia(r) {
    for (;;) {
      var a = propria(r, 12), b = propria(r, 12);
      if (a.d === b.d || a.n === b.n || a.n * b.d === b.n * a.d) { continue; }
      var x = a.n * b.d, y = b.n * a.d, s = x > y ? ">" : "<";
      return { testo: "Quale segno va tra $" + fx(a) + "$ e $" + fx(b) + "$?",
        i1: "Puoi portarle allo stesso denominatore, oppure fare i prodotti in croce.",
        i2: "I prodotti in croce sono $" + a.n + "\\cdot " + b.d + "$ e $" + b.n + "\\cdot " + a.d + "$.",
        sol: "<p>$" + a.n + "\\cdot " + b.d + "=" + x + "$ e $" + b.n + "\\cdot " + a.d + "=" + y + "$, quindi $" + fx(a) + s + fx(b) + "$.</p>",
        ans: { tipo: "cf", a: [a.n, a.d], b: [b.n, b.d], segno: s } };
    }
  }
  function genCfOrdina(r) {
    for (;;) {
      var v = [propria(r, 10), propria(r, 10), propria(r, 10)], k = v.reduce(function (m, f) { return m / gcd(m, f.d) * f.d; }, 1);
      var num = v.map(function (f) { return f.n * (k / f.d); });
      if (k > 90 || num[0] === num[1] || num[1] === num[2] || num[0] === num[2]) { continue; }
      var ord = v.slice().sort(cmp);
      return { testo: "Metti in ordine crescente: $" + v.map(fx).join(",\\quad ") + "$",
        i1: "Con tre frazioni conviene un denominatore comune a tutte.",
        i2: "Il denominatore comune è $" + k + "$.",
        sol: "<p>Con denominatore $" + k + "$ i numeratori sono, nell'ordine del testo, $" + num.join(",\\ ") + "$. Quindi $" + ord.map(fx).join("<") + "$.</p>",
        ans: { tipo: "ordina", v: v.map(function (f) { return [f.n, f.d]; }), ord: ord.map(function (f) { return [f.n, f.d]; }) } };
    }
  }
  function genCfMezzo(r) {
    for (;;) {
      var a = propria(r, 9), b = propria(r, 9);
      if (cmp(a, b) >= 0) { continue; }
      var m = F(a.n * b.d + b.n * a.d, 2 * a.d * b.d);
      return { testo: "Trova la frazione che sta esattamente a metà tra $" + fx(a) + "$ e $" + fx(b) + "$.",
        i1: "Il punto a metà tra due numeri è la loro media.", i2: "Somma le due frazioni e dividi per $2$.",
        sol: "<p>$\\left(" + fx(a) + "+" + fx(b) + "\\right):2=" + fx(m) + "$.</p>",
        ans: { tipo: "mezzo", a: [a.n, a.d], b: [b.n, b.d], valore: [m.n, m.d] } };
    }
  }
  function genDcTipo(r) {
    var d = pick(r, [4, 8, 20, 25, 40, 3, 9, 11, 6, 12, 15, 22, 30]), n; do { n = ri(r, 1, 40); } while (gcd(n, d) !== 1);
    var q = d; while (q % 2 === 0) { q /= 2; } while (q % 5 === 0) { q /= 5; }
    var tipo = q === 1 ? "limitato" : (q === d ? "periodico semplice" : "periodico misto");
    return { testo: "Senza fare la divisione: che tipo di numero decimale è $" + fq(n, d) + "$?",
      i1: "La frazione è già ridotta ai minimi termini. Scomponi il denominatore.",
      i2: "$" + d + "=" + ftex(fatt(d)) + "$. Quali fattori primi compaiono?",
      sol: "<p>$" + d + "=" + ftex(fatt(d)) + "$: il decimale è <strong>" + tipo + "</strong>.</p>",
      ans: { tipo: "dctipo", n: n, d: d, risposta: tipo } };
  }
  function genDcSemplice(r) {
    var i = ri(r, 0, 4), p; do { p = String(ri(r, 1, 98)); } while (p === "9" || p === "99" || (p.length === 2 && p[0] === p[1]));
    var num = parseInt(i + p, 10) - i, den = Math.pow(10, p.length) - 1, f = F(num, den);
    return { testo: "Scrivi come frazione ridotta il numero $" + i + "{,}\\overline{" + p + "}$.",
      i1: "Al numeratore: il numero senza virgola meno la parte che sta prima del periodo.",
      i2: "Il periodo ha " + p.length + (p.length > 1 ? " cifre" : " cifra") + ": al denominatore ci va $" + den + "$.",
      sol: "<p>$" + fq(parseInt(i + p, 10) + "-" + i, den) + "=" + fq(num, den) + (f.n !== num ? "=" + fx(f) : "") + "$.</p>",
      ans: { tipo: "gen", intero: i, anti: "", periodo: p, valore: [f.n, f.d] } };
  }
  function genDcMisto(r) {
    var i = ri(r, 0, 3), a = String(ri(r, 1, 8)), p; do { p = String(ri(r, 1, 8)); } while (p === a);
    var tutto = parseInt(i + a + p, 10), prima = parseInt(i + a, 10), num = tutto - prima, f = F(num, 90);
    return { testo: "Scrivi come frazione ridotta il numero $" + i + "{,}" + a + "\\overline{" + p + "}$.",
      i1: "C'è un antiperiodo: al numeratore si sottrae tutto ciò che sta prima del periodo.",
      i2: "Un $9$ per ogni cifra del periodo, uno $0$ per ogni cifra dell'antiperiodo.",
      sol: "<p>$" + fq(tutto + "-" + prima, 90) + "=" + fq(num, 90) + (f.n !== num ? "=" + fx(f) : "") + "$.</p>",
      ans: { tipo: "gen", intero: i, anti: a, periodo: p, valore: [f.n, f.d] } };
  }
  function genPnIntero(r) {
    var a = pick(r, [2, 3, 4, 5, 10, -2, -3, -5]), k = ri(r, 1, Math.abs(a) === 2 ? 5 : 3), v = F(1, Math.pow(a, k)), t = pb(a) + "^{-" + k + "}";
    return { testo: "Calcola: $" + t + "$", i1: "L'esponente negativo non rende negativo il risultato. Che cosa fa?",
      i2: "Scrivi il reciproco della base e cambia segno all'esponente.",
      sol: "<p>$" + t + "=\\left(" + fq(1, pb(a)) + "\\right)^{" + k + "}=" + fx(v) + "$.</p>", ans: qa(v) };
  }
  function genPnFrazione(r) {
    var a = propria(r, 6), k = ri(r, 1, 3), v = F(Math.pow(a.d, k), Math.pow(a.n, k)), t = "\\left(" + fx(a) + "\\right)^{-" + k + "}";
    return { testo: "Calcola: $" + t + "$", i1: "Qual è il reciproco della base?",
      i2: "Il reciproco è $" + fq(a.d, a.n) + "$; ora l'esponente è $" + k + "$.",
      sol: "<p>$" + t + "=\\left(" + fq(a.d, a.n) + "\\right)^{" + k + "}=" + fx(v) + "$.</p>", ans: qa(v) };
  }
  function genPnProprieta(r) {
    for (;;) {
      var a = pick(r, [2, 3, 5]), m = ri(r, -5, 5), n = ri(r, -5, 5), div = r() < 0.5, k = div ? m - n : m + n;
      if (!m || !n || (m > 0 && n > 0) || k === 0 || Math.abs(k) > 4) { continue; }
      var v = k > 0 ? F(Math.pow(a, k)) : F(1, Math.pow(a, -k)), s = div ? ":" : "\\cdot ", t = a + "^{" + m + "}" + s + a + "^{" + n + "}";
      return { testo: "Scrivi come una sola potenza e calcola: $" + t + "$",
        i1: "Le proprietà delle potenze valgono anche con esponenti negativi.",
        i2: "Gli esponenti si " + (div ? "sottraggono" : "sommano") + ": attenzione ai segni.",
        sol: "<p>$" + t + "=" + a + "^{" + k + "}=" + fx(v) + "$.</p>", ans: qa(v) };
    }
  }

  // ---------------------------------------------------------------- fisica: unità di misura e notazione scientifica
  // ans = { tipo: "mis", v: [numeratore, denominatore] della risposta, ... }: le uguaglianze nella soluzione sono controllate da sympy
  function dec(m, k) {                                   // m · 10^k (m intero) scritto in TeX senza errori di virgola
    var s = String(m), intero = s, dopo = "";
    if (k >= 0) { intero = s + new Array(k + 1).join("0"); }
    else { while (s.length <= -k) { s = "0" + s; } intero = s.slice(0, s.length + k); dopo = s.slice(s.length + k).replace(/0+$/, ""); }
    return intero + (dopo ? "{,}" + dopo : "");
  }
  function q10(m, k) { return k >= 0 ? [m * Math.pow(10, k), 1] : [m, Math.pow(10, -k)]; }
  function mant(r) { var c; do { c = ri(r, 11, 99); } while (c % 10 === 0); return c; }
  var PREF = [["km", "m", 3], ["cm", "m", -2], ["mm", "m", -3], ["µm", "m", -6], ["Mm", "m", 6], ["ms", "s", -3], ["µs", "s", -6], ["mg", "g", -3], ["kg", "g", 3]];
  function genSiPrefisso(r) {
    var p = pick(r, PREF), c = mant(r), k = p[2];
    return { testo: "Scrivi $" + dec(c, -1) + "$ " + p[0] + " in " + p[1] + ", in notazione scientifica.",
      i1: "Il prefisso è un fattore: quale potenza di dieci rappresenta?",
      i2: "$1$ " + p[0] + " equivale a $10^{" + k + "}$ " + p[1] + ".",
      sol: "<p>La misura vale $" + dec(c, -1) + "\\cdot 10^{" + k + "}$ " + p[1] + ".</p>",
      ans: { tipo: "mis", v: q10(c, k - 1), forma: "ns", k: k } };
  }
  function genSiArea(r) {
    var a = ri(r, 2, 9) * 10, b = ri(r, 2, 9) * 10, v = a * b;
    return { testo: "Un foglio è un rettangolo di lati $" + a + "$ cm e $" + b + "$ cm. Quanto vale l'area in metri quadrati?",
      i1: "Prima porta i due lati in metri, poi moltiplica.",
      i2: "I lati misurano $" + dec(a, -2) + "$ m e $" + dec(b, -2) + "$ m.",
      sol: "<p>$" + dec(a, -2) + "\\cdot " + dec(b, -2) + "=" + dec(v, -4) + "$, quindi l'area è $" + dec(v, -4) + "$ m².</p>",
      ans: { tipo: "mis", v: q10(v, -4), lati: [a, b] } };
  }
  function genSiSomma(r) {
    var km = ri(r, 1, 9), m = ri(r, 2, 9) * 50, tot = km * 1000 + m;
    return { testo: "Percorri $" + km + "$ km e poi altri $" + m + "$ m. Quanti metri hai fatto in tutto?",
      i1: "Si possono sommare solo misure scritte con la stessa unità.",
      i2: "$" + km + "$ km sono $" + km * 1000 + "$ m.",
      sol: "<p>$" + km * 1000 + "+" + m + "=" + tot + "$, quindi $" + tot + "$ m.</p>",
      ans: { tipo: "mis", v: [tot, 1], km: km, m: m } };
  }
  function genNsScrivi(r) {
    var c = mant(r), n = pick(r, [-7, -6, -5, -4, -3, -2, 3, 4, 5, 6, 7]), x = dec(c, n - 1);
    return { testo: "Scrivi in notazione scientifica il numero $" + x + "$.",
      i1: "La parte davanti alla potenza deve essere almeno $1$ e minore di $10$.",
      i2: "Conta di quanti posti si sposta la virgola per arrivare a $" + dec(c, -1) + "$.",
      sol: "<p>Il numero è $" + dec(c, -1) + "\\cdot 10^{" + n + "}$.</p>",
      ans: { tipo: "mis", v: q10(c, n - 1), forma: "ns", k: n } };
  }
  function genNsProdotto(r) {
    var a = ri(r, 2, 9), b = ri(r, 2, 9), m = ri(r, -6, 8), n = ri(r, -6, 8), p = a * b, alto = p >= 10, k = m + n + (alto ? 1 : 0);
    var fine = (alto ? dec(p, -1) : String(p)) + "\\cdot 10^{" + k + "}";
    return { testo: "Calcola e scrivi in notazione scientifica: $(" + a + "\\cdot 10^{" + m + "})\\cdot(" + b + "\\cdot 10^{" + n + "})$",
      i1: "Moltiplica fra loro i numeri e, a parte, le potenze di dieci.",
      i2: "Ottieni $" + p + "\\cdot 10^{" + (m + n) + "}$. La parte numerica è minore di $10$?",
      sol: "<p>$" + p + "\\cdot 10^{" + (m + n) + "}" + (alto ? "=" + fine : "") + "$.</p>",
      ans: { tipo: "mis", v: q10(p, m + n), forma: "ns", k: k, a: a, b: b, m: m, n: n } };
  }
  function genNsOrdine(r) {
    var c = mant(r), n = ri(r, -9, 12), o = c >= 50 ? n + 1 : n;
    return { testo: "Qual è l'ordine di grandezza di $" + dec(c, -1) + "\\cdot 10^{" + n + "}$?",
      i1: "Guarda la parte numerica: è minore di $5$ oppure no?",
      i2: c >= 50 ? "È almeno $5$: il numero è più vicino alla potenza di dieci successiva." : "È minore di $5$: si tiene la stessa potenza di dieci.",
      sol: "<p>L'ordine di grandezza è $10^{" + o + "}$.</p>",
      ans: { tipo: "ordine", c: c, n: n, o: o } };
  }

  function genIcSemi(r) {
    var m = ri(r, 80, 300), d = 2 * ri(r, 1, 6), mezzo = m + ri(r, 1, d - 1), t = [m + d, m, mezzo], e = d / 2;
    if (r() < 0.5) { t = [mezzo, m + d, m]; }
    return { testo: "Tre misure di un tempo: $" + t.map(function (x) { return dec(x, -1); }).join("$ s, $") + "$ s. Quanto vale la semidispersione?",
      i1: "Servono soltanto la misura più grande e la più piccola.",
      i2: "La più grande è $" + dec(m + d, -1) + "$ s, la più piccola $" + dec(m, -1) + "$ s.",
      sol: "<p>$(" + dec(m + d, -1) + "-" + dec(m, -1) + "):2=" + dec(e, -1) + "$, quindi $" + dec(e, -1) + "$ s.</p>",
      ans: { tipo: "mis", v: q10(e, -1), semi: t } };
  }
  function genIcRelativa(r) {
    var L = pick(r, [50, 100, 200]), p = pick(r, [1, 2, 4, 5]), e = dec(L * p, -2);
    return { testo: "Una lunghezza vale $(" + L + "\\pm " + e + ")$ cm. Qual è l'incertezza percentuale?",
      i1: "Prima l'incertezza relativa: incertezza diviso valore.",
      i2: "Calcola $" + e + ":" + L + "$ e poi moltiplica per $100$.",
      sol: "<p>$" + e + ":" + L + "\\cdot 100=" + p + "$, quindi l'incertezza è del $" + p + "$%.</p>",
      ans: { tipo: "mis", v: [p, 1], rel: [L * p, L * 100] } };
  }
  function genIcCifre(r) {
    var c = mant(r), forma = ri(r, 0, 2), s;
    if (forma === 0) { s = dec(c, -ri(r, 3, 5)); }                       // zeri iniziali
    else if (forma === 1) { s = ri(r, 2, 9) + "{,}" + ri(r, 1, 9) + "0"; } // zero finale dopo la virgola
    else { s = ri(r, 1, 9) + "0" + ri(r, 1, 9) + "{,}" + ri(r, 1, 9); }   // zero in mezzo
    var n = s.replace("{,}", "").replace(/^0+/, "").length;
    return { testo: "Quante cifre significative ha la misura $" + s + "$?",
      i1: "Gli zeri all'inizio servono solo a mettere la virgola al posto giusto.",
      i2: "Comincia a contare dalla prima cifra diversa da zero e arriva fino in fondo.",
      sol: "<p>Le cifre significative sono $" + n + "$.</p>",
      ans: { tipo: "cifre", s: s, n: n } };
  }
  var LUN = { km: 3, m: 0, dm: -1, cm: -2, mm: -3 };
  function genUmLunghezza(r) {
    var a, b; do { a = pick(r, Object.keys(LUN)); b = pick(r, Object.keys(LUN)); } while (a === b);
    var c = mant(r), k = LUN[a] - LUN[b], x = dec(c, -1), y = dec(c, k - 1);
    return { testo: "Quanto vale $" + x + "$ " + a + " in " + b + "?",
      i1: "L'unità di arrivo è più piccola o più grande? Il numero si muove al contrario.",
      i2: "$1$ " + a + " vale $10^{" + k + "}$ " + b + ".",
      sol: "<p>$" + x + "\\cdot 10^{" + k + "}=" + y + "$, quindi $" + y + "$ " + b + ".</p>",
      ans: { tipo: "mis", v: q10(c, k - 1), da: a, in_: b, c: c } };
  }
  function genUmArea(r) {
    var p = pick(r, [2, 3]), a, b; do { a = pick(r, ["m", "dm", "cm"]); b = pick(r, ["m", "dm", "cm"]); } while (a === b);
    var c = mant(r), k = (LUN[a] - LUN[b]) * p, x = dec(c, -1), y = dec(c, k - 1), s = p === 2 ? "²" : "³";
    return { testo: "Quanto vale $" + x + "$ " + a + s + " in " + b + s + "?",
      i1: "Con " + (p === 2 ? "le superfici" : "i volumi") + " il fattore delle lunghezze va elevato alla " + (p === 2 ? "seconda" : "terza") + ".",
      i2: "$1$ " + a + s + " vale $10^{" + k + "}$ " + b + s + ".",
      sol: "<p>$" + x + "\\cdot 10^{" + k + "}=" + y + "$, quindi $" + y + "$ " + b + s + ".</p>",
      ans: { tipo: "mis", v: q10(c, k - 1), da: a, in_: b, c: c, p: p } };
  }
  function genUmVelocita(r) {
    var n = ri(r, 2, 30), kmh = 18 * n, ms = 5 * n, avanti = r() < 0.5;
    return avanti
      ? { testo: "Converti $" + kmh + "$ km/h in m/s.", i1: "Un'ora ha $3600$ secondi e un chilometro $1000$ metri.",
          i2: "Si divide per $3{,}6$.", sol: "<p>$" + kmh + ":3{,}6=" + ms + "$, quindi $" + ms + "$ m/s.</p>", ans: { tipo: "mis", v: [ms, 1], vel: [kmh, ms] } }
      : { testo: "Converti $" + ms + "$ m/s in km/h.", i1: "In un'ora si fanno $3600$ volte i metri di un secondo.",
          i2: "Si moltiplica per $3{,}6$.", sol: "<p>$" + ms + "\\cdot 3{,}6=" + kmh + "$, quindi $" + kmh + "$ km/h.</p>", ans: { tipo: "mis", v: [kmh, 1], vel: [kmh, ms] } };
  }

  function genDe(r, che) {
    var d = pick(r, [5, 8, 12, 25, 27, 45, 79, 89]), V = 10 * ri(r, 2, 40), m = d * V / 10, ds = dec(d, -1);
    if (che === "d") {
      return { testo: "Un oggetto ha massa $" + m + "$ g e volume $" + V + "$ cm³. Qual è la sua densità?",
        i1: "La densità dice quanta massa c'è in ogni centimetro cubo.", i2: "Dividi la massa per il volume.",
        sol: "<p>$" + m + ":" + V + "=" + ds + "$, quindi $" + ds + "$ g/cm³.</p>", ans: { tipo: "mis", v: q10(d, -1), de: [m, V, d, che] } };
    }
    if (che === "m") {
      return { testo: "Un materiale ha densità $" + ds + "$ g/cm³. Che massa ne hanno $" + V + "$ cm³?",
        i1: "Ogni centimetro cubo ha la stessa massa.", i2: "Moltiplica la densità per il volume.",
        sol: "<p>$" + ds + "\\cdot " + V + "=" + m + "$, quindi $" + m + "$ g.</p>", ans: { tipo: "mis", v: [m, 1], de: [m, V, d, che] } };
    }
    return { testo: "Un pezzo di materiale con densità $" + ds + "$ g/cm³ ha massa $" + m + "$ g. Quale volume occupa?",
      i1: "Quanti centimetri cubi servono per arrivare a quella massa?", i2: "Dividi la massa per la densità.",
      sol: "<p>$" + m + ":" + ds + "=" + V + "$, quindi $" + V + "$ cm³.</p>", ans: { tipo: "mis", v: [V, 1], de: [m, V, d, che] } };
  }

  // ---------------------------------------------------------------- vettori
  var SCALARI = ["la massa", "il tempo", "la temperatura", "il volume", "la densità", "l'energia", "la lunghezza di un percorso", "l'area"];
  var VETTORI = ["lo spostamento", "la velocità", "la forza", "l'accelerazione", "il peso"];
  var CARD = ["est", "nord", "ovest", "sud"];
  function genSvTipo(r) {
    var v = pick(r, VETTORI), s = [], x;
    while (s.length < 3) { x = pick(r, SCALARI); if (s.indexOf(x) < 0) { s.push(x); } }
    var lista = s.slice(); lista.splice(ri(r, 0, 3), 0, v);
    return { testo: "Quale di queste è una grandezza vettoriale: " + lista.join(", ") + "?",
      i1: "Per quale non basta dire quanto vale?", i2: "Cerca quella per cui ha senso chiedere «verso dove?».",
      sol: "<p>La risposta è " + v + ": oltre al valore servono direzione e verso. Le altre sono scalari.</p>", ans: { tipo: "vet", quale: v, lista: lista } };
  }
  function genSvOpposto(r) {
    var m = ri(r, 2, 40), d = ri(r, 0, 3), o = (d + 2) % 4;
    return { testo: "Il vettore spostamento $\\overrightarrow{s}$ ha modulo $" + m + "$ m ed è diretto verso " + CARD[d] + ". Descrivi il vettore opposto.",
      i1: "Quale delle tre caratteristiche cambia?", i2: "Modulo e direzione restano uguali, il verso si inverte.",
      sol: "<p>Il vettore opposto ha modulo $" + m + "$ m, stessa direzione e verso " + CARD[o] + ".</p>", ans: { tipo: "vet", m: m, da: CARD[d], a: CARD[o] } };
  }
  function genSvSpostamento(r) {
    var a = ri(r, 20, 90), b = ri(r, 5, a - 5);
    return { testo: "Cammini per $" + a + "$ m verso est, poi torni indietro per $" + b + "$ m verso ovest. Quanta strada hai fatto e quanto vale lo spostamento?",
      i1: "La strada conta tutti i metri; lo spostamento guarda solo partenza e arrivo.", i2: "Per la strada somma, per lo spostamento sottrai.",
      sol: "<p>Strada: $" + a + "+" + b + "=" + (a + b) + "$ m. Spostamento: $" + a + "-" + b + "=" + (a - b) + "$ m verso est.</p>", ans: { tipo: "vet", a: a, b: b } };
  }
  function genSdLinea(r) {
    var a = ri(r, 5, 40), b = ri(r, 5, 40), opp = r() < 0.5;
    if (a === b) { a += 1; }
    var ris = opp ? Math.abs(a - b) : a + b, verso = opp && b > a ? "ovest" : "est";
    return { testo: "Due forze agiscono su un carrello: una di $" + a + "$ N verso est e una di $" + b + "$ N verso " + (opp ? "ovest" : "est") + ". Trova la forza risultante.",
      i1: "Le due forze stanno sulla stessa direzione: hanno lo stesso verso?", i2: "Stesso verso: somma. Versi opposti: sottrai e tieni il verso della maggiore.",
      sol: "<p>$" + (opp ? Math.max(a, b) + "-" + Math.min(a, b) : a + "+" + b) + "=" + ris + "$, quindi $" + ris + "$ N verso " + verso + ".</p>", ans: { tipo: "vet", a: a, b: opp ? -b : b, r: ris, verso: verso } };
  }
  function genSdPerpendicolari(r) {
    var t = pick(r, [[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [7, 24, 25], [12, 16, 20], [20, 21, 29]]), k = ri(r, 1, 3), s = r() < 0.5;
    var a = k * t[s ? 1 : 0], b = k * t[s ? 0 : 1], c = k * t[2];
    return { testo: "Cammini per $" + a + "$ m verso est e poi per $" + b + "$ m verso nord. Quanto vale il modulo dello spostamento totale?",
      i1: "Disegna i due tratti uno dopo l'altro: che figura si forma con la freccia dal punto di partenza all'arrivo?", i2: "È un triangolo rettangolo: usa il teorema di Pitagora.",
      sol: "<p>$\\sqrt{" + a + "^2+" + b + "^2}=\\sqrt{" + (c * c) + "}=" + c + "$, quindi $" + c + "$ m.</p>", ans: { tipo: "vet", a: a, b: b, r: c } };
  }
  function genSdDifferenza(r) {
    var a = ri(r, 5, 30), b = ri(r, 5, 30), opp = r() < 0.5;
    if (a === b) { a += 1; }
    var d = opp ? a + b : a - b, verso = d > 0 ? "est" : "ovest", m = Math.abs(d);
    return { testo: "Il vettore $\\overrightarrow{a}$ ha modulo $" + a + "$ ed è diretto verso est; $\\overrightarrow{b}$ ha modulo $" + b + "$ ed è diretto verso " + (opp ? "ovest" : "est") + ". Trova $\\overrightarrow{a}-\\overrightarrow{b}$.",
      i1: "Sottrarre un vettore vuol dire sommare il suo opposto.", i2: "Gira il verso di $\\overrightarrow{b}$, poi somma.",
      sol: "<p>L'opposto di $\\overrightarrow{b}$ va verso " + (opp ? "est" : "ovest") + ". Il risultato ha modulo $" + (opp ? a + "+" + b : Math.max(a, b) + "-" + Math.min(a, b)) + "=" + m + "$ e verso " + verso + ".</p>", ans: { tipo: "vet", a: a, b: opp ? -b : b, r: m, verso: verso } };
  }

  function d1t(x) { var s = (Math.round(x * 10) / 10).toFixed(1).replace(/\.0$/, ""); return s.replace(".", "{,}"); }
  function genScAngolo(r) {
    var m = 2 * ri(r, 3, 40), g = pick(r, [30, 60]), meta = m / 2, altro = meta * Math.sqrt(3);
    var x = g === 60 ? String(meta) : d1t(altro), y = g === 30 ? String(meta) : d1t(altro);
    return { testo: "Un vettore ha modulo $" + m + "$ e forma un angolo di $" + g + "^\\circ$ con l'asse $x$. Trova le due componenti.",
      i1: "In un triangolo con angoli di $30^\\circ$ e $60^\\circ$ un cateto è metà dell'ipotenusa.", i2: "$a_x=a\\cos\\theta$ e $a_y=a\\sin\\theta$.",
      sol: "<p>$a_x" + (g === 60 ? "=" : "\\approx ") + x + "$ e $a_y" + (g === 30 ? "=" : "\\approx ") + y + "$.</p>", ans: { tipo: "comp", m: m, g: g } };
  }
  var TERNE = [[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [7, 24, 25], [12, 16, 20], [20, 21, 29]];
  function genScModulo(r) {
    var t = pick(r, TERNE), sx = pick(r, [1, -1]), sy = pick(r, [1, -1]), x = sx * t[0], y = sy * t[1];
    return { testo: "Le componenti di un vettore sono $a_x=" + x + "$ e $a_y=" + y + "$. Quanto vale il suo modulo?",
      i1: "Le due componenti sono i cateti di un triangolo rettangolo.", i2: "Eleva al quadrato, somma ed estrai la radice: i segni meno spariscono.",
      sol: "<p>$a=\\sqrt{" + t[0] + "^2+" + t[1] + "^2}=" + t[2] + "$.</p>", ans: { tipo: "comp", x: x, y: y, r: t[2] } };
  }
  function genScSomma(r) {
    var v = [ri(r, -9, 9), ri(r, -9, 9), ri(r, -9, 9), ri(r, -9, 9)], par = function (n) { return n < 0 ? "(" + n + ")" : String(n); };
    return { testo: "$\\overrightarrow{a}$ ha componenti $(" + v[0] + ";" + v[1] + ")$ e $\\overrightarrow{b}$ ha componenti $(" + v[2] + ";" + v[3] + ")$. Trova le componenti della somma.",
      i1: "Le componenti lungo lo stesso asse si possono sommare come numeri.", i2: "Somma le prime tra loro e le seconde tra loro, con i segni.",
      sol: "<p>$s_x=" + v[0] + "+" + par(v[2]) + "=" + (v[0] + v[2]) + "$ e $s_y=" + v[1] + "+" + par(v[3]) + "=" + (v[1] + v[3]) + "$.</p>", ans: { tipo: "comp", v: v } };
  }
  function genPrScalare(r) {
    var a = 2 * ri(r, 1, 10), b = ri(r, 2, 12), g = pick(r, [0, 60, 90, 120, 180]), c = { 0: 2, 60: 1, 90: 0, 120: -1, 180: -2 }[g], p = a * b * c / 2;
    return { testo: "Due vettori hanno moduli $a=" + a + "$ e $b=" + b + "$ e formano un angolo di $" + g + "^\\circ$. Calcola il prodotto scalare.",
      i1: "Il risultato è un numero, e dipende dal coseno dell'angolo.", i2: "$\\overrightarrow{a}\\cdot\\overrightarrow{b}=ab\\cos\\theta$.",
      sol: "<p>$" + a + "\\cdot " + b + "\\cdot\\cos " + g + "^\\circ=" + p + "$.</p>", ans: { tipo: "prod", a: a, b: b, g: g, r: p } };
  }
  function genPrVettoriale(r) {
    var a = 2 * ri(r, 1, 10), b = ri(r, 2, 12), g = pick(r, [30, 90, 150]), p = g === 90 ? a * b : a * b / 2;
    return { testo: "Due vettori hanno moduli $a=" + a + "$ e $b=" + b + "$ e formano un angolo di $" + g + "^\\circ$. Qual è il modulo del prodotto vettoriale?",
      i1: "Pensa all'area del parallelogramma che ha i due vettori come lati.", i2: "Il modulo è $ab\\sin\\theta$.",
      sol: "<p>$" + a + "\\cdot " + b + "\\cdot\\sin " + g + "^\\circ=" + p + "$.</p>", ans: { tipo: "prod", a: a, b: b, g: g, r: p } };
  }
  function genPrLavoro(r) {
    var F = 2 * ri(r, 5, 60), s = ri(r, 2, 20), g = pick(r, [0, 60, 90, 180]), c = { 0: 2, 60: 1, 90: 0, 180: -2 }[g], L = F * s * c / 2;
    return { testo: "Una forza di $" + F + "$ N agisce su un oggetto che si sposta di $" + s + "$ m. L'angolo tra forza e spostamento è di $" + g + "^\\circ$. Quanto lavoro compie?",
      i1: "Il lavoro è il prodotto scalare tra forza e spostamento.", i2: "$L=Fs\\cos\\theta$.",
      sol: "<p>$" + F + "\\cdot " + s + "\\cdot\\cos " + g + "^\\circ=" + L + "$, quindi $" + L + "$ J.</p>", ans: { tipo: "prod", a: F, b: s, g: g, r: L } };
  }

  // ---------------------------------------------------------------- percentuali e proporzioni
  var PERC = [5, 10, 15, 20, 25, 30, 40, 60, 75];
  function genPcParte(r) {
    var p = pick(r, PERC), n = 20 * ri(r, 2, 40), x = p * n / 100;
    return { testo: "Quanto vale il $" + p + "\\%$ di $" + n + "$?", i1: "Per cento significa «ogni cento».", i2: "Moltiplica per la percentuale e dividi per $100$.",
      sol: "<p>$" + n + "\\cdot " + p + ":100=" + x + "$.</p>", ans: { tipo: "pp", p: p, n: n, x: x } };
  }
  function genPcIntero(r) {
    var p = pick(r, PERC), n = 20 * ri(r, 2, 40), x = p * n / 100;
    return { testo: "$" + x + "$ è il $" + p + "\\%$ di quale numero?", i1: "Questa volta conosci la parte e cerchi l'intero.", i2: "Moltiplica la parte per $100$ e dividi per la percentuale.",
      sol: "<p>$" + x + "\\cdot 100:" + p + "=" + n + "$.</p>", ans: { tipo: "pp", p: p, n: n, x: x } };
  }
  function genPcSconto(r) {
    var p = pick(r, PERC), n = 20 * ri(r, 2, 30), s = p * n / 100;
    return { testo: "Un articolo costa $" + n + "$ euro ed è scontato del $" + p + "\\%$. Quanto lo paghi?", i1: "Lo sconto è una parte del prezzo che non paghi.", i2: "Calcola lo sconto e toglilo dal prezzo.",
      sol: "<p>Sconto: $" + n + "\\cdot " + p + ":100=" + s + "$ euro. Paghi $" + n + "-" + s + "=" + (n - s) + "$ euro.</p>", ans: { tipo: "pp", p: p, n: n, x: s } };
  }
  function genPpQuarto(r) {
    var a = ri(r, 2, 12), b = ri(r, 2, 12), k = ri(r, 2, 9), c = a * k, d = b * k;
    return { testo: "Trova $x$ nella proporzione $" + a + ":" + b + "=" + c + ":x$.", i1: "Il prodotto dei medi è uguale a quello degli estremi.", i2: "Moltiplica i medi e dividi per l'estremo che conosci.",
      sol: "<p>$x=" + b + "\\cdot " + c + ":" + a + "=" + d + "$.</p>", ans: { tipo: "pp", a: a, b: b, c: c, x: d } };
  }
  function genPpMedio(r) {
    var m = ri(r, 1, 6), n = m + ri(r, 1, 6), k = ri(r, 1, 3), a = k * m * m, b = k * n * n, x = k * m * n;
    return { testo: "Trova il valore positivo di $x$ nella proporzione $" + a + ":x=x:" + b + "$.", i1: "I due medi sono uguali: che cosa diventa il loro prodotto?", i2: "$x^2$ è il prodotto degli estremi: estrai la radice.",
      sol: "<p>$x=\\sqrt{" + a + "\\cdot " + b + "}=" + x + "$.</p>", ans: { tipo: "pp", a: a, b: b, x: x } };
  }
  function genPpComporre(r) {
    var a = ri(r, 1, 7), b = ri(r, a + 1, 9), k = ri(r, 2, 12), S = (a + b) * k, x = a * k;
    return { testo: "Due numeri hanno somma $" + S + "$ e stanno tra loro come $" + a + "$ a $" + b + "$. Quali sono?", i1: "Scrivi $x:y=" + a + ":" + b + "$ e usa la proprietà del comporre.", i2: "$(x+y):x=(" + a + "+" + b + "):" + a + "$.",
      sol: "<p>$x=" + S + "\\cdot " + a + ":" + (a + b) + "=" + x + "$ e $y=" + S + "-" + x + "=" + (S - x) + "$.</p>", ans: { tipo: "pp", a: a, b: b, S: S, x: x } };
  }

  // ---------------------------------------------------------------- rapporti e grandezze proporzionali
  function genGpRapporto(r) {
    var m = ri(r, 2, 9), cm = 5 * ri(r, 2, 18), a = m * 100, d = gcd(a, cm);
    return { testo: "Scrivi nella forma più semplice il rapporto tra $" + m + "$ m e $" + cm + "$ cm.", i1: "Per fare un rapporto le due lunghezze devono avere la stessa unità.", i2: "Trasforma i metri in centimetri, poi semplifica.",
      sol: "<p>$" + m + "$ m sono $" + a + "$ cm. Il rapporto è $" + a + ":" + cm + "=" + (a / d) + ":" + (cm / d) + "$.</p>", ans: { tipo: "gp", m: m, cm: cm, p: a / d, q: cm / d } };
  }
  function genGpDiretta(r) {
    var n = ri(r, 2, 9), u = ri(r, 2, 15), k = ri(r, 2, 12);
    if (k === n) { k += 1; }
    return { testo: "$" + n + "$ quaderni uguali costano $" + (n * u) + "$ euro. Quanto costano $" + k + "$ quaderni?", i1: "Il doppio dei quaderni costa il doppio.", i2: "Trova il prezzo di uno solo, poi moltiplica.",
      sol: "<p>Uno costa $" + (n * u) + ":" + n + "=" + u + "$ euro; $" + k + "$ costano $" + u + "\\cdot " + k + "=" + (u * k) + "$ euro.</p>", ans: { tipo: "gp", n: n, u: u, k: k, x: u * k } };
  }
  function genGpInversa(r) {
    var o1 = ri(r, 2, 8), o2 = ri(r, 2, 8), f = ri(r, 1, 4);
    if (o1 === o2) { o2 += 1; }
    var g1 = o2 * f, g2 = o1 * f;
    return { testo: "$" + o1 + "$ operai, che lavorano allo stesso ritmo, finiscono un lavoro in $" + g1 + "$ giorni. Quanti giorni impiegano $" + o2 + "$ operai?", i1: "Più operai ci sono, meno giorni servono: che cosa resta costante?", i2: "Il prodotto tra operai e giorni è lo stesso nei due casi.",
      sol: "<p>$" + o1 + "\\cdot " + g1 + "=" + (o1 * g1) + "$ giornate di lavoro; $" + (o1 * g1) + ":" + o2 + "=" + g2 + "$ giorni.</p>", ans: { tipo: "gp", o1: o1, o2: o2, g1: g1, x: g2 } };
  }

  // ---------------------------------------------------------------- insiemi
  function graf(v) { return v.length ? "\\{" + v.join(";\\,") + "\\}" : "\\emptyset"; }
  function genIsElenco(r) {
    var k = ri(r, 2, 7), n = k * ri(r, 3, 7) + ri(r, 1, k - 1), v = [], x;
    for (x = k; x < n; x += k) { v.push(x); }
    return { testo: "Scrivi per elencazione l'insieme dei multipli di $" + k + "$ maggiori di $0$ e minori di $" + n + "$.", i1: "Conta a salti, partendo dal primo multiplo.", i2: "Fermati prima di superare il limite.",
      sol: "<p>$" + graf(v) + "$</p>", ans: { tipo: "ins", k: k, n: n, v: v } };
  }
  var PAROLE = ["matematica", "insieme", "elemento", "geometria", "algebra", "teorema", "equazione", "frazione", "banana", "cassetta", "settembre", "mississippi"];
  function genIsLettere(r) {
    var w = pick(r, PAROLE), v = [];
    w.split("").forEach(function (c) { if (v.indexOf(c) < 0) { v.push(c); } });
    return { testo: "Quanti elementi ha l'insieme delle lettere della parola «" + w + "»?", i1: "In un insieme ogni elemento compare una volta sola.", i2: "Scorri la parola e segna solo le lettere nuove.",
      sol: "<p>L'insieme è $" + graf(v.map(function (c) { return "\\text{" + c + "}"; })) + "$: ha $" + v.length + "$ elementi.</p>", ans: { tipo: "ins", w: w, q: v.length } };
  }
  function genIsSotto(r) {
    var n = ri(r, 1, 7), base = pick(r, [1, 10, 20, 30, 50]), v = [], i;
    for (i = 0; i < n; i++) { v.push(base + 3 * i); }
    return { testo: "Quanti sono i sottoinsiemi di $A=" + graf(v) + "$?", i1: "Per ogni elemento hai due scelte: prenderlo oppure no.", i2: "Moltiplica $2$ per se stesso tante volte quanti sono gli elementi. Conta anche l'insieme vuoto e $A$.",
      sol: "<p>$2^{" + n + "}=" + Math.pow(2, n) + "$ sottoinsiemi.</p>", ans: { tipo: "ins", n: n, v: v, q: Math.pow(2, n) } };
  }
  function coppiaInsiemi(r) {
    var A, B, x;
    do {
      A = []; B = [];
      for (x = 1; x <= 12; x++) { if (r() < 0.38) { A.push(x); } if (r() < 0.38) { B.push(x); } }
    } while (A.length < 3 || B.length < 3 || A.length > 6 || B.length > 6);
    return [A, B];
  }
  function genUi(r, che) {
    var c = coppiaInsiemi(r), A = c[0], B = c[1], v = [], x;
    for (x = 1; x <= 12; x++) {
      var a = A.indexOf(x) >= 0, b = B.indexOf(x) >= 0;
      if (che === "u" ? a || b : che === "i" ? a && b : a && !b) { v.push(x); }
    }
    var nome = che === "u" ? "A\\cup B" : che === "i" ? "A\\cap B" : "A\\setminus B";
    return { testo: "Dati $A=" + graf(A) + "$ e $B=" + graf(B) + "$, trova $" + nome + "$.",
      i1: che === "u" ? "Servono gli elementi che stanno in almeno uno dei due." : che === "i" ? "Servono gli elementi che stanno in tutti e due." : "Parti da $A$ e togli quello che sta anche in $B$.",
      i2: che === "u" ? "Scrivi tutto $A$, poi aggiungi di $B$ solo ciò che manca." : "Scorri gli elementi di $A$ uno alla volta e controlla se compaiono in $B$.",
      sol: "<p>$" + nome + "=" + graf(v) + "$</p>", ans: { tipo: "ins", A: A, B: B, v: v } };
  }

  // ---------------------------------------------------------------- forza peso e forza elastica
  function genFp(r, che) {
    var m = ri(r, 2, 90), g = che === "luna" ? 16 : 98, P = dec(m * g, -1), gs = dec(g, -1), ans = { tipo: "forza", m: m, g: g };
    if (che === "massa") {
      return { testo: "Sulla Terra un oggetto pesa $" + P + "$ N. Qual è la sua massa? Usa $g=9{,}8$ N/kg.", i1: "Il peso è la massa moltiplicata per $g$.", i2: "Per tornare alla massa fai l'operazione inversa.",
        sol: "<p>$" + P + ":" + gs + "=" + m + "$, quindi $" + m + "$ kg.</p>", ans: ans };
    }
    return { testo: "Quanto pesa " + (che === "luna" ? "sulla Luna ($g=1{,}6$ N/kg)" : "sulla Terra ($g=9{,}8$ N/kg)") + " un oggetto di massa $" + m + "$ kg?", i1: "La massa è la stessa ovunque; cambia $g$.", i2: "Moltiplica la massa per $g$.",
      sol: "<p>$" + m + "\\cdot " + gs + "=" + P + "$, quindi $" + P + "$ N.</p>", ans: ans };
  }
  function genHk(r, che) {
    var k = 20 * ri(r, 1, 20), cm = 5 * ri(r, 1, 8), F = k * cm / 100, m = dec(cm, -2), Fs = dec(k * cm, -2), ans = { tipo: "forza", k: k, cm: cm };
    if (che === "F") {
      return { testo: "Una molla ha costante $k=" + k + "$ N/m. Quale forza serve per allungarla di $" + cm + "$ cm?", i1: "Controlla le unità: la costante è in newton al metro.", i2: "Trasforma i centimetri in metri, poi moltiplica per $k$.",
        sol: "<p>$" + k + "\\cdot " + m + "=" + Fs + "$, quindi $" + Fs + "$ N.</p>", ans: ans };
    }
    if (che === "k") {
      return { testo: "Una forza di $" + Fs + "$ N allunga una molla di $" + cm + "$ cm. Quanto vale la costante elastica?", i1: "La costante dice quanti newton servono per ogni metro.", i2: "Dividi la forza per l'allungamento in metri.",
        sol: "<p>$" + Fs + ":" + m + "=" + k + "$, quindi $" + k + "$ N/m.</p>", ans: ans };
    }
    return { testo: "Una molla con $k=" + k + "$ N/m è tirata con $" + Fs + "$ N. Di quanto si allunga, in centimetri?", i1: "Più la molla è rigida, meno si allunga.", i2: "Dividi la forza per $k$: ottieni metri.",
      sol: "<p>$" + Fs + ":" + k + "=" + m + "$ m, cioè $" + cm + "$ cm.</p>", ans: ans };
  }

  // ---------------------------------------------------------------- logica: connettivi e quantificatori
  var LG_PROP = ["$7$ è un numero primo", "Roma è in Italia", "$10$ è dispari", "un triangolo ha quattro lati", "$3$ è maggiore di $8$", "il quadrato di $5$ è $25$"];
  var LG_NON = ["chiudi la porta", "che ore sono?", "che bella giornata!", "$x$ è maggiore di $2$", "la matematica è bella", "forse domani piove?"];
  function genLgFrase(r) {
    var p = pick(r, LG_PROP), v = [], x;
    while (v.length < 3) { x = pick(r, LG_NON); if (v.indexOf(x) < 0) { v.push(x); } }
    var lista = v.slice(); lista.splice(ri(r, 0, 3), 0, p);
    return { testo: "Quale di queste frasi è una proposizione logica: " + lista.map(function (s) { return "«" + s + "»"; }).join(", ") + "?",
      i1: "Per quale si può dire con certezza «è vera» oppure «è falsa»?", i2: "Scarta domande, ordini, opinioni e frasi con una lettera senza valore.",
      sol: "<p>La proposizione è «" + p + "»: ha un valore di verità preciso.</p>", ans: { tipo: "log", p: p, lista: lista } };
  }
  function genLgValore(r) {
    var p = r() < 0.5, q = r() < 0.5, op = pick(r, ["e", "o", "ne", "no"]), V = function (b) { return b ? "vera" : "falsa"; };
    var tex = { e: "p\\land q", o: "p\\lor q", ne: "\\lnot p\\land q", no: "p\\lor\\lnot q" }[op];
    var res = { e: p && q, o: p || q, ne: !p && q, no: p || !q }[op];
    return { testo: "Sapendo che $p$ è " + V(p) + " e $q$ è " + V(q) + ", stabilisci il valore di $" + tex + "$.", i1: "Calcola prima le eventuali negazioni.", i2: "«E» vuole entrambe vere; «o» ne vuole almeno una.",
      sol: "<p>$" + tex + "$ è " + V(res) + ".</p>", ans: { tipo: "log", p: p, q: q, op: op, r: res } };
  }
  function genLgNega(r) {
    var a = ri(r, -5, 8), b = a + ri(r, 1, 9), e = r() < 0.5;
    var frase = e ? "x>" + a + "\\ \\text{e}\\ x<" + b : "x\\le " + a + "\\ \\text{oppure}\\ x\\ge " + b;
    var neg = e ? "x\\le " + a + "\\ \\text{oppure}\\ x\\ge " + b : "x>" + a + "\\ \\text{e}\\ x<" + b;
    return { testo: "Scrivi la negazione di: $" + frase + "$.", i1: "Negando, «e» diventa «oppure» e viceversa.", i2: "La negazione di $>$ è $\\le$, quella di $<$ è $\\ge$.",
      sol: "<p>La negazione è $" + neg + "$.</p>", ans: { tipo: "log", a: a, b: b, e: e } };
  }
  function genQnVero(r) {
    var k = pick(r, [2, 3, 5]), ogni = r() < 0.5, A = [], x;
    while (A.length < 4) { x = r() < 0.65 ? k * ri(r, 1, 9) : ri(r, 1, 40); if (A.indexOf(x) < 0) { A.push(x); } }
    var si = A.filter(function (n) { return n % k === 0; }), no = A.filter(function (n) { return n % k !== 0; }), res = ogni ? !no.length : !!si.length;
    var motivo = ogni ? (res ? "tutti gli elementi lo sono" : "il controesempio è $" + no[0] + "$") : (res ? "un esempio è $" + si[0] + "$" : "nessun elemento lo è");
    return { testo: "Sia $A=\\{" + A.join(";\\,") + "\\}$. È vera la frase «" + (ogni ? "ogni elemento di $A$ è" : "esiste un elemento di $A$ che è") + " multiplo di $" + k + "$»?",
      i1: ogni ? "Per smentire un «ogni» basta un caso contrario." : "Per confermare un «esiste» basta un caso.", i2: "Controlla gli elementi uno alla volta.",
      sol: "<p>La frase è " + (res ? "vera" : "falsa") + ": " + motivo + ".</p>", ans: { tipo: "log", k: k, ogni: ogni, A: A, r: res } };
  }
  var QN_COPPIE = [["gli studenti della classe", "hanno la bici", "ha la bici"], ["i gatti del cortile", "sono neri", "è nero"], ["i negozi della via", "sono aperti", "è aperto"], ["i libri dello scaffale", "sono gialli", "è giallo"], ["le finestre della casa", "sono chiuse", "è chiusa"]];
  function genQnFrase(r) {
    var c = pick(r, QN_COPPIE), tutti = r() < 0.5, art = c[0].indexOf("le ") === 0 ? "Tutte " : "Tutti ";
    var uno = c[0].indexOf("le ") === 0 ? "almeno una tra " : "almeno uno tra ";
    var ness = c[0].indexOf("le ") === 0 ? "nessuna tra " : "nessuno tra ";
    var frase = tutti ? art + c[0] + " " + c[1] : uno.charAt(0).toUpperCase() + uno.slice(1) + c[0] + " " + c[2];
    var neg = tutti ? uno + c[0] + " non " + c[2] : ness + c[0] + " " + c[2];
    return { testo: "Nega la frase: «" + frase + "».", i1: "Che cosa deve succedere perché la frase sia falsa?", i2: tutti ? "La negazione di «tutti» è «almeno uno non»." : "La negazione di «almeno uno» è «nessuno».",
      sol: "<p>La negazione è: «" + neg + "».</p>", ans: { tipo: "log", c: c, tutti: tutti, neg: neg } };
  }
  function genQnSimboli(r) {
    var a = ri(r, 0, 20), ogni = r() < 0.5, op = pick(r, [[">", "\\le "], ["<", "\\ge "]]);
    var q1 = ogni ? "\\forall" : "\\exists", q2 = ogni ? "\\exists" : "\\forall";
    return { testo: "Nega la proposizione $" + q1 + "\\, x\\in\\mathbb{N},\\ x" + op[0] + a + "$.", i1: "Il quantificatore cambia nell'altro.", i2: "Anche la proprietà va negata.",
      sol: "<p>La negazione è $" + q2 + "\\, x\\in\\mathbb{N},\\ x" + op[1] + a + "$.</p>", ans: { tipo: "log", a: a, ogni: ogni, op: op[0] } };
  }

  // ---------------------------------------------------------------- forze: attrito e reazioni vincolari
  function genAt(r, che) {
    var m = ri(r, 2, 40), mu = ri(r, 2, 8), F = mu * m * 98 / 100, M = num(mu / 10, 1);
    var testo = che === "coeff" ? "Per far partire una cassa di $" + m + "\\ \\text{kg}$ ferma su un pavimento orizzontale serve una spinta di almeno $" + num(F, 2) + "\\ \\text{N}$. Quanto vale il coefficiente di attrito statico?"
      : "Una cassa di $" + m + "\\ \\text{kg}$ " + (che === "max" ? "è ferma" : "scivola") + " su un pavimento orizzontale con coefficiente di attrito " + (che === "max" ? "statico" : "dinamico") + " $" + M + "$. Quanto vale " + (che === "max" ? "l'attrito statico massimo" : "l'attrito dinamico") + "?";
    var sol = che === "coeff" ? "<p>$\\mu_s=\\dfrac{" + num(F, 2) + "}{" + m + "\\cdot 9{,}8}=" + M + "$</p>" : "<p>$F=" + M + "\\cdot " + m + "\\cdot 9{,}8=" + num(F, 2) + "\\ \\text{N}$</p>";
    return { testo: testo, i1: "Su un piano orizzontale la reazione ha l'intensità del peso, $m\\cdot g$.", i2: che === "coeff" ? "Dividi la spinta per la reazione del piano." : "Moltiplica il coefficiente per la reazione del piano.",
      sol: sol, ans: { tipo: "forza2", m: m, mu: mu, F: F } };
  }
  function genRvTavolo(r) {
    var m = ri(r, 3, 30), su = r() < 0.5, F = ri(r, 2, Math.floor(m * 9)), N = (m * 98 + (su ? -F : F) * 10) / 10;
    return { testo: "Una scatola di $" + m + "\\ \\text{kg}$ è appoggiata su un tavolo e viene " + (su ? "tirata verso l'alto" : "premuta verso il basso") + " con $" + F + "\\ \\text{N}$. Quanto vale la reazione del tavolo?",
      i1: "Calcola il peso e disegna tutte le forze verticali.", i2: "Le forze verso l'alto pareggiano quelle verso il basso.",
      sol: "<p>$N=" + m + "\\cdot 9{,}8" + (su ? "-" : "+") + F + "=" + num(N, 1) + "\\ \\text{N}$</p>", ans: { tipo: "forza2", m: m, su: su, F: F, N: N } };
  }
  function genRvFili(r) {
    var m = ri(r, 2, 60), n = pick(r, [2, 4]), T = m * 98 / 10 / n;
    return { testo: "Un'insegna di $" + m + "\\ \\text{kg}$ è appesa a $" + n + "$ cavi verticali uguali, disposti in modo simmetrico. Quanto vale la tensione di ciascun cavo?",
      i1: "Tutti i cavi insieme reggono il peso.", i2: "Cavi uguali e simmetrici si dividono il peso in parti uguali.",
      sol: "<p>$T=\\dfrac{" + m + "\\cdot 9{,}8}{" + n + "}=" + num(T, 2) + "\\ \\text{N}$</p>", ans: { tipo: "forza2", m: m, n: n, T: T } };
  }
  function genRvMassa(r) {
    var m = ri(r, 2, 90), N = m * 98 / 10;
    return { testo: "Il piano orizzontale che regge un oggetto fermo esercita su di esso una reazione di $" + num(N, 1) + "\\ \\text{N}$. Nessun'altra forza agisce, oltre al peso. Qual è la massa?",
      i1: "In equilibrio la reazione pareggia il peso.", i2: "Dal peso alla massa si divide per $g$.",
      sol: "<p>$m=\\dfrac{" + num(N, 1) + "}{9{,}8}=" + m + "\\ \\text{kg}$</p>", ans: { tipo: "forza2", m: m, N: N } };
  }

  // ---------------------------------------------------------------- forze: equilibrio del punto e piano inclinato
  var TERNE = [[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [20, 21, 29]];
  function genPmPerp(r) {
    var t = pick(r, TERNE), k = ri(r, 1, 6), a = t[0] * k, b = t[1] * k, c = t[2] * k;
    return { testo: "Su un anello agiscono due forze perpendicolari di $" + a + "\\ \\text{N}$ e $" + b + "\\ \\text{N}$. Quale intensità deve avere la terza forza che lo tiene in equilibrio?",
      i1: "Trova prima la risultante delle due.", i2: "Con forze perpendicolari si usa il teorema di Pitagora.",
      sol: "<p>$F=\\sqrt{" + a + "^2+" + b + "^2}=" + c + "\\ \\text{N}$</p>", ans: { tipo: "forza3", a: a, b: b, v: c } };
  }
  function genPmLinea(r) {
    var a = ri(r, 10, 80), b = ri(r, 5, 60), c = ri(r, 1, a + b - 1);
    return { testo: "Su un punto agiscono, lungo la stessa retta, $" + a + "\\ \\text{N}$ e $" + b + "\\ \\text{N}$ verso destra e $" + c + "\\ \\text{N}$ verso sinistra. Quanto deve valere la forza verso sinistra da aggiungere per avere equilibrio?",
      i1: "Somma separatamente le forze nei due versi.", i2: "In equilibrio le due somme sono uguali.",
      sol: "<p>$F=" + a + "+" + b + "-" + c + "=" + (a + b - c) + "\\ \\text{N}$</p>", ans: { tipo: "forza3", a: a, b: b, c: c, v: a + b - c } };
  }
  function genPmCateto(r) {
    var t = pick(r, TERNE), k = ri(r, 1, 6), a = t[0] * k, b = t[1] * k, c = t[2] * k;
    return { testo: "Un punto è in equilibrio sotto tre forze. Due sono perpendicolari tra loro, una vale $" + a + "\\ \\text{N}$, e la terza vale $" + c + "\\ \\text{N}$. Quanto vale la forza mancante?",
      i1: "La terza forza ha la stessa intensità della risultante delle due perpendicolari.", i2: "La risultante è l'ipotenusa: cerchi un cateto.",
      sol: "<p>$F=\\sqrt{" + c + "^2-" + a + "^2}=" + b + "\\ \\text{N}$</p>", ans: { tipo: "forza3", a: a, c: c, v: b } };
  }
  var RAMPE = [[3, 4, 5], [4, 3, 5], [7, 24, 25], [24, 7, 25]];
  function genPi(r, che) {
    var t = pick(r, RAMPE), k = ri(r, 1, 4), h = t[0] * k, b = t[1] * k, l = t[2] * k, m = ri(r, 2, 50);
    var lato = che === "perp" ? b : h, F = m * 98 * lato / l / 10;
    var dati = "alto $" + h + "\\ \\text{m}$, con base $" + b + "\\ \\text{m}$ e lungo $" + l + "\\ \\text{m}$";
    if (che === "massa") {
      return { testo: "Su un piano inclinato senza attrito " + dati + ", per tenere fermo un carrello serve una forza parallela al piano di $" + num(F, 3) + "\\ \\text{N}$. Qual è la massa del carrello?",
        i1: "La forza che trattiene è $P\\cdot h/l$.", i2: "Ricava il peso, poi dividi per $g$.",
        sol: "<p>$m=\\dfrac{" + num(F, 3) + "\\cdot " + l + "}{" + h + "\\cdot 9{,}8}=" + m + "\\ \\text{kg}$</p>", ans: { tipo: "forza3", m: m, h: h, l: l, F: F, v: m } };
    }
    return { testo: "Un blocco di $" + m + "\\ \\text{kg}$ è su un piano inclinato senza attrito " + dati + ". " + (che === "perp" ? "Con quale forza preme perpendicolarmente sul piano?" : "Quale forza parallela al piano lo tiene fermo?"),
      i1: "Calcola il peso, poi scegli il rapporto tra i lati.", i2: che === "perp" ? "La componente perpendicolare è $P\\cdot b/l$." : "La componente parallela è $P\\cdot h/l$.",
      sol: "<p>$F=" + m + "\\cdot 9{,}8\\cdot\\dfrac{" + lato + "}{" + l + "}=" + num(F, 3) + "\\ \\text{N}$</p>", ans: { tipo: "forza3", m: m, lato: lato, l: l, v: F } };
  }

  // ---------------------------------------------------------------- calcolo letterale: monomi e polinomi
  function ltTerm(c, lett) {                      // lett: [["x", 2], ["y", 1]]
    var l = lett.map(function (p) { return p[1] === 0 ? "" : p[1] === 1 ? p[0] : p[0] + "^{" + p[1] + "}"; }).join("");
    if (c === 0) { return "0"; }
    return (c < 0 ? "-" : "") + (Math.abs(c) === 1 && l ? "" : Math.abs(c)) + l;
  }
  function ltSomma(termini) {
    var out = "";
    termini.forEach(function (t) { if (t === "0") { return; } out += !out ? t : t.charAt(0) === "-" ? "-" + t.slice(1) : "+" + t; });
    return out || "0";
  }
  function ltPoli(c) { var t = [], g; for (g = c.length - 1; g >= 0; g--) { t.push(ltTerm(c[g], [["x", g]])); } return ltSomma(t); }
  function ltNz(r, n) { return ri(r, 1, n) * (r() < 0.5 ? -1 : 1); }
  function ltEs(testo, expr, ris, i1, i2) {
    return { testo: testo + " $" + expr + "$.", i1: i1, i2: i2, sol: "<p>$" + expr + "=" + ris + "$</p>", ans: { tipo: "lett", expr: expr, ris: ris } };
  }
  function genMnSomma(r) {
    var l = [["x", ri(r, 1, 3)], ["y", ri(r, 1, 2)]], a = ltNz(r, 9), b = ltNz(r, 9), c = ltNz(r, 9);
    return ltEs("Riduci i monomi simili:", ltSomma([ltTerm(a, l), ltTerm(b, l), ltTerm(c, l)]), ltTerm(a + b + c, l), "La parte letterale è la stessa in tutti.", "Somma i coefficienti con i loro segni.");
  }
  function genMnProdotto(r) {
    var a = ltNz(r, 9), b = ltNz(r, 9), p = ri(r, 1, 4), q = ri(r, 1, 3), s = ri(r, 1, 4), t = ri(r, 1, 3);
    var A = ltTerm(a, [["a", p], ["b", q]]), B = ltTerm(b, [["a", s], ["b", t]]);
    return ltEs("Calcola il prodotto:", "\\left(" + A + "\\right)\\cdot\\left(" + B + "\\right)", ltTerm(a * b, [["a", p + s], ["b", q + t]]), "Moltiplica prima i coefficienti, con la regola dei segni.", "Per ogni lettera somma gli esponenti.");
  }
  function genMnPotenza(r) {
    var a = ltNz(r, 4), p = ri(r, 1, 4), q = ri(r, 1, 3), n = ri(r, 2, 3);
    return ltEs("Calcola la potenza:", "\\left(" + ltTerm(a, [["x", p], ["y", q]]) + "\\right)^{" + n + "}", ltTerm(Math.pow(a, n), [["x", p * n], ["y", q * n]]), "La potenza va applicata al coefficiente e a ogni lettera.", "Gli esponenti delle lettere si moltiplicano per l'esponente esterno.");
  }
  function genPlSomma(r) {
    var A = [ltNz(r, 9), ltNz(r, 9), ltNz(r, 5)], B = [ltNz(r, 9), ltNz(r, 9), ltNz(r, 5)], meno = r() < 0.6;
    var ris = A.map(function (v, i) { return meno ? v - B[i] : v + B[i]; });
    return ltEs("Semplifica:", "\\left(" + ltPoli(A) + "\\right)" + (meno ? "-" : "+") + "\\left(" + ltPoli(B) + "\\right)", ltPoli(ris), meno ? "Il meno cambia tutti i segni della seconda parentesi." : "Togli le parentesi senza cambiare i segni.", "Riduci i termini con lo stesso grado.");
  }
  function genPlMono(r) {
    var k = ltNz(r, 6), g = ri(r, 1, 2), A = [ltNz(r, 9), ltNz(r, 9), ltNz(r, 5)], ris = [0, 0, 0, 0, 0], i;
    for (i = 0; i < 3; i++) { ris[i + g] = k * A[i]; }
    return ltEs("Moltiplica il monomio per il polinomio:", ltTerm(k, [["x", g]]) + "\\left(" + ltPoli(A) + "\\right)", ltPoli(ris), "Il monomio moltiplica tutti i termini, uno alla volta.", "Segno, coefficiente, esponente: in quest'ordine.");
  }
  function genPlProdotto(r) {
    var a = ri(r, 1, 4), b = ltNz(r, 9), c = ri(r, 1, 4), d = ltNz(r, 9);
    return ltEs("Calcola il prodotto:", "\\left(" + ltPoli([b, a]) + "\\right)\\left(" + ltPoli([d, c]) + "\\right)", ltPoli([b * d, a * d + b * c, a * c]), "Sono quattro prodotti: ogni termine per ogni termine.", "Alla fine riduci i due termini di primo grado.");
  }

  // ---------------------------------------------------------------- corpo rigido: momento e coppie (distanze in centimetri)
  function genMo(r, che) {
    var F = ri(r, 2, 80), cm = 5 * ri(r, 2, 24), M = F * cm / 100, d = num(cm / 100, 2);
    if (che === "momento") {
      return { testo: "Una forza di $" + F + "\\ \\text{N}$ agisce perpendicolarmente a un'asta, a $" + cm + "\\ \\text{cm}$ dal perno. Quanto vale il momento?", i1: "Trasforma la distanza in metri.", i2: "Moltiplica forza e braccio.",
        sol: "<p>$M=" + F + "\\cdot " + d + "=" + num(M, 2) + "\\ \\text{N}\\cdot\\text{m}$</p>", ans: { tipo: "momento", F: F, cm: cm, v: M } };
    }
    if (che === "forza") {
      return { testo: "Per allentare un dado serve un momento di $" + num(M, 2) + "\\ \\text{N}\\cdot\\text{m}$. Spingi perpendicolarmente alla chiave, a $" + cm + "\\ \\text{cm}$ dal dado. Quale forza ti serve?", i1: "Il braccio va in metri.", i2: "Dividi il momento per il braccio.",
        sol: "<p>$F=\\dfrac{" + num(M, 2) + "}{" + d + "}=" + F + "\\ \\text{N}$</p>", ans: { tipo: "momento", M: M, cm: cm, v: F } };
    }
    return { testo: "Una forza di $" + F + "\\ \\text{N}$ perpendicolare a un'asta produce un momento di $" + num(M, 2) + "\\ \\text{N}\\cdot\\text{m}$. A quanti metri dal perno è applicata?", i1: "Hai momento e forza.", i2: "Dividi il momento per la forza.",
      sol: "<p>$b=\\dfrac{" + num(M, 2) + "}{" + F + "}=" + d + "\\ \\text{m}$</p>", ans: { tipo: "momento", M: M, F: F, v: cm / 100 } };
  }
  function genCp(r, che) {
    var F = ri(r, 2, 60), cm = 5 * ri(r, 2, 20), M = F * cm / 100, d = num(cm / 100, 2);
    if (che === "momento") {
      return { testo: "Due forze opposte di $" + F + "\\ \\text{N}$ ciascuna, con rette d'azione distanti $" + cm + "\\ \\text{cm}$, ruotano un volante. Quanto vale il momento della coppia?", i1: "Conta una sola delle due forze.", i2: "Moltiplicala per la distanza tra le rette, in metri.",
        sol: "<p>$M=" + F + "\\cdot " + d + "=" + num(M, 2) + "\\ \\text{N}\\cdot\\text{m}$</p>", ans: { tipo: "momento", F: F, cm: cm, v: M } };
    }
    if (che === "distanza") {
      return { testo: "Una coppia di forze da $" + F + "\\ \\text{N}$ ha momento $" + num(M, 2) + "\\ \\text{N}\\cdot\\text{m}$. Quanti metri distano le rette d'azione?", i1: "Il momento è forza per distanza.", i2: "Ricava la distanza dividendo.",
        sol: "<p>$d=\\dfrac{" + num(M, 2) + "}{" + F + "}=" + d + "\\ \\text{m}$</p>", ans: { tipo: "momento", M: M, F: F, v: cm / 100 } };
    }
    var k = pick(r, [2, 4, 5]), F1 = ri(r, 2, 20) * k, c1 = 5 * ri(r, 2, 12), c2 = c1 * k, F2 = F1 / k;
    return { testo: "Una coppia di forze da $" + F1 + "\\ \\text{N}$ distanti $" + c1 + "\\ \\text{cm}$ va equilibrata con una coppia di verso opposto, con forze distanti $" + c2 + "\\ \\text{cm}$. Quanto vale ciascuna di queste forze?", i1: "I due momenti devono avere la stessa intensità.", i2: "Calcola il primo momento, poi dividi per la seconda distanza.",
      sol: "<p>$F=\\dfrac{" + F1 + "\\cdot " + num(c1 / 100, 2) + "}{" + num(c2 / 100, 2) + "}=" + F2 + "\\ \\text{N}$</p>", ans: { tipo: "momento", F1: F1, c1: c1, c2: c2, v: F2 } };
  }

  // ---------------------------------------------------------------- prodotti notevoli
  function genPnQuadrato(r) {
    var a = ri(r, 1, 6), b = ltNz(r, 7), A = ltTerm(a, [["x", 1]]), B = ltTerm(Math.abs(b), [["y", 1]]);
    var ris = ltSomma([ltTerm(a * a, [["x", 2]]), ltTerm(2 * a * (b), [["x", 1], ["y", 1]]), ltTerm(b * b, [["y", 2]])]);
    return ltEs("Sviluppa il quadrato di binomio:", "\\left(" + A + (b < 0 ? "-" : "+") + B + "\\right)^{2}", ris, "Quadrato del primo, doppio prodotto, quadrato del secondo.", "Il segno del doppio prodotto viene dai segni dei due termini.");
  }
  function genPnDifferenza(r) {
    var a = ri(r, 1, 7), b = ri(r, 1, 9), p = ri(r, 1, 3), A = ltTerm(a, [["x", p]]);
    return ltEs("Calcola:", "\\left(" + A + "+" + b + "\\right)\\left(" + A + "-" + b + "\\right)", ltSomma([ltTerm(a * a, [["x", 2 * p]]), ltTerm(-b * b, [])]), "Gli stessi due termini, con un solo segno cambiato.", "Quadrato del primo meno quadrato del secondo.");
  }
  function genPnMente(r) {
    var n = 10 * ri(r, 2, 12), k = ri(r, 1, 9);
    return ltEs("Calcola a mente, usando un prodotto notevole:", (n - k) + "\\cdot " + (n + k), String(n * n - k * k), "I due fattori stanno alla stessa distanza da un numero tondo.", "Scrivi il prodotto come (n − k)(n + k).");
  }
  function genCbCubo(r) {
    var a = ri(r, 1, 3), b = ltNz(r, 4);
    return ltEs("Sviluppa il cubo di binomio:", "\\left(" + ltPoli([b, a]) + "\\right)^{3}", ltPoli([b * b * b, 3 * a * b * b, 3 * a * a * b, a * a * a]), "Quattro termini: coefficienti 1, 3, 3, 1.", "Tieni il segno del secondo termine dentro le potenze.");
  }
  function genCbTrinomio(r) {
    var a = ltNz(r, 5), b = ltNz(r, 5);
    return ltEs("Sviluppa il quadrato del trinomio:", "\\left(" + ltPoli([b, a, 1]) + "\\right)^{2}", ltPoli([b * b, 2 * a * b, a * a + 2 * b, 2 * a, 1]), "Tre quadrati e tre doppi prodotti.", "Alla fine riduci i termini simili.");
  }
  function genCbSomma(r) {
    var k = ltNz(r, 6);
    return ltEs("Calcola:", "\\left(" + ltPoli([k, 1]) + "\\right)\\left(" + ltPoli([k * k, -k, 1]) + "\\right)", ltPoli([k * k * k, 0, 0, 1]), "Il secondo fattore è un falso quadrato del primo.", "Restano il cubo del primo termine e il cubo del secondo.");
  }

  // ---------------------------------------------------------------- corpo rigido: baricentro e leve
  function genBrDue(r) {
    var m1 = ri(r, 1, 9), m2 = ri(r, 1, 9), k = 5 * ri(r, 1, 6), L = (m1 + m2) * k, x = m2 * k;
    return { testo: "Due palline di $" + m1 + "\\ \\text{kg}$ e $" + m2 + "\\ \\text{kg}$ sono fissate agli estremi di un'asta leggera lunga $" + L + "\\ \\text{cm}$. A quanti centimetri dalla prima si trova il baricentro?",
      i1: "Il baricentro divide l'asta in parti inversamente proporzionali alle masse.", i2: "La distanza dalla prima è proporzionale alla seconda massa.",
      sol: "<p>$x=\\dfrac{" + m2 + "\\cdot " + L + "}{" + m1 + "+" + m2 + "}=" + x + "\\ \\text{cm}$</p>", ans: { tipo: "baric", m1: m1, m2: m2, L: L, v: x } };
  }
  function genBrTre(r) {
    var m = pick(r, [[1, 2, 2], [2, 3, 5], [1, 1, 2], [3, 3, 4], [2, 2, 4]]), p = [0, 10 * ri(r, 1, 4), 10 * ri(r, 5, 9)];
    var S = m[0] + m[1] + m[2], x = (m[1] * p[1] + m[2] * p[2]) / S;
    return { testo: "Su un'asta leggera ci sono tre masse: $" + m[0] + "\\ \\text{kg}$ nel punto $0$, $" + m[1] + "\\ \\text{kg}$ a $" + p[1] + "\\ \\text{cm}$ e $" + m[2] + "\\ \\text{kg}$ a $" + p[2] + "\\ \\text{cm}$. Dove si trova il baricentro?",
      i1: "Serve la media delle posizioni, pesata con le masse.", i2: "Somma i prodotti massa per posizione e dividi per la massa totale.",
      sol: "<p>$x=\\dfrac{" + m[1] + "\\cdot " + p[1] + "+" + m[2] + "\\cdot " + p[2] + "}{" + S + "}=" + num(x, 3) + "\\ \\text{cm}$</p>", ans: { tipo: "baric", m: m, p: p, v: x } };
  }
  function genBrMassa(r) {
    var m1 = ri(r, 2, 12), k = pick(r, [2, 3, 4, 5]), d2 = 5 * ri(r, 1, 8), d1 = d2 * k, m2 = m1 * k;
    return { testo: "Il baricentro di due masse dista $" + d1 + "\\ \\text{cm}$ da quella di $" + m1 + "\\ \\text{kg}$ e $" + d2 + "\\ \\text{cm}$ dall'altra. Quanto vale l'altra massa?",
      i1: "Rispetto al baricentro i due momenti dei pesi si equilibrano.", i2: "Massa per distanza deve dare lo stesso numero dalle due parti.",
      sol: "<p>$m=\\dfrac{" + m1 + "\\cdot " + d1 + "}{" + d2 + "}=" + m2 + "\\ \\text{kg}$</p>", ans: { tipo: "baric", m1: m1, d1: d1, d2: d2, v: m2 } };
  }
  function genLv(r, che) {
    var k = pick(r, [2, 3, 4, 5]), F = ri(r, 5, 60), R = F * k, br = 5 * ri(r, 1, 8), bm = br * k;
    if (che === "forza") {
      return { testo: "In una leva la resistenza è di $" + R + "\\ \\text{N}$ con braccio $" + br + "\\ \\text{cm}$; il braccio motore è di $" + bm + "\\ \\text{cm}$. Quale forza motrice serve per l'equilibrio?",
        i1: "Momento motore uguale a momento resistente.", i2: "Moltiplica la resistenza per il suo braccio e dividi per l'altro.",
        sol: "<p>$F=\\dfrac{" + R + "\\cdot " + br + "}{" + bm + "}=" + F + "\\ \\text{N}$</p>", ans: { tipo: "baric", R: R, br: br, bm: bm, v: F } };
    }
    return { testo: "Con una forza di $" + F + "\\ \\text{N}$ vuoi equilibrare una resistenza di $" + R + "\\ \\text{N}$ che ha braccio $" + br + "\\ \\text{cm}$. Quanto deve essere lungo il braccio motore, in centimetri?",
      i1: "I due momenti sono uguali.", i2: "Dividi il momento resistente per la forza motrice.",
      sol: "<p>$b=\\dfrac{" + R + "\\cdot " + br + "}{" + F + "}=" + bm + "\\ \\text{cm}$</p>", ans: { tipo: "baric", R: R, br: br, F: F, v: bm } };
  }
  var LEVE = [["le forbici", 1, "il fulcro sta tra le dita e il taglio"], ["l'altalena", 1, "il fulcro sta in mezzo ai due bambini"], ["il piede di porco", 1, "il fulcro è il punto di appoggio tra mano e chiodo"],
    ["lo schiaccianoci", 2, "la noce sta tra il fulcro e la mano"], ["la carriola", 2, "il carico sta tra la ruota e i manici"], ["l'apribottiglie", 2, "il tappo resiste tra il punto di appoggio e la mano"],
    ["le pinzette", 3, "le dita premono tra il fulcro e le punte"], ["l'avambraccio che regge un libro", 3, "il muscolo tira tra il gomito e la mano"], ["la canna da pesca", 3, "la mano che tira sta tra l'impugnatura e la punta"]];
  var GENERI = ["primo", "secondo", "terzo"];
  function genLvGenere(r) {
    var o = pick(r, LEVE);
    return { testo: "Di che genere è la leva in questo caso: " + o[0] + "?",
      i1: "Individua fulcro, forza motrice e resistenza.", i2: "Guarda quale dei tre sta in mezzo.",
      sol: "<p>È una leva di " + GENERI[o[1] - 1] + " genere: " + o[2] + ".</p>", ans: { tipo: "baric", ogg: o[0], v: o[1] } };
  }

  // ---------------------------------------------------------------- divisione tra polinomi e Ruffini (coefficienti dal grado 0 in su)
  function ltPer(a, b) { var p = [], i, j; for (i = 0; i < a.length + b.length - 1; i++) { p.push(0); } for (i = 0; i < a.length; i++) { for (j = 0; j < b.length; j++) { p[i + j] += a[i] * b[j]; } } return p; }
  function dvEs(testo, D, d, q, resto, i1, i2) {
    return { testo: testo + " $\\left(" + ltPoli(D) + "\\right):\\left(" + ltPoli(d) + "\\right)$.", i1: i1, i2: i2,
      sol: "<p>Quoziente $" + ltPoli(q) + "$, resto $" + ltPoli(resto) + "$.</p>", ans: { tipo: "divp", D: D, d: d, q: q, r: resto } };
  }
  function dvCostruisci(d, q, resto) { var D = ltPer(d, q), i; for (i = 0; i < resto.length; i++) { D[i] += resto[i]; } return D; }
  function genDvPrimo(r) {
    var d = [ltNz(r, 5), 1], q = [ltNz(r, 6), ri(r, 1, 3)], resto = [ltNz(r, 9)];
    return dvEs("Esegui la divisione:", dvCostruisci(d, q, resto), d, q, resto, "Dividi il primo termine del dividendo per il primo del divisore.", "Moltiplica, sottrai e ripeti finché il grado del resto è minore di quello del divisore.");
  }
  function genDvSecondo(r) {
    var d = [ltNz(r, 4), ltNz(r, 3), 1], q = [ltNz(r, 4), 1], resto = [ltNz(r, 5), ltNz(r, 4)];
    return dvEs("Esegui la divisione:", dvCostruisci(d, q, resto), d, q, resto, "Il quoziente avrà grado 1.", "Ti fermi quando resta un polinomio di grado al massimo 1.");
  }
  function genDvDividendo(r) {
    var d = [ltNz(r, 6), 1], q = [ltNz(r, 6), ri(r, 1, 4)], resto = ltNz(r, 8), D = dvCostruisci(d, q, [resto]);
    return { testo: "Un polinomio diviso per $" + ltPoli(d) + "$ dà quoziente $" + ltPoli(q) + "$ e resto $" + resto + "$. Qual è il polinomio?", i1: "Dividendo uguale a divisore per quoziente più resto.", i2: "Fai prima il prodotto, poi aggiungi il resto.",
      sol: "<p>Il polinomio è $" + ltPoli(D) + "$.</p>", ans: { tipo: "divp", D: D, d: d, q: q, r: [resto] } };
  }
  function genRfQuoziente(r) {
    var k = ltNz(r, 4), d = [-k, 1], q = [ltNz(r, 6), ltNz(r, 5), 1], resto = [ltNz(r, 9)];
    return dvEs("Usa la regola di Ruffini:", dvCostruisci(d, q, resto), d, q, resto, "Il numero da mettere a sinistra è l'opposto del termine noto del divisore.", "Abbassa il primo coefficiente, poi moltiplica e somma.");
  }
  function genRfResto(r) {
    var k = ltNz(r, 3), P = [ltNz(r, 9), ltNz(r, 6), ltNz(r, 5), 1], v = P[0] + P[1] * k + P[2] * k * k + P[3] * k * k * k, d = ltPoli([-k, 1]);
    return { testo: "Senza fare la divisione, trova il resto di $\\left(" + ltPoli(P) + "\\right):\\left(" + d + "\\right)$.", i1: "Il teorema del resto dice che basta un valore del polinomio.", i2: "Calcola il polinomio per $x=" + k + "$.",
      sol: "<p>Il resto è $P(" + k + ")=" + v + "$.</p>", ans: { tipo: "divp", P: P, k: k, v: v } };
  }
  function genRfParametro(r) {
    var k = ltNz(r, 3), b = ltNz(r, 5), c = ltNz(r, 6), h = -(k * k * k + b * k * k + c * k);
    if (h === 0) { return genRfParametro(r); }
    return { testo: "Per quale valore di $h$ il polinomio $" + ltPoli([0, c, b, 1]) + "+h$ è divisibile per $" + ltPoli([-k, 1]) + "$?", i1: "Divisibile significa resto zero.", i2: "Imponi che il polinomio valga zero per $x=" + k + "$.",
      sol: "<p>Il valore è $h=" + h + "$.</p>", ans: { tipo: "divp", P: [h, c, b, 1], k: k, v: h } };
  }

  function genErAppoggi(r) {
    var L = pick(r, [2, 4, 5]), x = ri(r, 1, L - 1), P = 20 * ri(r, 3, 15), Q = 20 * L * ri(r, 1, 5), RB = P / 2 + Q * x / L;
    return { testo: "Una trave uniforme lunga $" + L + "\\ \\text{m}$, di peso $" + P + "\\ \\text{N}$, poggia agli estremi A e B. Un carico di $" + Q + "\\ \\text{N}$ è a $" + x + "\\ \\text{m}$ da A. Quanto vale la reazione in B?",
      i1: "Calcola i momenti rispetto ad A: la reazione in A sparisce.", i2: "Il peso della trave agisce nel punto di mezzo.",
      sol: "<p>$R_B=" + RB + "\\ \\text{N}$</p>", ans: { tipo: "trave", L: L, x: x, P: P, Q: Q } };
  }
  function genErPosizione(r) {
    var L = pick(r, [4, 5, 6]), x = ri(r, 1, L - 1), P = 20 * ri(r, 3, 15), Q = 20 * L * ri(r, 1, 5), RB = P / 2 + Q * x / L;
    return { testo: "Una trave uniforme lunga $" + L + "\\ \\text{m}$, di peso $" + P + "\\ \\text{N}$, poggia agli estremi A e B. Con un carico di $" + Q + "\\ \\text{N}$ la reazione in B è $" + RB + "\\ \\text{N}$. A che distanza da A si trova il carico?",
      i1: "Scrivi l'equilibrio dei momenti rispetto ad A.", i2: "L'unica incognita è la distanza del carico.",
      sol: "<p>$x=" + x + "\\ \\text{m}$</p>", ans: { tipo: "trave", L: L, P: P, Q: Q, RB: RB } };
  }
  function genErContrappeso(r) {
    var L = pick(r, [4, 6, 8]), d = ri(r, 1, L / 2 - 1), P = 10 * d * ri(r, 2, 8), Fz = P * (L / 2 - d) / d;
    return { testo: "Un'asse uniforme lunga $" + L + "\\ \\text{m}$, di peso $" + P + "\\ \\text{N}$, è appoggiata su un solo sostegno a $" + d + "\\ \\text{m}$ dall'estremo sinistro. Quale forza verso il basso, applicata a quell'estremo, la tiene in equilibrio?",
      i1: "Scegli come polo il sostegno.", i2: "Il peso agisce al centro dell'asse, dall'altra parte del sostegno.",
      sol: "<p>$F=" + Fz + "\\ \\text{N}$</p>", ans: { tipo: "trave", L: L, P: P, d: d } };
  }

  function scPar(c) { return "\\left(" + ltPoli(c) + "\\right)"; }
  function scEs(P, ris, i1, i2) {
    var expr = ltPoli(P);
    return { testo: "Scomponi in fattori: $" + expr + "$.", i1: i1, i2: i2, sol: "<p>$" + expr + "=" + ris + "$</p>", ans: { tipo: "scomp", expr: expr, ris: ris } };
  }
  function scCoppia(r, n) { var a, b; do { a = ri(r, 1, n); b = ri(r, 1, n); } while (gcd(a, b) !== 1); return [a, b]; }
  function genScTotale(r) {
    var c = scCoppia(r, 6), k = ri(r, 2, 6), s = r() < 0.5 ? -1 : 1;
    return scEs([0, 0, k * s * c[1], k * c[0]], k + "x^{2}" + scPar([s * c[1], c[0]]), "Cerca il numero e la potenza di $x$ comuni a tutti i termini.", "Dividi ogni termine per il fattore comune: ciò che resta va in parentesi.");
  }
  function genScParziale(r) {
    var a = ltNz(r, 7), b = ri(r, 1, 7);
    return scEs([a * b, b, a, 1], scPar([a, 1]) + scPar([b, 0, 1]), "Raggruppa i primi due termini e gli ultimi due.", "Le due parentesi che ottieni devono essere uguali.");
  }
  function genScCompleta(r) {
    var a = ltNz(r, 5), b = ri(r, 1, 5), k = ri(r, 2, 5);
    return scEs([k * a * b, k * b, k * a, k], k + scPar([a, 1]) + scPar([b, 0, 1]), "Prima guarda se c'è un numero comune a tutti i termini.", "Poi raccogli a coppie dentro la parentesi.");
  }
  function genSpDifferenza(r) {
    var c = scCoppia(r, 9), a = c[0], b = c[1];
    return scEs([-b * b, 0, a * a], scPar([-b, a]) + scPar([b, a]), "Entrambi i termini sono quadrati: di che cosa?", "Somma delle basi per differenza delle basi.");
  }
  function genSpQuadrato(r) {
    var c = scCoppia(r, 7), a = c[0], b = c[1] * (r() < 0.5 ? -1 : 1);
    return scEs([b * b, 2 * a * b, a * a], scPar([b, a]) + "^{2}", "Controlla se il primo e l'ultimo termine sono quadrati.", "Il termine di mezzo è il doppio prodotto: il suo segno decide il segno nel binomio.");
  }
  function genSpCubi(r) {
    var c = scCoppia(r, 5), a = c[0], b = c[1] * (r() < 0.5 ? -1 : 1);
    return scEs([b * b * b, 0, 0, a * a * a], scPar([b, a]) + scPar([b * b, -a * b, a * a]), "Entrambi i termini sono cubi.", "Un binomio per un trinomio: nel trinomio il doppio prodotto non c'è, c'è il prodotto semplice.");
  }

  function flEs(testo, sol, i1, i2, dati) { dati.tipo = "fluidi"; return { testo: testo, i1: i1, i2: i2, sol: "<p>$" + sol + "$</p>", ans: dati }; }
  var FL_D = [["acqua", 1000], ["acqua di mare", 1030], ["olio", 920]];
  function genStPressione(r) {
    var l = pick(r, FL_D), h = ri(r, 2, 30), p = Math.round(l[1] * 98 * h / 10);
    return flEs("Quanto vale la pressione dovuta al liquido a $" + h + "\\ \\text{m}$ di profondità in " + l[0] + " (densità $" + l[1] + "\\ \\text{kg/m}^3$, $g=9{,}8\\ \\text{N/kg}$)?", "p=" + p + "\\ \\text{Pa}", "Usa la legge di Stevin.", "Moltiplica densità, $g$ e profondità.", { d: l[1], h: h });
  }
  function genStProfondita(r) {
    var l = pick(r, FL_D), h = ri(r, 2, 30), p = Math.round(l[1] * 98 * h / 10);
    return flEs("In " + l[0] + " (densità $" + l[1] + "\\ \\text{kg/m}^3$, $g=9{,}8\\ \\text{N/kg}$) la pressione dovuta al liquido è $" + p + "\\ \\text{Pa}$. A che profondità ci si trova?", "h=" + h + "\\ \\text{m}", "Parti dalla legge di Stevin e isola la profondità.", "Dividi la pressione per densità per $g$.", { d: l[1], p: p });
  }
  function genStForza(r) {
    var S = pick(r, [2, 4, 5, 8, 10, 20]), p = 500 * ri(r, 2, 40), Fz = p * S;
    return flEs("Una forza di $" + Fz + "\\ \\text{N}$ è distribuita su una superficie di $" + S + "\\ \\text{m}^2$, perpendicolarmente. Quanto vale la pressione?", "p=" + p + "\\ \\text{Pa}", "La pressione è forza diviso superficie.", "Controlla che la superficie sia in metri quadrati.", { F: Fz, S: S });
  }
  function genPsForza(r) {
    var S1 = ri(r, 2, 10), n = pick(r, [5, 10, 20, 25, 50]), F1 = 10 * ri(r, 2, 20);
    return flEs("In un torchio idraulico le sezioni sono $" + S1 + "\\ \\text{cm}^2$ e $" + S1 * n + "\\ \\text{cm}^2$. Sul pistone piccolo agisce una forza di $" + F1 + "\\ \\text{N}$. Quale forza esercita il pistone grande?", "F_2=" + F1 * n + "\\ \\text{N}", "La pressione è la stessa sui due pistoni.", "Calcola quante volte la sezione grande contiene la piccola.", { S1: S1, S2: S1 * n, F1: F1 });
  }
  function genPsSezione(r) {
    var S1 = ri(r, 2, 10), n = pick(r, [5, 10, 20, 25, 50]), F1 = 10 * ri(r, 2, 20);
    return flEs("Con una forza di $" + F1 + "\\ \\text{N}$ su un pistone di $" + S1 + "\\ \\text{cm}^2$ si vuole ottenere sull'altro una forza di $" + F1 * n + "\\ \\text{N}$. Quale sezione deve avere l'altro pistone?", "S_2=" + S1 * n + "\\ \\text{cm}^2", "Scrivi che i due rapporti forza su sezione sono uguali.", "La sezione cresce nello stesso rapporto della forza.", { S1: S1, F1: F1, F2: F1 * n });
  }
  function genPsCorsa(r) {
    var n = pick(r, [5, 10, 20, 25]), d2 = ri(r, 1, 6);
    return flEs("In un torchio idraulico la sezione grande è $" + n + "$ volte quella piccola. Di quanto deve scendere il pistone piccolo perché quello grande salga di $" + d2 + "\\ \\text{cm}$?", "d_1=" + d2 * n + "\\ \\text{cm}", "Il volume di liquido che esce da una parte entra dall'altra.", "Il pistone stretto deve muoversi di più.", { n: n, d2: d2 });
  }

  function triDue(r, segni) {
    var a, b;
    do { a = ri(r, 1, 9); b = ri(r, 1, 9); if (segni === "diversi") { b = -b; } else if (r() < 0.5) { a = -a; b = -b; } } while (a === b || a === -b);
    return [a, b];
  }
  function genTri(r, segni) {
    var c = triDue(r, segni), a = c[0], b = c[1];
    return scEs([a * b, a + b, 1], scPar([a, 1]) + scPar([b, 1]), "Cerca due numeri con somma $" + (a + b) + "$ e prodotto $" + a * b + "$.", segni === "diversi" ? "Il prodotto è negativo: i due numeri hanno segni opposti." : "Il prodotto è positivo: i due numeri hanno lo stesso segno, quello della somma.");
  }
  function genTriComposto(r) {
    var k = pick(r, [2, 3, 5]), a, b;
    do { a = ltNz(r, 7); b = ltNz(r, 5); } while (a % k === 0 || a === k * b || a === -k * b);
    return scEs([a * b, a + k * b, k], scPar([a, k]) + scPar([b, 1]), "Cerca due numeri con somma $" + (a + k * b) + "$ e prodotto $" + k * a * b + "$.", "Spezza il termine di primo grado e raccogli a coppie.");
  }
  function mcdF(l) { return l.map(function (t) { return scPar([t[0], 1]) + (t[1] > 1 ? "^{" + t[1] + "}" : ""); }).join(""); }
  function mcdEs(testo, A, B, ris, che, i1, i2) {
    var a = ltPoli(A), b = ltPoli(B);
    return { testo: "Trova " + testo + " tra $" + a + "$ e $" + b + "$.", i1: i1, i2: i2, sol: "<p>$\\text{" + che + "}=" + ris + "$</p>", ans: { tipo: "mcdp", A: a, B: b, ris: ris } };
  }
  function mcdTre(r) { var a = ri(r, 1, 6), b; do { b = ri(r, 1, 8); } while (b === a); return [a, b]; }
  function genMcdp(r) {
    var c = mcdTre(r), a = c[0], b = c[1];
    return mcdEs("il MCD", [-a * a, 0, 1], ltPer([a, 1], [b, 1]), mcdF([[a, 1]]), "MCD", "Scomponi entrambi i polinomi.", "Prendi solo i fattori che compaiono in tutti e due.");
  }
  function genMcmp(r) {
    var c = mcdTre(r), a = c[0], b = c[1];
    return mcdEs("il mcm", [-a * a, 0, 1], ltPer([a, 1], [b, 1]), mcdF([[-a, 1], [a, 1], [b, 1]]), "mcm", "Scomponi entrambi i polinomi.", "Prendi tutti i fattori, comuni e non comuni, una volta ciascuno con l'esponente più alto.");
  }
  function genMcmQ(r) {
    var c = mcdTre(r), a = c[0] * (r() < 0.5 ? -1 : 1), b = c[1];
    return mcdEs("il mcm", [a * a, 2 * a, 1], ltPer([a, 1], [b, 1]), mcdF([[a, 2], [b, 1]]), "mcm", "Uno dei due è un quadrato di binomio.", "Il fattore comune va preso con l'esponente maggiore.");
  }

  var VC_L = [["olio", 800], ["olio", 900], ["glicerina", 1250], ["un liquido", 500]];
  function genVcAltezza(r) {
    var l = pick(r, VC_L), h1 = ri(r, 2, 12) * l[1] / 50;
    var h2 = h1 * 1000 / l[1];
    return flEs("In un tubo a U una colonna d'acqua alta $" + num(h1, 1) + "\\ \\text{cm}$ è in equilibrio con una colonna di " + l[0] + " di densità $" + l[1] + "\\ \\text{kg/m}^3$, entrambe misurate dal livello di separazione. Quanto è alta la seconda?", "h_2=" + num(h2, 2) + "\\ \\text{cm}", "Le pressioni al livello di separazione sono uguali.", "Il prodotto densità per altezza è lo stesso nei due rami.", { h1: h1, d: l[1] });
  }
  function genVcDensita(r) {
    var d = pick(r, [500, 800, 1250, 2000]), h2 = ri(r, 2, 12) * 4, h1 = h2 * d / 1000;
    return flEs("In un tubo a U, rispetto al livello di separazione, l'acqua arriva a $" + num(h1, 1) + "\\ \\text{cm}$ e un liquido sconosciuto a $" + h2 + "\\ \\text{cm}$. Quale densità ha il liquido?", "d_2=" + d + "\\ \\text{kg/m}^3", "Scrivi l'uguaglianza delle due pressioni.", "La colonna più alta appartiene al liquido meno denso.", { h1: h1, h2: h2 });
  }
  function genVcPressione(r) {
    var h = ri(r, 5, 50);
    return flEs("Due vasi comunicanti contengono acqua (densità $1000\\ \\text{kg/m}^3$, $g=9{,}8\\ \\text{N/kg}$). Quale pressione dovuta al liquido c'è in un punto $" + h + "\\ \\text{cm}$ sotto la superficie?", "p=" + 98 * h + "\\ \\text{Pa}", "La forma dei vasi non conta.", "Trasforma i centimetri in metri.", { h: h });
  }
  function genArSpinta(r) {
    var l = pick(r, FL_D), V = ri(r, 1, 30), S = l[1] * V * 98 / 10000;
    return flEs("Un corpo di volume $" + V + "\\ \\text{dm}^3$ è completamente immerso in " + l[0] + " (densità $" + l[1] + "\\ \\text{kg/m}^3$, $g=9{,}8\\ \\text{N/kg}$). Quanto vale la spinta di Archimede?", "S=" + num(S, 3) + "\\ \\text{N}", "La spinta è il peso del liquido spostato.", "Trasforma i decimetri cubi in metri cubi.", { d: l[1], V: V });
  }
  function genArFrazione(r) {
    var d = 50 * ri(r, 4, 19);
    return flEs("Un blocco di densità $" + d + "\\ \\text{kg/m}^3$ galleggia in acqua. Quale percentuale del suo volume resta immersa?", "f=" + num(d / 10, 1) + "\\ \\%", "Quando galleggia, spinta e peso sono uguali.", "La frazione immersa è il rapporto tra le densità.", { d: d });
  }
  function genArApparente(r) {
    var d = 100 * ri(r, 20, 90), V = ri(r, 1, 10), Pa = (d - 1000) * V * 98 / 10000;
    return flEs("Un corpo di densità $" + d + "\\ \\text{kg/m}^3$ e volume $" + V + "\\ \\text{dm}^3$ è appeso a un dinamometro e immerso in acqua ($g=9{,}8\\ \\text{N/kg}$). Che cosa segna lo strumento?", "F=" + num(Pa, 3) + "\\ \\text{N}", "Il dinamometro regge il peso meno la spinta.", "Puoi calcolare direttamente la differenza delle densità.", { d: d, V: V });
  }

  function faFr(n, d) { return "\\frac{" + n + "}{" + d + "}"; }
  function faEs(testo, expr, ris, i1, i2) { return { testo: testo + " $" + expr + "$.", i1: i1, i2: i2, sol: "<p>$" + expr + "=" + ris + "$</p>", ans: { tipo: "frazalg", expr: expr, ris: ris } }; }
  function faTre(r) { var a = ri(r, 1, 6), b; do { b = ri(r, 1, 8); } while (b === a); return [a, b]; }
  function genFaSemplifica(r) {
    var c = faTre(r), a = c[0], b = c[1];
    return faEs("Semplifica:", faFr(ltPoli([-a * a, 0, 1]), ltPoli(ltPer([a, 1], [b, 1]))), faFr(ltPoli([-a, 1]), ltPoli([b, 1])), "Scomponi numeratore e denominatore.", "Cancella il fattore comune, non i singoli termini.");
  }
  function genFaSomma(r) {
    var a = ri(r, 1, 6), p = ri(r, 1, 5), q = ri(r, 1, 5), N = [a * (p - q), p + q], g = gcd(N[0], N[1]);
    if (p * 2 * a === 0 || q === 0) { return genFaSomma(r); }
    return faEs("Calcola:", faFr(p, ltPoli([-a, 1])) + "+" + faFr(q, ltPoli([a, 1])), faFr(ltPoli(N), ltPoli([-a * a, 0, 1])), "Il denominatore comune è il prodotto dei due binomi.", "Moltiplica ogni numeratore per il fattore che manca al suo denominatore.");
  }
  function genFaProdotto(r) {
    var c = faTre(r), a = c[0], b = c[1];
    return faEs("Calcola e semplifica:", faFr(ltPoli([-a * a, 0, 1]), ltPoli([b, 1])) + "\\cdot" + faFr(1, ltPoli([-a, 1])), faFr(ltPoli([a, 1]), ltPoli([b, 1])), "Scomponi la differenza di quadrati.", "Semplifica prima di moltiplicare.");
  }

  var GEN = {
    "fa-semplifica": genFaSemplifica,
    "fa-somma": genFaSomma,
    "fa-prodotto": genFaProdotto,
    "vc-altezza": genVcAltezza,
    "vc-densita": genVcDensita,
    "vc-pressione": genVcPressione,
    "ar-spinta": genArSpinta,
    "ar-frazione": genArFrazione,
    "ar-apparente": genArApparente,
    "tri-stesso": function (r) { return genTri(r, "uguali"); },
    "tri-diversi": function (r) { return genTri(r, "diversi"); },
    "tri-composto": genTriComposto,
    "mcdp-mcd": genMcdp,
    "mcdp-mcm": genMcmp,
    "mcdp-quadrato": genMcmQ,
    "st-pressione": genStPressione,
    "st-profondita": genStProfondita,
    "st-forza": genStForza,
    "psc-forza": genPsForza,
    "psc-sezione": genPsSezione,
    "psc-corsa": genPsCorsa,
    "sc-totale": genScTotale,
    "sc-parziale": genScParziale,
    "sc-completa": genScCompleta,
    "sp-differenza": genSpDifferenza,
    "sp-quadrato": genSpQuadrato,
    "sp-cubi": genSpCubi,
    "er-appoggi": genErAppoggi,
    "er-posizione": genErPosizione,
    "er-contrappeso": genErContrappeso,
    "dv-primo": genDvPrimo,
    "dv-secondo": genDvSecondo,
    "dv-dividendo": genDvDividendo,
    "rf-quoziente": genRfQuoziente,
    "rf-resto": genRfResto,
    "rf-parametro": genRfParametro,
    "br-due": genBrDue,
    "br-tre": genBrTre,
    "br-massa": genBrMassa,
    "lv-forza": function (r) { return genLv(r, "forza"); },
    "lv-braccio": function (r) { return genLv(r, "braccio"); },
    "lv-genere": genLvGenere,
    "pn-quadrato": genPnQuadrato,
    "pn-differenza": genPnDifferenza,
    "pn-mente": genPnMente,
    "cb-cubo": genCbCubo,
    "cb-trinomio": genCbTrinomio,
    "cb-somma": genCbSomma,
    "mo-momento": function (r) { return genMo(r, "momento"); },
    "mo-forza": function (r) { return genMo(r, "forza"); },
    "mo-braccio": function (r) { return genMo(r, "braccio"); },
    "cp-momento": function (r) { return genCp(r, "momento"); },
    "cp-distanza": function (r) { return genCp(r, "distanza"); },
    "cp-equilibrio": function (r) { return genCp(r, "equilibrio"); },
    "mn-somma": genMnSomma,
    "mn-prodotto": genMnProdotto,
    "mn-potenza": genMnPotenza,
    "pl-somma": genPlSomma,
    "pl-mono": genPlMono,
    "pl-prodotto": genPlProdotto,
    "pm-perp": genPmPerp,
    "pm-linea": genPmLinea,
    "pm-cateto": genPmCateto,
    "pi-parallela": function (r) { return genPi(r, "par"); },
    "pi-perp": function (r) { return genPi(r, "perp"); },
    "pi-massa": function (r) { return genPi(r, "massa"); },
    "at-max": function (r) { return genAt(r, "max"); },
    "at-dinamico": function (r) { return genAt(r, "din"); },
    "at-coeff": function (r) { return genAt(r, "coeff"); },
    "rv-tavolo": genRvTavolo,
    "rv-fili": genRvFili,
    "rv-massa": genRvMassa,
    "lg-frase": genLgFrase,
    "lg-valore": genLgValore,
    "lg-nega": genLgNega,
    "qn-vero": genQnVero,
    "qn-frase": genQnFrase,
    "qn-simboli": genQnSimboli,
    "fp-peso": function (r) { return genFp(r, "peso"); },
    "fp-massa": function (r) { return genFp(r, "massa"); },
    "fp-luna": function (r) { return genFp(r, "luna"); },
    "hk-forza": function (r) { return genHk(r, "F"); },
    "hk-costante": function (r) { return genHk(r, "k"); },
    "hk-allungamento": function (r) { return genHk(r, "x"); },
    "is-elenco": genIsElenco,
    "is-lettere": genIsLettere,
    "is-sottoinsiemi": genIsSotto,
    "ui-unione": function (r) { return genUi(r, "u"); },
    "ui-intersezione": function (r) { return genUi(r, "i"); },
    "ui-differenza": function (r) { return genUi(r, "d"); },
    "gp-rapporto": genGpRapporto,
    "gp-diretta": genGpDiretta,
    "gp-inversa": genGpInversa,
    "pc-parte": genPcParte,
    "pc-intero": genPcIntero,
    "pc-sconto": genPcSconto,
    "pp-quarto": genPpQuarto,
    "pp-medio": genPpMedio,
    "pp-comporre": genPpComporre,
    "sc-angolo": genScAngolo,
    "sc-modulo": genScModulo,
    "sc-somma": genScSomma,
    "pr-scalare": genPrScalare,
    "pr-vettoriale": genPrVettoriale,
    "pr-lavoro": genPrLavoro,
    "sv-tipo": genSvTipo,
    "sv-opposto": genSvOpposto,
    "sv-spostamento": genSvSpostamento,
    "sd-linea": genSdLinea,
    "sd-perpendicolari": genSdPerpendicolari,
    "sd-differenza": genSdDifferenza,
    "de-densita": function (r) { return genDe(r, "d"); },
    "de-massa": function (r) { return genDe(r, "m"); },
    "de-volume": function (r) { return genDe(r, "V"); },
    "ic-semi": genIcSemi,
    "ic-relativa": genIcRelativa,
    "ic-cifre": genIcCifre,
    "um-lunghezza": genUmLunghezza,
    "um-area": genUmArea,
    "um-velocita": genUmVelocita,
    "si-prefisso": genSiPrefisso,
    "si-area": genSiArea,
    "si-somma": genSiSomma,
    "ns-scrivi": genNsScrivi,
    "ns-prodotto": genNsProdotto,
    "ns-ordine": genNsOrdine,
    "fr-somma": genFrSomma,
    "fr-prodotto": genFrProdotto,
    "fr-resto": genFrResto,
    "cf-coppia": genCfCoppia,
    "cf-ordina": genCfOrdina,
    "cf-mezzo": genCfMezzo,
    "dc-tipo": genDcTipo,
    "dc-semplice": genDcSemplice,
    "dc-misto": genDcMisto,
    "pn-intero": genPnIntero,
    "pn-frazione": genPnFrazione,
    "pn-proprieta": genPnProprieta,
    "ff-scomponi": genFfScomponi,
    "ff-mcd": genFfMcd,
    "ff-quadrato": genFfQuadrato,
    "ex-segni": genExSegni,
    "ex-potenze": genExPotenze,
    "ex-quadre": genExQuadre,
    "md-mcd": genMdMcd,
    "md-mcm": genMdMcm,
    "md-sacchetti": genMdSacchetti,
    "cd-quali": genCdQuali,
    "cd-cifra": genCdCifra,
    "cd-undici": genCdUndici,
    "op-mente": genOpMente,
    "op-distrib": genOpDistrib,
    "op-segni": genOpSegni,
    "pot-una": genPotUna,
    "pot-pdp": genPotPdp,
    "pot-stessoesp": genPotStessoEsp,
    "eq-2radici": genEq2Radici,
    "eq-doppia": function (r) { return genDoppia(r, "eq"); },
    "eq-nessuna": function (r) { return genNessuna(r, "eq"); },
    "di-due": genDiDue,
    "di-zero": function (r) { return genDoppia(r, "di"); },
    "di-neg": function (r) { return genNessuna(r, "di"); },
    "dq-fuori": genDqFuori,
    "dq-a-neg": genDqANeg,
    "dq-delta0": genDqDelta0,
    "mo-ciclista": genCiclista,
    "mo-treno": genTreno,
    "mo-quadratica": genQuadratica
  };

  if (typeof module !== "undefined" && module.exports) { module.exports = { GEN: GEN, prng: prng }; }
  if (typeof document === "undefined") { return; }

  // ---------------------------------------------------------------- parte nella pagina
  var katexPronto = null;
  function caricaKatex(cb) {
    if (root.katex) { cb(); return; }
    if (katexPronto) { katexPronto.push(cb); return; }
    katexPronto = [cb];
    var me = document.querySelector('script[src*="esercizi.js"]');
    if (!me) { return; }
    var s = document.createElement("script");
    s.src = me.src.replace(/assets\/js\/esercizi\.js.*$/, "assets/vendor/katex/katex.min.js");
    s.onload = function () { var q = katexPronto; katexPronto = null; q.forEach(function (f) { f(); }); };
    s.onerror = function () { katexPronto = null; };       // senza KaTeX resta l'esercizio già presente nell'HTML
    document.head.appendChild(s);
  }
  function rm(s) {                                          // $...$ -> HTML KaTeX
    return s.replace(/\$([^$]+)\$/g, function (_, t) {
      try { return root.katex.renderToString(t, { throwOnError: true, output: "htmlAndMathml" }); } catch (e) { return t; }
    });
  }
  function applica(card, g) {
    var inst = g(Math.random);
    if (!inst) { return; }
    var testo = card.querySelector(".prova-testo"), det = card.querySelectorAll("details.aiuto");
    if (!testo || det.length < 3) { return; }
    testo.innerHTML = rm(inst.testo);
    [inst.i1, inst.i2, inst.sol].forEach(function (h, i) {
      var corpo = det[i].querySelector(".aiuto-corpo");
      if (corpo) { corpo.innerHTML = /^<p>/.test(h) ? rm(h) : "<p>" + rm(h) + "</p>"; }
      det[i].removeAttribute("open");
    });
  }
  function prepara(card) {
    var g = GEN[card.getAttribute("data-es")];
    if (!g) { return; }
    var fatto = false;
    function avvia() {
      if (fatto) { return; }
      fatto = true;
      caricaKatex(function () {
        applica(card, g);
        var b = document.createElement("button");
        b.type = "button"; b.className = "es-nuovo"; b.textContent = "Un altro esercizio simile";
        b.addEventListener("click", function () { applica(card, g); card.querySelector(".prova-testo").scrollIntoView({ block: "nearest", behavior: "smooth" }); });
        card.appendChild(b);
      });
    }
    if ("IntersectionObserver" in root) {
      var io = new IntersectionObserver(function (e) { if (e.some(function (x) { return x.isIntersecting; })) { io.disconnect(); avvia(); } }, { rootMargin: "300px" });
      io.observe(card);
    } else { avvia(); }
  }
  function init() { Array.prototype.forEach.call(document.querySelectorAll(".prova[data-es]"), prepara); }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})(typeof window !== "undefined" ? window : globalThis);

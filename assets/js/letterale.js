// ORBIT — widget di matematica "Calcolo letterale": operazioni tra monomi e tra polinomi in x.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_letterale.py.
(function () {
  "use strict";
  var APICI = ["", "", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸"];
  function mcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  // un termine num/den · x^g (den > 0)
  function termine(num, g, den) {
    if (num === 0) { return "0"; }
    var s = num < 0 ? "−" : "", n = Math.abs(num), x = g === 0 ? "" : "x" + APICI[g];
    if (den && den !== 1) { return s + n + "/" + den + (x ? " " + x : ""); }
    return s + (n === 1 && x ? "" : n) + x;
  }
  // coefficienti dal grado 0 in su
  function polinomio(c) {
    var out = "", g, t;
    for (g = c.length - 1; g >= 0; g--) {
      if (c[g] === 0) { continue; }
      t = termine(c[g], g);
      out += !out ? t : c[g] < 0 ? " − " + t.slice(1) : " + " + t;
    }
    return out || "0";
  }
  // ---------------------------------------------------------------- monomi a·x^m e b·x^n
  function monomi(a, m, b, n, modo) {
    var r = { a: a, m: m, b: b, n: n, modo: modo, A: termine(a, m), B: termine(b, n), ris: null, perche: "" };
    if (modo === "somma") {
      if (a !== 0 && b !== 0 && m !== n) { r.perche = "Le parti letterali sono diverse: i monomi non sono simili e la somma resta indicata."; }
      else { r.ris = termine(a + b, a !== 0 ? m : n); r.perche = "Monomi simili: si sommano i coefficienti, la parte letterale non cambia."; }
    } else if (modo === "prodotto") {
      r.ris = termine(a * b, m + n); r.perche = "Si moltiplicano i coefficienti e si sommano gli esponenti.";
    } else if (b === 0) { r.perche = "Non si può dividere per zero."; }
    else if (a !== 0 && m < n) { r.perche = "L’esponente del divisore è più grande: il quoziente non è un monomio."; }
    else {
      var d = mcd(a, b), s = b < 0 ? -1 : 1;
      r.ris = termine(s * a / d, a === 0 ? 0 : m - n, Math.abs(b) / d); r.perche = "Si dividono i coefficienti e si sottraggono gli esponenti (x diverso da zero).";
    }
    return r;
  }
  function par(t) { return t.charAt(0) === "−" ? "(" + t + ")" : t; }
  function mnFigura(r) {
    var segno = r.modo === "somma" ? " + " : r.modo === "prodotto" ? " · " : " : ";
    return "<div><p class=\"fz-grande\">" + r.A + segno + par(r.B) + "</p><p class=\"fz-grande\">" + (r.ris === null ? "nessun monomio" : "= " + r.ris) + "</p></div>";
  }
  function mnLettura(r) { return r.perche; }
  // ---------------------------------------------------------------- polinomi ax + b e cx + d
  function polinomi(a, b, c, d, modo) {
    var res = modo === "somma" ? [b + d, a + c] : modo === "differenza" ? [b - d, a - c] : [b * d, a * d + b * c, a * c];
    return { modo: modo, P: polinomio([b, a]), Q: polinomio([d, c]), coeff: res, ris: polinomio(res) };
  }
  function plFigura(r) {
    var segno = r.modo === "somma" ? " + " : r.modo === "differenza" ? " − " : " · ";
    return "<div><p class=\"fz-grande\">(" + r.P + ")" + segno + "(" + r.Q + ")</p><p class=\"fz-grande\">= " + r.ris + "</p></div>";
  }
  function plLettura(r) {
    if (r.modo === "somma") { return "Si tolgono le parentesi e si riducono i termini simili."; }
    if (r.modo === "differenza") { return "Il meno davanti alla parentesi cambia il segno a tutti i termini del secondo polinomio."; }
    return "Ogni termine del primo moltiplica ogni termine del secondo, poi si riducono i simili.";
  }

  // ---------------------------------------------------------------- prodotti notevoli del binomio ax + b
  function notevole(a, b, modo) {
    var c = modo === "quadrato" ? [b * b, 2 * a * b, a * a] : [-b * b, 0, a * a];
    return { a: a, b: b, modo: modo, P: polinomio([b, a]), Q: polinomio([-b, a]), coeff: c, ris: polinomio(c) };
  }
  function pnFigura(r) { return "<div><p class=\"fz-grande\">" + (r.modo === "quadrato" ? "(" + r.P + ")²" : "(" + r.P + ")(" + r.Q + ")") + "</p><p class=\"fz-grande\">= " + r.ris + "</p></div>"; }
  function pnLettura(r) {
    if (r.modo === "differenza") { return "I due termini misti sono opposti e si cancellano: resta il quadrato del primo meno il quadrato del secondo."; }
    if (r.b === 0) { return "Con b uguale a zero resta il quadrato di un monomio."; }
    return "Quadrato del primo, doppio prodotto " + (r.coeff[1] < 0 ? "negativo" : "positivo") + ", quadrato del secondo (sempre positivo).";
  }
  // ---------------------------------------------------------------- cubo di ax + b e somma di cubi
  function cubo(a, b, modo) {
    var c = modo === "cubo" ? [b * b * b, 3 * a * b * b, 3 * a * a * b, a * a * a] : [b * b * b, 0, 0, a * a * a];
    return { a: a, b: b, modo: modo, P: polinomio([b, a]), T: polinomio([b * b, -a * b, a * a]), coeff: c, ris: polinomio(c) };
  }
  function cbFigura(r) { return "<div><p class=\"fz-grande\">" + (r.modo === "cubo" ? "(" + r.P + ")³" : "(" + r.P + ")(" + r.T + ")") + "</p><p class=\"fz-grande\">= " + r.ris + "</p></div>"; }
  function cbLettura(r) {
    if (r.modo === "somma") { return "Il secondo fattore è un falso quadrato: i termini intermedi si cancellano e restano due cubi."; }
    if (r.b < 0) { return "Con il secondo termine negativo i segni del cubo si alternano."; }
    return "Quattro termini, con coefficienti 1, 3, 3, 1.";
  }

  // ---------------------------------------------------------------- divisione: coefficienti dal grado 0 in su, divisore monico
  function dividi(a, b) {
    var r = a.slice(), q = [], g = b.length - 1, i, j, c;
    for (i = 0; i < a.length - g; i++) { q.push(0); }
    for (i = a.length - 1; i >= g; i--) {
      c = r[i]; q[i - g] = c;
      for (j = 0; j <= g; j++) { r[i - g + j] -= c * b[j]; }
    }
    return { q: q, r: r.slice(0, g) };
  }
  var DIVISORI = { meno1: [-1, 1], piu2: [2, 1], quad: [1, 0, 1] };
  function divisione(b, c, modo) {
    var D = [c, b, 0, 1], d = DIVISORI[modo], o = dividi(D, d);
    return { D: D, d: d, q: o.q, r: o.r, A: polinomio(D), B: polinomio(d), Q: polinomio(o.q), R: polinomio(o.r) };
  }
  function dvFigura(r) { return "<div><p class=\"fz-grande\">(" + r.A + ") : (" + r.B + ")</p><p class=\"fz-grande\">quoziente " + r.Q + "</p><p class=\"fz-grande\">resto " + r.R + "</p></div>"; }
  function dvLettura(r) { return r.R === "0" ? "Resto zero: il dividendo è divisibile per il divisore." : "Il resto ha grado minore del divisore: qui la divisione si ferma."; }
  // ---------------------------------------------------------------- Ruffini: x³ + b x² + c x + d diviso (x − k)
  function ruffini(b, c, d, k) {
    var coeff = [1, b, c, d], sotto = [1], prod = [], i;
    for (i = 1; i < 4; i++) { prod.push(k * sotto[i - 1]); sotto.push(coeff[i] + prod[i - 1]); }
    return { k: k, coeff: coeff, prod: prod, sotto: sotto, P: polinomio([d, c, b, 1]), Q: polinomio([sotto[2], sotto[1], sotto[0]]), R: sotto[3] };
  }
  function meno(n) { return String(n).replace("-", "−"); }
  function rfFigura(r) {
    return "<div><p class=\"fz-grande\">(" + r.P + ") : (" + polinomio([-r.k, 1]) + ")</p><p class=\"fz-grande\">coefficienti " + r.coeff.map(meno).join("  ") + "</p><p class=\"fz-grande\">riga in basso " + r.sotto.map(meno).join("  ") + "</p><p class=\"fz-grande\">quoziente " + r.Q + ", resto " + meno(r.R) + "</p></div>";
  }
  function rfLettura(r) { return "Si abbassa il primo coefficiente, poi si moltiplica per " + meno(r.k) + " e si somma, colonna dopo colonna." + (r.R === 0 ? " Resto zero: " + polinomio([-r.k, 1]) + " è un fattore." : ""); }

  function mcd2(a, b) { while (b) { var t = b; b = a % b; a = t; } return a; }
  function raccogli(a, b, modo) {
    if (modo === "totale") {
      var g = mcd2(a, b);
      return { modo: modo, P: polinomio([0, b, a]), F: (g > 1 ? g : "") + "x(" + polinomio([b / g, a / g]) + ")" };
    }
    var s = modo === "segno" ? -a : a;
    return { modo: modo, P: polinomio([s * b, b, s, 1]), F: "(" + polinomio([s, 1]) + ")(" + polinomio([b, 0, 1]) + ")" };
  }
  function rcFigura(r) { return "<div><p class=\"fz-grande\">" + r.P + "</p><p class=\"fz-grande\">= " + r.F + "</p></div>"; }
  function rcLettura(r) { return r.modo === "totale" ? "Si porta fuori ciò che compare in tutti i termini: il massimo dei numeri e la x." : "Si raccoglie a coppie: le due parentesi che compaiono sono uguali e diventano il fattore comune."; }
  function scompone(a, b, modo) {
    var g = mcd2(a, b), p = a / g, q = b / g, n = modo === "cubi" ? 3 : 2, k = Math.pow(g, n), pre = k > 1 ? String(k) : "";
    var meno_ = "(" + polinomio([-q, p]) + ")", piu = "(" + polinomio([q, p]) + ")";
    if (modo === "differenza") { return { modo: modo, g: g, P: polinomio([-b * b, 0, a * a]), F: pre + meno_ + piu }; }
    if (modo === "quadrato") { return { modo: modo, g: g, P: polinomio([b * b, 2 * a * b, a * a]), F: pre + piu + "²" }; }
    return { modo: modo, g: g, P: polinomio([-b * b * b, 0, 0, a * a * a]), F: pre + meno_ + "(" + polinomio([q * q, p * q, p * p]) + ")" };
  }
  function snFigura(r) { return rcFigura(r); }
  function snLettura(r) {
    var t = { differenza: "Differenza di quadrati: somma per differenza delle basi.", quadrato: "Quadrato di binomio: il termine di mezzo è il doppio prodotto delle basi.", cubi: "Differenza di cubi: un binomio per un trinomio." }[r.modo];
    return (r.g > 1 ? "Prima si raccoglie il numero comune. " : "") + t;
  }

  // (kx + a)(x + b)
  function trinomio(a, b, modo) {
    var k = +modo, g = mcd2(k, Math.abs(a)) || 1;
    function fat(c) { return c.length === 2 && c[0] === 0 && c[1] === 1 ? "x" : "(" + polinomio(c) + ")"; }
    return { k: k, a: a, b: b, P: polinomio([a * b, a + k * b, k]), s: a + k * b, p: k * a * b, F: (g > 1 ? String(g) : "") + fat([a / g, k / g]) + fat([b, 1]) };
  }
  function trFigura(r) { return rcFigura(r); }
  function trLettura(r) {
    if (r.k === 1) { return "Servono due numeri con somma " + meno(r.s) + " e prodotto " + meno(r.p) + ": sono " + meno(r.a) + " e " + meno(r.b) + "."; }
    return "Servono due numeri con somma " + meno(r.s) + " e prodotto " + meno(r.p) + ": sono " + meno(r.a) + " e " + meno(r.k * r.b) + ".";
  }
  // fattori: chiave c = binomio (x + c)
  function comuni(a, b, modo) {
    function somma(m, c) { m[c] = (m[c] || 0) + 1; }
    var A = { n: 1, f: {} }, B = { n: 1, f: {} };
    if (modo === "quadrati") { somma(A.f, a); somma(A.f, -a); somma(B.f, b); somma(B.f, b); }
    else if (modo === "trinomio") { somma(A.f, a); somma(A.f, b); somma(B.f, a); somma(B.f, -a); }
    else { A.n = 6; B.n = 4; somma(A.f, a); somma(A.f, a); somma(B.f, a); somma(B.f, b); }
    var D = { n: mcd2(A.n, B.n), f: {} }, M = { n: A.n * B.n / mcd2(A.n, B.n), f: {} };
    Object.keys(A.f).concat(Object.keys(B.f)).forEach(function (c) {
      var i = A.f[c] || 0, j = B.f[c] || 0;
      if (Math.min(i, j)) { D.f[c] = Math.min(i, j); }
      M.f[c] = Math.max(i, j);
    });
    function scrivi(o) {
      var s = Object.keys(o.f).map(Number).sort(function (x, y) { return x - y; }).map(function (c) { return "(" + polinomio([c, 1]) + ")" + (o.f[c] > 1 ? APICI[o.f[c]] : ""); }).join("");
      return s ? (o.n > 1 ? o.n : "") + s : String(o.n);
    }
    return { A: scrivi(A), B: scrivi(B), D: scrivi(D), M: scrivi(M) };
  }
  function mmFigura(r) { return "<div><p class=\"fz-grande\">A = " + r.A + "</p><p class=\"fz-grande\">B = " + r.B + "</p><p class=\"fz-grande\">MCD = " + r.D + "</p><p class=\"fz-grande\">mcm = " + r.M + "</p></div>"; }
  function mmLettura(r) { return r.D === "1" ? "Nessun fattore in comune: il MCD è 1 e il mcm è il prodotto." : "MCD: solo i fattori comuni, con l’esponente minore. mcm: tutti, con l’esponente maggiore."; }

  // 1/(x+a) con 1/(x+b)
  function frazalg(a, b, modo) {
    function bin(c) { return "(" + polinomio([c, 1]) + ")"; }
    var den = a === b ? bin(a) + "²" : bin(Math.min(a, b)) + bin(Math.max(a, b)), segno = modo === "somma" ? "+" : modo === "differenza" ? "−" : ":", R;
    if (modo === "somma") { R = a === b ? "2 / " + bin(a) : "(" + polinomio([a + b, 2]) + ") / (" + den + ")"; }
    else if (modo === "differenza") { R = a === b ? "0" : meno(b - a) + " / (" + den + ")"; }
    else { R = a === b ? "1" : bin(b) + " / " + bin(a); }
    var esclusi = a === b ? [-a] : [-Math.min(a, b), -Math.max(a, b)];
    return { A: "1 / " + bin(a), B: "1 / " + bin(b), segno: segno, R: R, esclusi: esclusi };
  }
  function faFigura(r) {
    function unito(t) { return t.split(" / ").map(function (p) { return p.replace(/ /g, " "); }).join(" / "); }
    return "<div><p class=\"fz-grande\">" + unito(r.A) + "</p><p class=\"fz-grande\">" + r.segno + " " + unito(r.B) + "</p><p class=\"fz-grande\">= " + unito(r.R) + "</p></div>";
  }
  function faLettura(r) { return "Valori esclusi: x diverso da " + r.esclusi.map(meno).join(" e da ") + "."; }

  var API = { frazalg: frazalg, faFigura: faFigura, faLettura: faLettura, trinomio: trinomio, trFigura: trFigura, trLettura: trLettura, comuni: comuni, mmFigura: mmFigura, mmLettura: mmLettura, raccogli: raccogli, rcFigura: rcFigura, rcLettura: rcLettura, scompone: scompone, snFigura: snFigura, snLettura: snLettura, dividi: dividi, divisione: divisione, dvFigura: dvFigura, dvLettura: dvLettura, ruffini: ruffini, rfFigura: rfFigura, rfLettura: rfLettura, notevole: notevole, pnFigura: pnFigura, pnLettura: pnLettura, cubo: cubo, cbFigura: cbFigura, cbLettura: cbLettura, termine: termine, polinomio: polinomio, monomi: monomi, mnFigura: mnFigura, mnLettura: mnLettura, polinomi: polinomi, plFigura: plFigura, plLettura: plLettura };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; }
  if (typeof document === "undefined") { return; }

  // ---------------------------------------------------------------- parte nella pagina
  function widget(id, sigla, campi, modoIniziale, disegna) {
    var box = document.getElementById(id);
    if (!box) { return; }
    var fig = box.querySelector("[data-" + sigla + "='figura']"), lett = box.querySelector("[data-" + sigla + "='lettura']");
    var inp = campi.map(function (c) { return box.querySelector("#" + sigla + "-" + c); });
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-modo]"));
    if (!fig || !lett || inp.some(function (i) { return !i; })) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-" + sigla + "='controlli']"), function (e) { e.hidden = false; });
    var modo = modoIniziale;
    function render() {
      var v = inp.map(function (i, j) {
        var x = parseInt(i.value, 10);
        box.querySelector("[data-val='" + campi[j] + "']").textContent = String(x).replace("-", "−");
        return x;
      });
      var out = disegna(v, modo); fig.innerHTML = out[0]; lett.textContent = out[1];
    }
    inp.forEach(function (i) { i.addEventListener("input", render); });
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        modo = bt.getAttribute("data-modo");
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        render();
      });
    });
    render();
  }
  function init() {
    widget("fa-widget", "fa", ["a", "b"], "somma", function (v, m) { var r = frazalg(v[0], v[1], m); return [faFigura(r), faLettura(r)]; });
    widget("tr-widget", "tr", ["a", "b"], "1", function (v, m) { var r = trinomio(v[0], v[1], m); return [trFigura(r), trLettura(r)]; });
    widget("mm-widget", "mm", ["a", "b"], "quadrati", function (v, m) { var r = comuni(v[0], v[1], m); return [mmFigura(r), mmLettura(r)]; });
    widget("rc-widget", "rc", ["a", "b"], "parziale", function (v, m) { var r = raccogli(v[0], v[1], m); return [rcFigura(r), rcLettura(r)]; });
    widget("sn-widget", "sn", ["a", "b"], "differenza", function (v, m) { var r = scompone(v[0], v[1], m); return [snFigura(r), snLettura(r)]; });
    widget("dv-widget", "dv", ["b", "c"], "meno1", function (v, m) { var r = divisione(v[0], v[1], m); return [dvFigura(r), dvLettura(r)]; });
    widget("rf-widget", "rf", ["b", "c", "d"], "2", function (v, m) { var r = ruffini(v[0], v[1], v[2], +m); return [rfFigura(r), rfLettura(r)]; });
    widget("pn-widget", "pn", ["a", "b"], "quadrato", function (v, m) { var r = notevole(v[0], v[1], m); return [pnFigura(r), pnLettura(r)]; });
    widget("cb-widget", "cb", ["a", "b"], "cubo", function (v, m) { var r = cubo(v[0], v[1], m); return [cbFigura(r), cbLettura(r)]; });
    widget("mn-widget", "mn", ["a", "m", "b", "n"], "prodotto", function (v, m) { var r = monomi(v[0], v[1], v[2], v[3], m); return [mnFigura(r), mnLettura(r)]; });
    widget("pl-widget", "pl", ["a", "b", "c", "d"], "prodotto", function (v, m) { var r = polinomi(v[0], v[1], v[2], v[3], m); return [plFigura(r), plLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

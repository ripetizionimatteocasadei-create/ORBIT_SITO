// ORBIT — widget "un passo alla volta": scegli un'espressione e scorri i passaggi, con l'operazione che tocca evidenziata.
// La pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelta e slider.
// risolvi() è una funzione pura, verificata con sympy da bozze/strumenti/verifica_espressioni.py.
(function () {
  "use strict";
  var MENO = "−";
  // Un'espressione è un albero: numero, oppure {op, a, b}, {op:"^", a, k}, {op:"neg", a}, {g:"(" | "[" | "{", x}
  function num(v) { return { v: v }; }
  function parse(s) {
    var t = s.match(/\d+|[-+*:^()\[\]{}]/g), i = 0, CHIUDE = { "(": ")", "[": "]", "{": "}" };
    function somma() { var x = prodotto(); while (t[i] === "+" || t[i] === "-") { var op = t[i++]; x = { op: op, a: x, b: prodotto() }; } return x; }
    function prodotto() { var x = segno(); while (t[i] === "*" || t[i] === ":") { var op = t[i++]; x = { op: op, a: x, b: segno() }; } return x; }
    function segno() { if (t[i] === "-") { i++; var y = segno(); return y.v !== undefined && !y.pot ? num(-y.v) : { op: "neg", a: y }; } return potenza(); }
    function potenza() { var x = base(); if (t[i] === "^") { i++; x = { op: "^", a: x, k: +t[i++] }; } return x; }
    function base() {
      var c = t[i++];
      if (CHIUDE[c]) {
        var x = somma(); if (t[i++] !== CHIUDE[c]) { throw new Error("parentesi"); }
        return x.v !== undefined ? num(x.v) : { g: c, x: x };
      }
      return num(+c);
    }
    var r = somma(); if (i !== t.length) { throw new Error("sintassi"); }
    return r;
  }
  var PRI = { "+": 1, "-": 1, "*": 2, ":": 2, neg: 3, "^": 4 };
  var CHIUDI = { "(": ")", "[": "]", "{": "}" };
  function scrivi(n, evid, primo) {
    var s;
    if (n.v !== undefined) { s = n.v < 0 ? (primo ? MENO + (-n.v) : "(" + MENO + (-n.v) + ")") : String(n.v); }
    else if (n.g) { s = n.g + scrivi(n.x, evid, true) + CHIUDI[n.g]; }
    else if (n.op === "^") { s = scrivi(n.a, evid, false) + "<sup>" + n.k + "</sup>"; }
    else if (n.op === "neg") { s = MENO + scrivi(n.a, evid, false); }
    else { s = scrivi(n.a, evid, primo) + " " + (n.op === "*" ? "·" : n.op === "-" ? MENO : n.op) + " " + scrivi(n.b, evid, false); }
    return n === evid ? "<mark>" + s + "</mark>" : s;
  }
  // la prossima operazione: dentro la parentesi più interna, poi potenze, poi · e :, poi + e −, da sinistra
  function prossima(radice) {
    var cand = [];
    (function visita(n, prof, ord) {
      if (n.v !== undefined) { return; }
      if (n.g) { visita(n.x, prof + 1, ord); return; }
      visita(n.a, prof, ord);
      if (n.b) { visita(n.b, prof, ord); }
      var pronto = n.a.v !== undefined && (!n.b || n.b.v !== undefined);
      cand.push({ n: n, prof: prof, pri: PRI[n.op], pronto: pronto, pos: cand.length });
    })(radice, 0);
    var pronti = cand.filter(function (c) { return c.pronto; });
    pronti.sort(function (x, y) { return y.prof - x.prof || y.pri - x.pri || x.pos - y.pos; });
    return pronti.length ? pronti[0].n : null;
  }
  function calcola(n) {
    var a = n.a.v, b = n.b ? n.b.v : 0;
    if (n.op === "+") { return a + b; }
    if (n.op === "-") { return a - b; }
    if (n.op === "*") { return a * b; }
    if (n.op === ":") { if (b === 0 || a % b !== 0) { throw new Error("divisione"); } return a / b; }
    if (n.op === "neg") { return -a; }
    return Math.pow(a, n.k);
  }
  var NOMI = { "+": "un'addizione", "-": "una sottrazione", "*": "una moltiplicazione", ":": "una divisione", "^": "una potenza", neg: "un cambio di segno" };
  function sostituisci(n, bersaglio, v) {
    if (n === bersaglio) { return num(v); }
    if (n.v !== undefined) { return n; }
    if (n.g) { var x = sostituisci(n.x, bersaglio, v); return x.v !== undefined ? x : { g: n.g, x: x }; }
    var c = { op: n.op, a: sostituisci(n.a, bersaglio, v) };
    if (n.b) { c.b = sostituisci(n.b, bersaglio, v); }
    if (n.k !== undefined) { c.k = n.k; }
    return c;
  }
  function risolvi(s) {
    var albero = parse(s), passi = [];
    for (;;) {
      var p = prossima(albero);
      if (!p) { passi.push({ html: scrivi(albero, null, true), testo: "Risultato." }); break; }
      var v = calcola(p) + 0;
      passi.push({ html: scrivi(albero, p, true), testo: "Ora tocca a " + NOMI[p.op] + "." });
      albero = sostituisci(albero, p, v);
    }
    return { passi: passi, valore: albero.v };
  }
  function figuraHtml(r, k) {
    return "<ol class=\"ex-passi\">" + r.passi.slice(0, k + 1).map(function (p, i) {
      return "<li>" + (i ? "= " : "") + (i === k ? p.html : p.html.replace(/<\/?mark>/g, "")) + "</li>";
    }).join("") + "</ol>";
  }
  function letturaHtml(r, k) {
    return k === r.passi.length - 1 ? "Fine: il valore dell'espressione è " + (r.valore < 0 ? MENO + (-r.valore) : r.valore) + "."
      : "Passo " + (k + 1) + " di " + (r.passi.length - 1) + ". " + r.passi[k].testo;
  }
  var ESEMPI = { tonde: "12-3*(2-5)", potenze: "(-2)^3+4*(-3)^2-10:(-5)", annidate: "{20-[3*(4-6)^2-2]:5}*(-3)" };
  if (typeof module !== "undefined" && module.exports) { module.exports = { risolvi: risolvi, figuraHtml: figuraHtml, letturaHtml: letturaHtml, ESEMPI: ESEMPI }; }
  if (typeof document === "undefined") { return; }

  function init() {
    var box = document.getElementById("ex-widget");
    if (!box) { return; }
    var fig = box.querySelector("[data-ex='figura']"), lett = box.querySelector("[data-ex='lettura']"), sl = box.querySelector("#ex-k");
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-es-w]"));
    if (!fig || !lett || !sl) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-ex='controlli']"), function (e) { e.hidden = false; });
    var r = risolvi(ESEMPI.tonde);
    function render() {
      var k = +sl.value;
      fig.innerHTML = figuraHtml(r, k); lett.textContent = letturaHtml(r, k);
    }
    function scegli(nome) { r = risolvi(ESEMPI[nome]); sl.max = r.passi.length - 1; sl.value = 0; render(); }
    sl.addEventListener("input", render);
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        scegli(bt.getAttribute("data-es-w"));
      });
    });
    scegli("tonde");
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

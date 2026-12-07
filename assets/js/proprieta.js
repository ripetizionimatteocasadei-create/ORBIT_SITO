// ORBIT — widget "proprietà delle operazioni": scegli un'operazione e tre numeri interi,
// e confronta le due scritture di commutativa, associativa e distributiva (rispetto all'addizione).
// La pagina contiene già la tabella di un esempio (generata da questo stesso file con Node): lo script aggiunge scelta e slider.
// confronta() è una funzione pura, verificata con sympy da bozze/strumenti/verifica_proprieta.py.
(function (root) {
  "use strict";
  var MENO = "−";
  var SIMB = { "+": "+", "-": MENO, "*": "·", ":": ":" };
  var NOMI = { "+": "l'addizione", "-": "la sottrazione", "*": "la moltiplicazione", ":": "la divisione" };

  // ---------------------------------------------------------------- frazioni esatte (i numeri sono piccoli: bastano i Number)
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function F(n, d) { if (d === undefined) { d = 1; } if (d < 0) { n = -n; d = -d; } var g = gcd(n, d); return { n: n / g, d: d / g }; }
  function calcola(o, x, y) {                       // null = operazione non definita (divisione per zero)
    if (x === null || y === null) { return null; }
    if (o === "+") { return F(x.n * y.d + y.n * x.d, x.d * y.d); }
    if (o === "-") { return F(x.n * y.d - y.n * x.d, x.d * y.d); }
    if (o === "*") { return F(x.n * y.n, x.d * y.d); }
    if (y.n === 0) { return null; }
    return F(x.n * y.d, x.d * y.n);
  }
  function uguali(x, y) { return x !== null && y !== null && x.n === y.n && x.d === y.d; }
  function txt(x) {
    if (x === null) { return "non definito"; }
    var s = String(Math.abs(x.n)) + (x.d === 1 ? "" : "/" + x.d);
    return (x.n < 0 ? MENO : "") + s;
  }
  function p(v) { return v < 0 ? "(" + MENO + Math.abs(v) + ")" : String(v); }   // numero dentro un'espressione

  // ---------------------------------------------------------------- funzione pura
  // a, b, c interi; o in "+", "-", "*", ":". Restituisce le tre righe del confronto.
  function confronta(a, b, c, o) {
    var A = F(a), B = F(b), C = F(c), s = " " + SIMB[o] + " ";
    function riga(nome, sx, dx, vs, vd) {
      var esito = (vs === null || vd === null) ? "non definito" : (uguali(vs, vd) ? "uguali" : "diversi");
      return { nome: nome, sx: sx, dx: dx, vs: vs, vd: vd, vsTxt: txt(vs), vdTxt: txt(vd), esito: esito };
    }
    return [
      riga("commutativa", p(a) + s + p(b), p(b) + s + p(a), calcola(o, A, B), calcola(o, B, A)),
      riga("associativa", "(" + p(a) + s + p(b) + ")" + s + p(c), p(a) + s + "(" + p(b) + s + p(c) + ")",
        calcola(o, calcola(o, A, B), C), calcola(o, A, calcola(o, B, C))),
      riga("distributiva", p(a) + s + "(" + p(b) + " + " + p(c) + ")", "(" + p(a) + s + p(b) + ") + (" + p(a) + s + p(c) + ")",
        calcola(o, A, calcola("+", B, C)), calcola("+", calcola(o, A, B), calcola(o, A, C)))
    ];
  }

  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  var ESITO = { "uguali": "uguali ✓", "diversi": "diversi ✗", "non definito": "non definito" };
  var CLASSE = { "uguali": "pr-ok", "diversi": "pr-no", "non definito": "pr-nd" };

  // Corpo della tabella (stesso HTML nella versione statica e in quella interattiva)
  function righeHtml(r) {
    return r.map(function (t) {
      return "<tr><th scope=\"row\">" + t.nome + "</th><td>" + esc(t.sx) + " = <b>" + esc(t.vsTxt) + "</b></td><td>" +
        esc(t.dx) + " = <b>" + esc(t.vdTxt) + "</b></td><td class=\"" + CLASSE[t.esito] + "\">" + ESITO[t.esito] + "</td></tr>";
    }).join("");
  }
  function lettura(r, o) {
    var v = r.map(function (t) { return t.nome + " " + (t.esito === "uguali" ? "sì" : (t.esito === "diversi" ? "no" : "non definita")); });
    return "Con " + NOMI[o] + " e questi numeri: " + v.join(", ") + ".";
  }

  if (typeof module !== "undefined" && module.exports) { module.exports = { confronta: confronta, righeHtml: righeHtml, lettura: lettura }; }
  if (typeof document === "undefined") { return; }

  // ---------------------------------------------------------------- parte nella pagina
  function init() {
    var box = document.getElementById("prop-widget");
    if (!box) { return; }
    var corpo = box.querySelector("[data-pr='righe']"), lett = box.querySelector("[data-pr='lettura']");
    var ctl = box.querySelectorAll("[data-pr='controlli']");
    var inp = { a: box.querySelector("#pr-a"), b: box.querySelector("#pr-b"), c: box.querySelector("#pr-c") };
    var val = { a: box.querySelector("[data-val='a']"), b: box.querySelector("[data-val='b']"), c: box.querySelector("[data-val='c']") };
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-op]"));
    if (!corpo || !lett || !ctl.length || !inp.a || !inp.b || !inp.c) { return; }
    Array.prototype.forEach.call(ctl, function (e) { e.hidden = false; });
    var o = "-";
    bott.forEach(function (bt) { if (bt.getAttribute("aria-pressed") === "true") { o = bt.getAttribute("data-op"); } });
    function n(v) { return v < 0 ? MENO + Math.abs(v) : String(v); }
    function render() {
      var a = parseInt(inp.a.value, 10), b = parseInt(inp.b.value, 10), c = parseInt(inp.c.value, 10);
      val.a.textContent = n(a); val.b.textContent = n(b); val.c.textContent = n(c);
      var r = confronta(a, b, c, o);
      corpo.innerHTML = righeHtml(r);
      lett.textContent = lettura(r, o);
    }
    ["a", "b", "c"].forEach(function (k) { inp[k].addEventListener("input", render); });
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        o = bt.getAttribute("data-op");
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        render();
      });
    });
    render();
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})(typeof window !== "undefined" ? window : globalThis);

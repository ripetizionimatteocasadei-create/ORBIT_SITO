// ORBIT — widget "divisori e multipli": scegli due numeri e guarda i divisori comuni (MCD) o i multipli del maggiore (mcm).
// La pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelta e slider.
// calcola() è una funzione pura, verificata con sympy da bozze/strumenti/verifica_multipli.py.
(function () {
  "use strict";
  function divisori(n) { var v = []; for (var d = 1; d <= n; d++) { if (n % d === 0) { v.push(d); } } return v; }
  function calcola(a, b) {
    var da = divisori(a), db = divisori(b);
    var comuni = da.filter(function (d) { return db.indexOf(d) >= 0; });
    var grande = Math.max(a, b), piccolo = Math.min(a, b), multipli = [], k = 1;
    while (true) { multipli.push(grande * k); if ((grande * k) % piccolo === 0) { break; } k++; }
    return { a: a, b: b, divA: da, divB: db, comuni: comuni, mcd: comuni[comuni.length - 1], grande: grande, piccolo: piccolo, multipli: multipli, mcm: multipli[multipli.length - 1] };
  }
  function chip(t, cl) { return "<span class=\"pw-chip" + (cl ? " " + cl : "") + "\">" + t + "</span>"; }
  function figuraHtml(r, modo) {
    if (modo === "mcm") {
      return "<div class=\"md-blocco\"><p class=\"md-tit\">Multipli di " + r.grande + ": quale è il primo divisibile per " + r.piccolo + "?</p><div class=\"pw-riga\">" +
        r.multipli.map(function (m) { return chip(m, m === r.mcm ? "si" : "no"); }).join("") + "</div></div>";
    }
    return [[r.a, r.divA], [r.b, r.divB]].map(function (x) {
      return "<div class=\"md-blocco\"><p class=\"md-tit\">Divisori di " + x[0] + "</p><div class=\"pw-riga\">" +
        x[1].map(function (d) { return chip(d, d === r.mcd ? "si" : (r.comuni.indexOf(d) >= 0 ? "comune" : "no")); }).join("") + "</div></div>";
    }).join("");
  }
  function letturaHtml(r, modo) {
    if (modo === "mcm") {
      var n = r.multipli.length;
      return "Il primo multiplo di " + r.grande + " che è anche multiplo di " + r.piccolo + " è il " + n + "º: mcm(" + r.a + ", " + r.b + ") = " + r.mcm + ".";
    }
    return "Divisori comuni: " + r.comuni.join(", ") + ". Il più grande è MCD(" + r.a + ", " + r.b + ") = " + r.mcd + "." + (r.mcd === 1 ? " I due numeri sono primi tra loro." : "");
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { calcola: calcola, figuraHtml: figuraHtml, letturaHtml: letturaHtml }; }
  if (typeof document === "undefined") { return; }

  function init() {
    var box = document.getElementById("md-widget");
    if (!box) { return; }
    var fig = box.querySelector("[data-md='figura']"), lett = box.querySelector("[data-md='lettura']");
    var inp = { a: box.querySelector("#md-a"), b: box.querySelector("#md-b") };
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-modo]"));
    if (!fig || !lett || !inp.a || !inp.b) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-md='controlli']"), function (e) { e.hidden = false; });
    var modo = "mcd";
    function render() {
      var a = parseInt(inp.a.value, 10), b = parseInt(inp.b.value, 10);
      box.querySelector("[data-val='a']").textContent = a; box.querySelector("[data-val='b']").textContent = b;
      var r = calcola(a, b);
      fig.innerHTML = figuraHtml(r, modo); lett.textContent = letturaHtml(r, modo);
    }
    inp.a.addEventListener("input", render); inp.b.addEventListener("input", render);
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        modo = bt.getAttribute("data-modo");
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        render();
      });
    });
    render();
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

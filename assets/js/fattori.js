// ORBIT — widget "scomponi a passi": scegli un numero e dividi ogni volta per il più piccolo fattore primo.
// La pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelta e slider.
// scomponi() è una funzione pura, verificata con sympy da bozze/strumenti/verifica_fattori.py.
(function () {
  "use strict";
  var APICI = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  function apice(k) { return String(k).split("").map(function (c) { return APICI[+c]; }).join(""); }
  // n intero >= 2
  function scomponi(n) {
    var passi = [], m = n, p = 2, fattori = [];
    while (m > 1) {
      if (p * p > m) { p = m; }
      if (m % p === 0) {
        passi.push([m, p]); m = m / p;
        var u = fattori[fattori.length - 1];
        if (u && u[0] === p) { u[1]++; } else { fattori.push([p, 1]); }
      } else { p++; }
    }
    return { n: n, passi: passi, fattori: fattori, primo: passi.length === 1,
      testo: fattori.map(function (f) { return f[0] + (f[1] > 1 ? apice(f[1]) : ""); }).join(" · ") };
  }
  // modo: "colonna" (la riga verticale) oppure "albero" (una divisione per riga)
  function figuraHtml(r, modo) {
    if (modo === "albero") {
      return "<ol class=\"ff-albero\">" + r.passi.map(function (x) {
        return "<li><span class=\"pw-chip no\">" + x[0] + "</span> = <span class=\"pw-chip si\">" + x[1] + "</span> · <span class=\"pw-chip no\">" + x[0] / x[1] + "</span></li>";
      }).join("") + "</ol>";
    }
    return "<table class=\"ff-col\"><tbody>" + r.passi.map(function (x) { return "<tr><td>" + x[0] + "</td><td>" + x[1] + "</td></tr>"; }).join("") + "<tr><td>1</td><td></td></tr></tbody></table>";
  }
  function letturaHtml(r) {
    return r.primo ? r.n + " è un numero primo: l'unico fattore è se stesso." : r.n + " = " + r.testo + ".";
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { scomponi: scomponi, figuraHtml: figuraHtml, letturaHtml: letturaHtml }; }
  if (typeof document === "undefined") { return; }

  function init() {
    var box = document.getElementById("ff-widget");
    if (!box) { return; }
    var fig = box.querySelector("[data-ff='figura']"), lett = box.querySelector("[data-ff='lettura']");
    var num = box.querySelector("#ff-num"), sl = box.querySelector("#ff-n");
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-modo]"));
    if (!fig || !lett || !num || !sl) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-ff='controlli']"), function (e) { e.hidden = false; });
    var modo = "colonna", n = parseInt(num.value, 10);
    function render() { var r = scomponi(n); fig.innerHTML = figuraHtml(r, modo); lett.textContent = letturaHtml(r); }
    num.addEventListener("input", function () {
      var v = num.value.replace(/\D/g, "").slice(0, 6);
      if (v !== num.value) { num.value = v; }
      if (+v < 2) { return; }
      n = +v; sl.value = Math.min(n, 2000); render();
    });
    sl.addEventListener("input", function () { n = +sl.value; num.value = n; render(); });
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

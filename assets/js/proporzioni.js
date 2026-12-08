// ORBIT — widget di matematica: percentuali (barra) e proprietà delle proporzioni.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_proporzioni.py.
(function () {
  "use strict";
  function num(x) { return String(x).replace(".", ","); }
  // ---------------------------------------------------------------- percentuali: p multiplo di 5, n multiplo di 20 (tutto intero)
  function percento(p, n, modo) {
    var parte = p * n / 100;
    return { p: p, n: n, modo: modo, parte: parte, finale: modo === "sconto" ? n - parte : modo === "aumento" ? n + parte : parte };
  }
  function pcFigura(r) {
    return "<svg viewBox=\"0 0 300 60\" role=\"img\" aria-label=\"Barra: " + r.p + " per cento di " + r.n + "\" style=\"width:100%;max-width:420px;height:auto\">" +
      "<rect x=\"1\" y=\"10\" width=\"298\" height=\"40\" rx=\"8\" fill=\"rgba(255,255,255,.07)\" stroke=\"rgba(255,255,255,.35)\"/>" +
      "<rect x=\"1\" y=\"10\" width=\"" + (298 * r.p / 100).toFixed(1) + "\" height=\"40\" rx=\"8\" fill=\"#F2811D\"/></svg>";
  }
  function pcLettura(r) {
    var base = "Il " + r.p + "% di " + r.n + " è " + r.parte + ".";
    if (r.modo === "sconto") { return base + " Con lo sconto restano " + r.n + " − " + r.parte + " = " + r.finale + "."; }
    if (r.modo === "aumento") { return base + " Con l’aumento si arriva a " + r.n + " + " + r.parte + " = " + r.finale + "."; }
    return base;
  }
  // ---------------------------------------------------------------- proporzioni: a : b = (a·k) : (b·k)
  function proporzione(a, b, k, modo) {
    var c = a * k, d = b * k, t = [a, b, c, d];
    if (modo === "permutare") { t = [a, c, b, d]; }
    if (modo === "invertire") { t = [b, a, d, c]; }
    if (modo === "comporre") { t = [a + b, a, c + d, c]; }
    return { a: a, b: b, k: k, modo: modo, t: t, estremi: t[0] * t[3], medi: t[1] * t[2] };
  }
  function ppFigura(r) { var t = r.t; return "<div><p class=\"fz-grande\">" + t[0] + " : " + t[1] + " = " + t[2] + " : " + t[3] + "</p></div>"; }
  function ppLettura(r) {
    var t = r.t;
    return "Estremi: " + t[0] + " · " + t[3] + " = " + r.estremi + ". Medi: " + t[1] + " · " + t[2] + " = " + r.medi + ". I due prodotti sono uguali: la proporzione è vera.";
  }

  // ---------------------------------------------------------------- grandezze: diretta y = k·x, inversa y = 12k / x
  function grandezze(k, x, modo) {
    var inv = modo === "inversa", c = inv ? 12 * k : k;
    return { k: k, x: x, inv: inv, c: c, y: inv ? c / x : c * x };
  }
  function y1(v) { return num(Math.round(v * 10) / 10); }
  function gpFigura(r) {
    var ymax = r.inv ? r.c : r.c * 12, X = function (x) { return 20 + x * 22; }, Y = function (y) { return 200 - y / ymax * 180; };
    var punti = "";
    for (var x = 1; x <= 12; x++) {
      var y = r.inv ? r.c / x : r.c * x;
      punti += "<circle cx=\"" + X(x) + "\" cy=\"" + Y(y).toFixed(1) + "\" r=\"" + (x === r.x ? 8 : 4) + "\" fill=\"" + (x === r.x ? "#F2811D" : "#22D3EE") + "\"/>";
    }
    return "<svg viewBox=\"0 0 300 220\" role=\"img\" aria-label=\"Grafico della proporzionalità " + (r.inv ? "inversa" : "diretta") + "\" style=\"width:100%;max-width:420px;height:auto\">" +
      "<path d=\"M20 10V200H292\" fill=\"none\" stroke=\"rgba(255,255,255,.4)\"/>" + punti + "</svg>";
  }
  function gpLettura(r) {
    var segno = Math.abs(r.y - Math.round(r.y * 10) / 10) < 1e-9 ? " = " : " ≈ ";
    return "x = " + r.x + ", y" + segno + y1(r.y) + ". " + (r.inv ? "Il prodotto x · y vale sempre " + r.c + "." : "Il rapporto y : x vale sempre " + r.c + ".");
  }

  var API = { grandezze: grandezze, gpFigura: gpFigura, gpLettura: gpLettura, percento: percento, pcFigura: pcFigura, pcLettura: pcLettura, proporzione: proporzione, ppFigura: ppFigura, ppLettura: ppLettura };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; }
  if (typeof document === "undefined") { return; }

  // ---------------------------------------------------------------- parte nella pagina
  function widget(id, sigla, campi, modoIniziale, disegna) {
    var box = document.getElementById(id);
    if (!box) { return; }
    var fig = box.querySelector("[data-" + sigla + "='figura']"), lett = box.querySelector("[data-" + sigla + "='lettura']");
    var inp = campi.map(function (c) { return box.querySelector("#" + sigla + "-" + c[0]); });
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-modo]"));
    if (!fig || !lett || inp.some(function (i) { return !i; })) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-" + sigla + "='controlli']"), function (e) { e.hidden = false; });
    var modo = modoIniziale;
    function render() {
      var v = inp.map(function (i, j) {
        var x = parseInt(i.value, 10);
        box.querySelector("[data-val='" + campi[j][0] + "']").textContent = campi[j][1](x);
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
    widget("gp-widget", "gp", [["k", num], ["x", num]], "diretta",
      function (v, m) { var r = grandezze(v[0], v[1], m); return [gpFigura(r), gpLettura(r)]; });
    widget("pc-widget", "pc", [["p", function (p) { return p + "%"; }], ["n", num]], "parte",
      function (v, m) { var r = percento(v[0], v[1], m); return [pcFigura(r), pcLettura(r)]; });
    widget("pp-widget", "pp", [["a", num], ["b", num], ["k", num]], "base",
      function (v, m) { var r = proporzione(v[0], v[1], v[2], m); return [ppFigura(r), ppLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

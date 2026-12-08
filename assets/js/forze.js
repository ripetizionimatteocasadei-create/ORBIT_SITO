// ORBIT — widget di fisica "Le forze": peso sui diversi pianeti; molla e legge di Hooke.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_forze.py.
(function () {
  "use strict";
  function num(x) { return String(x).replace(".", ","); }
  var LUOGHI = { "98": "sulla Terra", "16": "sulla Luna", "37": "su Marte", "248": "su Giove" };
  // ---------------------------------------------------------------- peso: massa in kg, g10 = g in decimi di N/kg
  function peso(m, g10) { return { m: m, g10: g10, g: g10 / 10, P: m * g10 / 10, luogo: LUOGHI[g10] }; }
  function fpFigura(r) { return "<div><p class=\"fz-grande\">P = " + r.m + " · " + num(r.g) + "</p><p class=\"fz-grande\">= " + num(r.P) + " N</p><p class=\"fz-grande\">massa: " + r.m + " kg</p></div>"; }
  function fpLettura(r) { return "Un corpo di " + r.m + " kg " + r.luogo + " (g = " + num(r.g) + " N/kg) pesa " + num(r.P) + " N. La massa resta " + r.m + " kg."; }
  // ---------------------------------------------------------------- molla: forza F in N, costante k in N/m
  function molla(k, F) { return { k: k, F: F, cm: 100 * F / k }; }
  function arr(x) { return Math.round(x * 10) / 10; }
  function hkFigura(r, modo) {
    var apri = "<svg viewBox=\"0 0 300 200\" role=\"img\" aria-label=\"" + (modo === "grafico" ? "Grafico forza-allungamento" : "Molla allungata da una forza di " + r.F + " newton") + "\" style=\"width:100%;max-width:420px;height:auto\">";
    if (modo === "grafico") {
      var X = function (cm) { return 30 + cm * 2.5; }, Y = function (F) { return 180 - F * 16; };
      return apri + "<path d=\"M30 10V180H290\" fill=\"none\" stroke=\"rgba(255,255,255,.4)\"/><path d=\"M30 180L" + X(1000 / r.k).toFixed(1) + " " + Y(10) + "\" stroke=\"#22D3EE\" stroke-width=\"3\"/>" +
        "<circle cx=\"" + X(r.cm).toFixed(1) + "\" cy=\"" + Y(r.F) + "\" r=\"7\" fill=\"#F2811D\"/></svg>";
    }
    var lung = 50 + Math.min(r.cm, 100), d = "M150 10", i, passo = lung / 12;
    for (i = 1; i < 12; i++) { d += "L" + (i % 2 ? 128 : 172) + " " + (10 + i * passo).toFixed(1); }
    d += "L150 " + (10 + lung);
    return apri + "<path d=\"M100 10H200\" stroke=\"#fff\" stroke-width=\"4\"/><path d=\"" + d + "\" fill=\"none\" stroke=\"#22D3EE\" stroke-width=\"3\"/>" +
      "<rect x=\"130\" y=\"" + (10 + lung) + "\" width=\"40\" height=\"30\" rx=\"5\" fill=\"#F2811D\"/></svg>";
  }
  function hkLettura(r) {
    var x = arr(r.cm), segno = Math.abs(r.cm - x) < 1e-9 ? " = " : " ≈ ";
    return "Costante " + r.k + " N/m, forza " + r.F + " N: allungamento" + segno + num(x) + " cm.";
  }

  var API = { peso: peso, fpFigura: fpFigura, fpLettura: fpLettura, molla: molla, hkFigura: hkFigura, hkLettura: hkLettura };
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
        box.querySelector("[data-val='" + campi[j][0] + "']").textContent = x + campi[j][1];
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
    widget("fp-widget", "fp", [["m", " kg"]], "98", function (v, m) { var r = peso(v[0], +m); return [fpFigura(r), fpLettura(r)]; });
    widget("hk-widget", "hk", [["k", " N/m"], ["f", " N"]], "molla", function (v, m) { var r = molla(v[0], v[1]); return [hkFigura(r, m), hkLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

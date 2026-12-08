// ORBIT — widget di matematica "Insiemi e logica": connettivi; quantificatori e negazione.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate da bozze/strumenti/verifica_logica.py.
(function () {
  "use strict";
  function vf(b) { return b ? "vera" : "falsa"; }
  var SIMBOLI = { e: "p ∧ q", o: "p ∨ q", non: "¬p", allora: "p ⇒ q" };
  // ---------------------------------------------------------------- connettivi: p, q = 0 (falsa) oppure 1 (vera)
  function connettivo(p, q, modo) {
    var r = modo === "e" ? p && q : modo === "o" ? p || q : modo === "non" ? !p : !p || q;
    return { p: !!p, q: !!q, modo: modo, r: !!r };
  }
  function lgFigura(c) {
    return "<div><p class=\"fz-grande\">p è " + vf(c.p) + "</p><p class=\"fz-grande\">q è " + vf(c.q) + "</p><p class=\"fz-grande\">" + SIMBOLI[c.modo] + " è " + vf(c.r) + "</p></div>";
  }
  function lgLettura(c) {
    if (c.modo === "e") { return "La congiunzione è vera soltanto quando p e q sono vere entrambe."; }
    if (c.modo === "o") { return "La disgiunzione è falsa soltanto quando p e q sono false entrambe."; }
    if (c.modo === "non") { return "La negazione scambia vero e falso; q qui non conta."; }
    return "L’implicazione è falsa soltanto quando p è vera e q è falsa.";
  }
  // ---------------------------------------------------------------- quantificatori: cinque numeri da a con passo d; proprietà «x è pari»
  function quantificatore(a, d, modo) {
    var A = [0, 1, 2, 3, 4].map(function (i) { return a + i * d; });
    var pari = A.filter(function (x) { return x % 2 === 0; }), dispari = A.filter(function (x) { return x % 2 !== 0; });
    var ogni = dispari.length === 0, esiste = pari.length > 0;
    return { a: a, d: d, modo: modo, A: A, pari: pari, dispari: dispari, r: modo === "ogni" ? ogni : modo === "esiste" ? esiste : !ogni };
  }
  function qnFigura(r) {
    var frase = r.modo === "ogni" ? "∀x ∈ A, x è pari" : r.modo === "esiste" ? "∃x ∈ A, x è pari" : "∃x ∈ A, x non è pari";
    return "<div><p class=\"fz-grande\">A = {" + r.A.join(", ") + "}</p><p class=\"fz-grande\">" + frase + "</p><p class=\"fz-grande\">frase " + vf(r.r) + "</p></div>";
  }
  function qnLettura(r) {
    if (r.modo === "ogni") { return r.r ? "Tutti gli elementi sono pari: nessun controesempio." : "Basta un controesempio: " + r.dispari[0] + " non è pari."; }
    if (r.modo === "esiste") { return r.r ? "Basta un esempio: " + r.pari[0] + " è pari." : "Nessun elemento è pari: li hai controllati tutti."; }
    return (r.r ? "La negazione è vera: " + r.dispari[0] + " non è pari." : "La negazione è falsa: sono tutti pari.") + " Ha sempre il valore opposto di «per ogni».";
  }

  var API = { connettivo: connettivo, lgFigura: lgFigura, lgLettura: lgLettura, quantificatore: quantificatore, qnFigura: qnFigura, qnLettura: qnLettura };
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
    var verita = function (x) { return x ? "vera" : "falsa"; }, num = function (x) { return String(x); };
    widget("lg-widget", "lg", [["p", verita], ["q", verita]], "e", function (v, m) { var c = connettivo(v[0], v[1], m); return [lgFigura(c), lgLettura(c)]; });
    widget("qn-widget", "qn", [["a", num], ["d", num]], "ogni", function (v, m) { var r = quantificatore(v[0], v[1], m); return [qnFigura(r), qnLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

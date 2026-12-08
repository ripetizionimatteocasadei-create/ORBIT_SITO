// ORBIT — widget di matematica "Insiemi e logica": rappresentazioni di un insieme; unione, intersezione, differenza.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate da bozze/strumenti/verifica_insiemi.py.
(function () {
  "use strict";
  function graffe(v) { return v.length ? "{" + v.join(", ") + "}" : "∅"; }
  function svg(vb, etichetta, corpo) {
    return "<svg viewBox=\"" + vb + "\" role=\"img\" aria-label=\"" + etichetta + "\" style=\"width:100%;max-width:420px;height:auto\">" + corpo + "</svg>";
  }
  function testo(x, y, t, colore, dim) { return "<text x=\"" + x + "\" y=\"" + y + "\" text-anchor=\"middle\" style=\"font-size:" + (dim || 15) + "px;fill:" + (colore || "#fff") + "\">" + t + "</text>"; }
  // ---------------------------------------------------------------- un insieme: i multipli di k da k fino a n
  function multipli(k, n) { var v = []; for (var x = k; x <= n; x += k) { v.push(x); } return { k: k, n: n, el: v }; }
  function isFigura(r, modo) {
    if (modo === "caratteristica") { return "<div><p class=\"fz-grande\">A = {x ∈ ℕ | x è multiplo di " + r.k + ", 0 &lt; x ≤ " + r.n + "}</p></div>"; }
    if (modo === "venn") {
      var c = "<ellipse cx=\"150\" cy=\"90\" rx=\"140\" ry=\"80\" fill=\"rgba(34,211,238,.12)\" stroke=\"#22D3EE\" stroke-width=\"2\"/>" + testo(20, 20, "A", "#22D3EE", 18);
      var perRiga = 5, righe = Math.ceil(r.el.length / perRiga);
      r.el.forEach(function (x, i) {
        var riga = Math.floor(i / perRiga), inRiga = Math.min(perRiga, r.el.length - riga * perRiga), col = i % perRiga;
        c += testo(150 + (col - (inRiga - 1) / 2) * 42, 95 + (riga - (righe - 1) / 2) * 24, x);
      });
      return svg("0 0 300 180", "Diagramma di Venn dell'insieme " + graffe(r.el), c);
    }
    return "<div><p class=\"fz-grande\">A = " + graffe(r.el) + "</p></div>";
  }
  function isLettura(r, modo) {
    var q = r.el.length, quanti = "L’insieme ha " + q + (q === 1 ? " elemento." : " elementi.");
    return (modo === "caratteristica" ? "Rappresentazione per caratteristica: dice la regola, non i numeri. " : modo === "venn" ? "Diagramma di Venn: gli elementi stanno dentro la linea chiusa. " : "Rappresentazione per elencazione. ") + quanti;
  }
  // ---------------------------------------------------------------- operazioni: multipli di a e di b tra 1 e 12
  function operazione(a, b, modo) {
    var U = [], A = [], B = [], R = [], x;
    for (x = 1; x <= 12; x++) {
      var inA = x % a === 0, inB = x % b === 0;
      U.push(x);
      if (inA) { A.push(x); }
      if (inB) { B.push(x); }
      if (modo === "intersezione" ? inA && inB : modo === "differenza" ? inA && !inB : inA || inB) { R.push(x); }
    }
    return { a: a, b: b, modo: modo, A: A, B: B, R: R };
  }
  function uiFigura(r) {
    var c = "<rect x=\"2\" y=\"2\" width=\"316\" height=\"196\" rx=\"12\" fill=\"none\" stroke=\"rgba(255,255,255,.3)\"/>" +
      "<circle cx=\"125\" cy=\"100\" r=\"78\" fill=\"rgba(34,211,238,.12)\" stroke=\"#22D3EE\" stroke-width=\"2\"/>" +
      "<circle cx=\"195\" cy=\"100\" r=\"78\" fill=\"rgba(124,108,249,.12)\" stroke=\"#7C6CF9\" stroke-width=\"2\"/>" +
      testo(60, 28, "A", "#22D3EE", 18) + testo(260, 28, "B", "#7C6CF9", 18);
    var zone = { a: [], ab: [], b: [], fuori: [] };
    for (var x = 1; x <= 12; x++) {
      var inA = r.A.indexOf(x) >= 0, inB = r.B.indexOf(x) >= 0;
      zone[inA ? (inB ? "ab" : "a") : (inB ? "b" : "fuori")].push(x);
    }
    var posti = { a: [75, 2], ab: [160, 1], b: [245, 2] };
    Object.keys(posti).forEach(function (z) {
      var v = zone[z], col = posti[z][1], righe = Math.ceil(v.length / col);
      v.forEach(function (n, i) {
        c += testo(posti[z][0] + (col === 2 ? (i % 2 - 0.5) * 28 : 0), 105 + (Math.floor(i / col) - (righe - 1) / 2) * 20, n, r.R.indexOf(n) >= 0 ? "#F9A752" : "#8A97AE", r.R.indexOf(n) >= 0 ? 17 : 14);
      });
    });
    zone.fuori.forEach(function (n, i) { c += testo(20 + i * 26, 192, n, "#8A97AE", 12); });
    return svg("0 0 320 200", "Diagramma di Venn: in evidenza " + graffe(r.R), c);
  }
  function uiLettura(r) {
    var nome = r.modo === "intersezione" ? "A ∩ B" : r.modo === "differenza" ? "A − B" : "A ∪ B";
    return "A: multipli di " + r.a + ". B: multipli di " + r.b + " (tra 1 e 12). " + nome + " = " + graffe(r.R) + ", in arancione.";
  }

  var API = { multipli: multipli, isFigura: isFigura, isLettura: isLettura, operazione: operazione, uiFigura: uiFigura, uiLettura: uiLettura };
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
        box.querySelector("[data-val='" + campi[j] + "']").textContent = x;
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
    widget("is-widget", "is", ["k", "n"], "elenco", function (v, m) { var r = multipli(v[0], v[1]); return [isFigura(r, m), isLettura(r, m)]; });
    widget("ui-widget", "ui", ["a", "b"], "unione", function (v, m) { var r = operazione(v[0], v[1], m); return [uiFigura(r), uiLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

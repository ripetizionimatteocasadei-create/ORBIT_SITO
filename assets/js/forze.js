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

  // ---------------------------------------------------------------- attrito su piano orizzontale: massa in kg, forza applicata in N
  var SUPERFICI = { legno: [50, 30, "legno su legno"], gomma: [100, 80, "gomma su asfalto"], ghiaccio: [3, 2, "acciaio su ghiaccio"] };   // coefficienti in centesimi, valori indicativi
  function attrito(m, F, sup) {
    var s = SUPERFICI[sup], max = s[0] * m * 98 / 1000, din = s[1] * m * 98 / 1000, fermo = F * 1000 <= s[0] * m * 98;
    return { m: m, F: F, sup: sup, nome: s[2], max: max, din: din, fermo: fermo, A: fermo ? F : din };
  }
  function n1(x) { return num(Math.round(x * 10 + 1e-7) / 10); }
  function atFigura(r) { return "<div><p class=\"fz-grande\">" + r.nome + "</p><p class=\"fz-grande\">massimo statico " + n1(r.max) + " N</p><p class=\"fz-grande\">attrito " + n1(r.A) + " N</p></div>"; }
  function atLettura(r) {
    if (r.F === 0) { return "Nessuna spinta: il blocco è fermo e l’attrito è nullo."; }
    return r.fermo ? "Spingi con " + r.F + " N e il blocco resta fermo: l’attrito statico pareggia la spinta." : "Spingi con " + r.F + " N, oltre il massimo: il blocco scivola e l’attrito dinamico vale " + n1(r.din) + " N.";
  }
  // ---------------------------------------------------------------- reazione di un tavolo: massa in kg, forza verticale in N
  function vincolo(m, F, modo) {
    var P = m * 98 / 10, tot = modo === "spinge" ? (m * 98 + F * 10) / 10 : modo === "solleva" ? (m * 98 - F * 10) / 10 : P;
    return { m: m, F: modo === "appoggio" ? 0 : F, modo: modo, P: P, N: Math.max(0, tot), stacca: tot < 0 };
  }
  function rvFigura(r) { return "<div><p class=\"fz-grande\">peso " + n1(r.P) + " N</p><p class=\"fz-grande\">" + (r.modo === "spinge" ? "spinta in giù " + r.F + " N" : r.modo === "solleva" ? "tiro in su " + r.F + " N" : "nessun’altra forza") + "</p><p class=\"fz-grande\">reazione N = " + n1(r.N) + " N</p></div>"; }
  function rvLettura(r) {
    if (r.stacca) { return "Il tiro supera il peso: il blocco si stacca dal tavolo e la reazione è nulla."; }
    if (r.modo === "spinge") { return "Premi dall’alto: il tavolo deve reggere peso e spinta insieme."; }
    if (r.modo === "solleva") { return "Tiri verso l’alto: il tavolo regge soltanto la parte di peso che non reggi tu."; }
    return "Blocco appoggiato e basta: la reazione ha la stessa intensità del peso.";
  }

  var API = { attrito: attrito, atFigura: atFigura, atLettura: atLettura, vincolo: vincolo, rvFigura: rvFigura, rvLettura: rvLettura, peso: peso, fpFigura: fpFigura, fpLettura: fpLettura, molla: molla, hkFigura: hkFigura, hkLettura: hkLettura };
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
    widget("at-widget", "at", [["m", " kg"], ["f", " N"]], "legno", function (v, m) { var r = attrito(v[0], v[1], m); return [atFigura(r), atLettura(r)]; });
    widget("rv-widget", "rv", [["m", " kg"], ["f", " N"]], "appoggio", function (v, m) { var r = vincolo(v[0], v[1], m); return [rvFigura(r), rvLettura(r)]; });
    widget("fp-widget", "fp", [["m", " kg"]], "98", function (v, m) { var r = peso(v[0], +m); return [fpFigura(r), fpLettura(r)]; });
    widget("hk-widget", "hk", [["k", " N/m"], ["f", " N"]], "molla", function (v, m) { var r = molla(v[0], v[1]); return [hkFigura(r, m), hkLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

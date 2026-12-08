// ORBIT — widget del blocco di fisica "I vettori": direzione, verso e modulo; somma e differenza.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_vettori.py.
(function () {
  "use strict";
  var P = 20;   // pixel per unità
  var VERSI = ["est", "nord-est", "nord", "nord-ovest", "ovest", "sud-ovest", "sud", "sud-est"];
  var RETTE = ["orizzontale (ovest-est)", "inclinata (sud-ovest – nord-est)", "verticale (sud-nord)", "inclinata (nord-ovest – sud-est)"];
  function it(x) { return x.toFixed(1).replace(".", ",").replace(",0", ""); }
  function n2(x) { return Math.round(x * 100) / 100; }
  // freccia da (x1,y1) a (x2,y2), coordinate matematiche in unità (y verso l'alto)
  function freccia(x1, y1, x2, y2, colore, tratteggio) {
    var X1 = x1 * P, Y1 = -y1 * P, X2 = x2 * P, Y2 = -y2 * P, dx = X2 - X1, dy = Y2 - Y1, l = Math.sqrt(dx * dx + dy * dy);
    if (l < 1) { return "<circle cx=\"" + n2(X1) + "\" cy=\"" + n2(Y1) + "\" r=\"6\" fill=\"" + colore + "\"/>"; }
    var ux = dx / l, uy = dy / l, bx = X2 - 11 * ux, by = Y2 - 11 * uy;
    return "<path d=\"M" + n2(X1) + " " + n2(Y1) + "L" + n2(bx) + " " + n2(by) + "\" stroke=\"" + colore + "\" stroke-width=\"4\"" + (tratteggio ? " stroke-dasharray=\"8 6\"" : "") + " fill=\"none\"/>" +
      "<path d=\"M" + n2(X2) + " " + n2(Y2) + "L" + n2(bx - 6 * uy) + " " + n2(by + 6 * ux) + "L" + n2(bx + 6 * uy) + " " + n2(by - 6 * ux) + "Z\" fill=\"" + colore + "\"/>";
  }
  function svg(vb, etichetta, corpo) {
    return "<svg viewBox=\"" + vb + "\" role=\"img\" aria-label=\"" + etichetta + "\" style=\"width:100%;max-width:420px;height:auto\">" + corpo + "</svg>";
  }
  // ---------------------------------------------------------------- un vettore: modulo 1..6, k = direzione in ottavi di giro
  function vettore(m, k, opposto) {
    var j = opposto ? (k + 4) % 8 : k, ang = j * Math.PI / 4;
    return { m: m, j: j, x: m * Math.cos(ang), y: m * Math.sin(ang), verso: VERSI[j], retta: RETTE[j % 4] };
  }
  function svFigura(r) {
    var griglia = "<path d=\"M-130 0H130M0 -130V130\" stroke=\"rgba(255,255,255,.25)\" stroke-width=\"1\"/><circle r=\"120\" fill=\"none\" stroke=\"rgba(255,255,255,.12)\"/>";
    return svg("-135 -135 270 270", "Vettore di modulo " + r.m + " verso " + r.verso, griglia + freccia(0, 0, r.x, r.y, "#F2811D"));
  }
  function svLettura(r) { return "Modulo " + r.m + ". Direzione " + r.retta + ". Verso: " + r.verso + "."; }
  // ---------------------------------------------------------------- somma e differenza: a verso est, b ruotato di g gradi
  function somma(a, b, g, meno) {
    var t = g * Math.PI / 180, bx = b * Math.cos(t), by = b * Math.sin(t), s = meno ? -1 : 1;
    var rx = a + s * bx, ry = s * by;
    return { a: a, b: b, g: g, meno: !!meno, bx: s * bx, by: s * by, rx: rx, ry: ry, r: Math.sqrt(rx * rx + ry * ry) };
  }
  function sdFigura(r) {
    var asse = "<path d=\"M-130 0H250\" stroke=\"rgba(255,255,255,.2)\" stroke-width=\"1\"/>";
    var nome = r.meno ? "differenza a meno b" : "somma a più b";
    return svg("-135 -135 390 270", "Metodo punta-coda: " + nome + ", modulo " + it(r.r),
      asse + freccia(0, 0, r.a, 0, "#22D3EE") + freccia(r.a, 0, r.rx, r.ry, "#7C6CF9", r.meno) + freccia(0, 0, r.rx, r.ry, "#F2811D"));
  }
  function sdLettura(r) {
    var v = Math.abs(r.r - Math.round(r.r * 10) / 10) < 1e-9 ? " = " : " ≈ ";
    return "a = " + r.a + " (azzurro), " + (r.meno ? "−b (viola tratteggiato)" : "b = " + r.b + " (viola)") + ", angolo tra a e b: " + r.g + "°. " +
      (r.meno ? "Differenza a − b" : "Somma a + b") + " (arancione): modulo" + v + it(r.r) + ".";
  }

  // ---------------------------------------------------------------- componenti: modulo m, angolo g dall'asse x (gradi)
  function d1(x) { var v = Math.round(x * 10) / 10; return (v === 0 ? "0" : it(v)).replace("-", "−"); }
  function segno(x, y) { return (Math.abs(x - Math.round(x * 10) / 10) < 1e-9 && Math.abs(y - Math.round(y * 10) / 10) < 1e-9) ? " = " : " ≈ "; }
  function componenti(m, g) {
    var t = g * Math.PI / 180;
    return { m: m, g: g, x: m * Math.cos(t), y: m * Math.sin(t) };
  }
  function scFigura(r, modo) {
    var k = 10 / P * 1.2, x = r.x * k, y = r.y * k, assi = "<path d=\"M-130 0H130M0 -130V130\" stroke=\"rgba(255,255,255,.25)\" stroke-width=\"1\"/>";
    var comp = modo === "triangolo" ? freccia(0, 0, x, 0, "#22D3EE") + freccia(x, 0, x, y, "#7C6CF9")
      : freccia(0, 0, x, 0, "#22D3EE") + freccia(0, 0, 0, y, "#7C6CF9") +
        "<path d=\"M" + n2(x * P) + " 0V" + n2(-y * P) + "H0\" fill=\"none\" stroke=\"rgba(255,255,255,.4)\" stroke-dasharray=\"5 5\"/>";
    return svg("-135 -135 270 270", "Vettore di modulo " + r.m + " a " + r.g + " gradi con le sue componenti", assi + comp + freccia(0, 0, x, y, "#F2811D"));
  }
  function scLettura(r) {
    return "Modulo " + r.m + ", angolo " + r.g + "° (arancione). Componente x" + segno(r.x, r.x) + d1(r.x) + " (azzurro), componente y" + segno(r.y, r.y) + d1(r.y) + " (viola).";
  }
  // ---------------------------------------------------------------- prodotti: a verso est, b ruotato di g gradi
  function prodotti(a, b, g) {
    var t = g * Math.PI / 180;
    return { a: a, b: b, g: g, bx: b * Math.cos(t), by: b * Math.sin(t), scalare: a * b * Math.cos(t), vettoriale: a * b * Math.sin(t) };
  }
  function prFigura(r, modo) {
    var base = "<path d=\"M-130 0H250\" stroke=\"rgba(255,255,255,.2)\" stroke-width=\"1\"/>", extra;
    if (modo === "vettoriale") {
      extra = "<path d=\"M0 0H" + r.a * P + "L" + n2((r.a + r.bx) * P) + " " + n2(-r.by * P) + "L" + n2(r.bx * P) + " " + n2(-r.by * P) + "Z\" fill=\"rgba(242,129,29,.3)\"/>";
    } else {
      extra = "<path d=\"M" + n2(r.bx * P) + " " + n2(-r.by * P) + "V0\" stroke=\"rgba(255,255,255,.4)\" stroke-dasharray=\"5 5\"/>" +
        "<path d=\"M0 8H" + n2(r.bx * P) + "\" stroke=\"#F2811D\" stroke-width=\"6\"/>";
    }
    return svg("-135 -135 390 160", modo === "vettoriale" ? "Parallelogramma formato dai vettori a e b" : "Proiezione del vettore b sulla direzione di a",
      base + extra + freccia(0, 0, r.a, 0, "#22D3EE") + freccia(0, 0, r.bx, r.by, "#7C6CF9"));
  }
  function prLettura(r, modo) {
    var testa = "a = " + r.a + " (azzurro), b = " + r.b + " (viola), angolo " + r.g + "°. ";
    if (modo === "vettoriale") {
      return testa + "Prodotto vettoriale: modulo" + segno(r.vettoriale, 0) + d1(r.vettoriale) + ", l’area colorata" + (r.vettoriale > 1e-9 ? "; punta fuori dallo schermo, verso di te." : ": è il vettore nullo.");
    }
    return testa + "Prodotto scalare" + segno(r.scalare, 0) + d1(r.scalare) + " (a per la proiezione di b, in arancione).";
  }

  var API = { componenti: componenti, scFigura: scFigura, scLettura: scLettura, prodotti: prodotti, prFigura: prFigura, prLettura: prLettura,
    vettore: vettore, svFigura: svFigura, svLettura: svLettura, somma: somma, sdFigura: sdFigura, sdLettura: sdLettura };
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
    var num = function (x) { return String(x); };
    widget("sv-widget", "sv", [["m", num], ["k", function (k) { return VERSI[k]; }]], "v",
      function (v, m) { var r = vettore(v[0], v[1], m === "opposto"); return [svFigura(r), svLettura(r)]; });
    var gradi = function (g) { return g + "°"; };
    widget("sc-widget", "sc", [["m", num], ["g", gradi]], "assi",
      function (v, m) { var r = componenti(v[0], v[1]); return [scFigura(r, m), scLettura(r)]; });
    widget("pr-widget", "pr", [["a", num], ["b", num], ["g", gradi]], "scalare",
      function (v, m) { var r = prodotti(v[0], v[1], v[2]); return [prFigura(r, m), prLettura(r, m)]; });
    widget("sd-widget", "sd", [["a", num], ["b", num], ["g", function (g) { return g + "°"; }]], "somma",
      function (v, m) { var r = somma(v[0], v[1], v[2], m === "differenza"); return [sdFigura(r), sdLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

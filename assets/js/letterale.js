// ORBIT — widget di matematica "Calcolo letterale": operazioni tra monomi e tra polinomi in x.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_letterale.py.
(function () {
  "use strict";
  var APICI = ["", "", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸"];
  function mcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  // un termine num/den · x^g (den > 0)
  function termine(num, g, den) {
    if (num === 0) { return "0"; }
    var s = num < 0 ? "−" : "", n = Math.abs(num), x = g === 0 ? "" : "x" + APICI[g];
    if (den && den !== 1) { return s + n + "/" + den + (x ? " " + x : ""); }
    return s + (n === 1 && x ? "" : n) + x;
  }
  // coefficienti dal grado 0 in su
  function polinomio(c) {
    var out = "", g, t;
    for (g = c.length - 1; g >= 0; g--) {
      if (c[g] === 0) { continue; }
      t = termine(c[g], g);
      out += !out ? t : c[g] < 0 ? " − " + t.slice(1) : " + " + t;
    }
    return out || "0";
  }
  // ---------------------------------------------------------------- monomi a·x^m e b·x^n
  function monomi(a, m, b, n, modo) {
    var r = { a: a, m: m, b: b, n: n, modo: modo, A: termine(a, m), B: termine(b, n), ris: null, perche: "" };
    if (modo === "somma") {
      if (a !== 0 && b !== 0 && m !== n) { r.perche = "Le parti letterali sono diverse: i monomi non sono simili e la somma resta indicata."; }
      else { r.ris = termine(a + b, a !== 0 ? m : n); r.perche = "Monomi simili: si sommano i coefficienti, la parte letterale non cambia."; }
    } else if (modo === "prodotto") {
      r.ris = termine(a * b, m + n); r.perche = "Si moltiplicano i coefficienti e si sommano gli esponenti.";
    } else if (b === 0) { r.perche = "Non si può dividere per zero."; }
    else if (a !== 0 && m < n) { r.perche = "L’esponente del divisore è più grande: il quoziente non è un monomio."; }
    else {
      var d = mcd(a, b), s = b < 0 ? -1 : 1;
      r.ris = termine(s * a / d, a === 0 ? 0 : m - n, Math.abs(b) / d); r.perche = "Si dividono i coefficienti e si sottraggono gli esponenti (x diverso da zero).";
    }
    return r;
  }
  function par(t) { return t.charAt(0) === "−" ? "(" + t + ")" : t; }
  function mnFigura(r) {
    var segno = r.modo === "somma" ? " + " : r.modo === "prodotto" ? " · " : " : ";
    return "<div><p class=\"fz-grande\">" + r.A + segno + par(r.B) + "</p><p class=\"fz-grande\">" + (r.ris === null ? "nessun monomio" : "= " + r.ris) + "</p></div>";
  }
  function mnLettura(r) { return r.perche; }
  // ---------------------------------------------------------------- polinomi ax + b e cx + d
  function polinomi(a, b, c, d, modo) {
    var res = modo === "somma" ? [b + d, a + c] : modo === "differenza" ? [b - d, a - c] : [b * d, a * d + b * c, a * c];
    return { modo: modo, P: polinomio([b, a]), Q: polinomio([d, c]), coeff: res, ris: polinomio(res) };
  }
  function plFigura(r) {
    var segno = r.modo === "somma" ? " + " : r.modo === "differenza" ? " − " : " · ";
    return "<div><p class=\"fz-grande\">(" + r.P + ")" + segno + "(" + r.Q + ")</p><p class=\"fz-grande\">= " + r.ris + "</p></div>";
  }
  function plLettura(r) {
    if (r.modo === "somma") { return "Si tolgono le parentesi e si riducono i termini simili."; }
    if (r.modo === "differenza") { return "Il meno davanti alla parentesi cambia il segno a tutti i termini del secondo polinomio."; }
    return "Ogni termine del primo moltiplica ogni termine del secondo, poi si riducono i simili.";
  }

  // ---------------------------------------------------------------- prodotti notevoli del binomio ax + b
  function notevole(a, b, modo) {
    var c = modo === "quadrato" ? [b * b, 2 * a * b, a * a] : [-b * b, 0, a * a];
    return { a: a, b: b, modo: modo, P: polinomio([b, a]), Q: polinomio([-b, a]), coeff: c, ris: polinomio(c) };
  }
  function pnFigura(r) { return "<div><p class=\"fz-grande\">" + (r.modo === "quadrato" ? "(" + r.P + ")²" : "(" + r.P + ")(" + r.Q + ")") + "</p><p class=\"fz-grande\">= " + r.ris + "</p></div>"; }
  function pnLettura(r) {
    if (r.modo === "differenza") { return "I due termini misti sono opposti e si cancellano: resta il quadrato del primo meno il quadrato del secondo."; }
    if (r.b === 0) { return "Con b uguale a zero resta il quadrato di un monomio."; }
    return "Quadrato del primo, doppio prodotto " + (r.coeff[1] < 0 ? "negativo" : "positivo") + ", quadrato del secondo (sempre positivo).";
  }
  // ---------------------------------------------------------------- cubo di ax + b e somma di cubi
  function cubo(a, b, modo) {
    var c = modo === "cubo" ? [b * b * b, 3 * a * b * b, 3 * a * a * b, a * a * a] : [b * b * b, 0, 0, a * a * a];
    return { a: a, b: b, modo: modo, P: polinomio([b, a]), T: polinomio([b * b, -a * b, a * a]), coeff: c, ris: polinomio(c) };
  }
  function cbFigura(r) { return "<div><p class=\"fz-grande\">" + (r.modo === "cubo" ? "(" + r.P + ")³" : "(" + r.P + ")(" + r.T + ")") + "</p><p class=\"fz-grande\">= " + r.ris + "</p></div>"; }
  function cbLettura(r) {
    if (r.modo === "somma") { return "Il secondo fattore è un falso quadrato: i termini intermedi si cancellano e restano due cubi."; }
    if (r.b < 0) { return "Con il secondo termine negativo i segni del cubo si alternano."; }
    return "Quattro termini, con coefficienti 1, 3, 3, 1.";
  }

  var API = { notevole: notevole, pnFigura: pnFigura, pnLettura: pnLettura, cubo: cubo, cbFigura: cbFigura, cbLettura: cbLettura, termine: termine, polinomio: polinomio, monomi: monomi, mnFigura: mnFigura, mnLettura: mnLettura, polinomi: polinomi, plFigura: plFigura, plLettura: plLettura };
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
        box.querySelector("[data-val='" + campi[j] + "']").textContent = String(x).replace("-", "−");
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
    widget("pn-widget", "pn", ["a", "b"], "quadrato", function (v, m) { var r = notevole(v[0], v[1], m); return [pnFigura(r), pnLettura(r)]; });
    widget("cb-widget", "cb", ["a", "b"], "cubo", function (v, m) { var r = cubo(v[0], v[1], m); return [cbFigura(r), cbLettura(r)]; });
    widget("mn-widget", "mn", ["a", "m", "b", "n"], "prodotto", function (v, m) { var r = monomi(v[0], v[1], v[2], v[3], m); return [mnFigura(r), mnLettura(r)]; });
    widget("pl-widget", "pl", ["a", "b", "c", "d"], "prodotto", function (v, m) { var r = polinomi(v[0], v[1], v[2], v[3], m); return [plFigura(r), plLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

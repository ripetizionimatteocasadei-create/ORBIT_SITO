// ORBIT — widget del capitolo "Frazioni e numeri razionali": operazioni, confronto, decimali, esponente negativo.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_frazioni.py.
(function () {
  "use strict";
  var M = "−";
  function mcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function ridotta(n, d) { if (d < 0) { n = -n; d = -d; } var g = mcd(n, d); return [n / g, d / g]; }
  function ft(f) { return (f[0] < 0 ? M : "") + Math.abs(f[0]) + (f[1] === 1 ? "" : "/" + f[1]); }

  // ---------------------------------------------------------------- operazioni: a/b op c/d (tutti >= 1)
  function opera(a, b, c, d, op) {
    var n, m, passo;
    if (op === "+" || op === "-") {
      var k = b / mcd(b, d) * d, x = a * (k / b), y = c * (k / d);
      n = op === "+" ? x + y : x - y; m = k;
      passo = "Denominatore comune " + k + ": " + x + "/" + k + (op === "+" ? " + " : " " + M + " ") + y + "/" + k;
    } else if (op === "*") { n = a * c; m = b * d; passo = "Numeratore per numeratore, denominatore per denominatore: " + n + "/" + m; }
    else { n = a * d; m = b * c; passo = "Si moltiplica per la reciproca: " + a + "/" + b + " · " + d + "/" + c; }
    return { a: a, b: b, c: c, d: d, op: op, grezzo: [n, m], ris: ridotta(n, m), passo: passo };
  }
  var SEGNI = { "+": "+", "-": M, "*": "·", "/": ":" };
  // barra con "pieni" parti su "parti"; se la frazione supera 1 servono più barre
  function barra(pieni, parti, cl) {
    var barre = Math.max(1, Math.ceil(pieni / parti)), h = "";
    for (var j = 0; j < barre; j++) {
      h += "<div class=\"fz-barra\">";
      for (var i = 0; i < parti; i++) { h += "<i" + (j * parti + i < pieni ? " class=\"" + cl + "\"" : "") + "></i>"; }
      h += "</div>";
    }
    return h;
  }
  function riga(etichetta, pieni, parti, cl) { return "<div class=\"fz-riga\"><span>" + etichetta + "</span><div>" + barra(pieni, parti, cl) + "</div></div>"; }
  function opFigura(r) {
    var h = riga(r.a + "/" + r.b, r.a, r.b, "p1") + riga(r.c + "/" + r.d, r.c, r.d, "p2");
    return r.grezzo[0] >= 0 && r.ris[1] <= 60 ? h + riga("= " + ft(r.ris), r.ris[0], r.ris[1], "p3") : h;
  }
  function opLettura(r) { return r.passo + ". Risultato: " + r.a + "/" + r.b + " " + SEGNI[r.op] + " " + r.c + "/" + r.d + " = " + ft(r.ris) + "."; }

  // ---------------------------------------------------------------- confronto
  function confronta(a, b, c, d) {
    var k = b / mcd(b, d) * d, x = a * (k / b), y = c * (k / d);
    return { a: a, b: b, c: c, d: d, k: k, x: x, y: y, segno: x > y ? ">" : x < y ? "<" : "=" };
  }
  function cfFigura(r, modo) {
    return modo === "comune"
      ? riga(r.x + "/" + r.k, r.x, r.k, "p1") + riga(r.y + "/" + r.k, r.y, r.k, "p2")
      : riga(r.a + "/" + r.b, r.a, r.b, "p1") + riga(r.c + "/" + r.d, r.c, r.d, "p2");
  }
  function cfLettura(r) {
    return "Con denominatore " + r.k + " diventano " + r.x + "/" + r.k + " e " + r.y + "/" + r.k + ", quindi " + r.a + "/" + r.b + " " + r.segno + " " + r.c + "/" + r.d + ".";
  }

  // ---------------------------------------------------------------- decimali: n/d con n >= 0, d >= 1
  function decimale(n, d) {
    var intero = Math.floor(n / d), resto = n % d, cifre = "", visti = {}, passi = [];
    while (resto && visti[resto] === undefined) {
      visti[resto] = cifre.length;
      var q = Math.floor(resto * 10 / d); passi.push([resto, q]); cifre += q; resto = resto * 10 % d;
    }
    var anti = resto ? cifre.slice(0, visti[resto]) : cifre, per = resto ? cifre.slice(visti[resto]) : "";
    return { n: n, d: d, intero: intero, anti: anti, periodo: per, passi: passi,
      tipo: !per ? (anti ? "limitato" : "intero") : (anti ? "periodico misto" : "periodico semplice") };
  }
  function scrittura(r) { return r.intero + (r.anti || r.periodo ? "," + r.anti + (r.periodo ? "<span class=\"fz-per\">" + r.periodo + "</span>" : "") : ""); }
  // frazione generatrice dalla scrittura decimale
  function generatrice(r) {
    var tutto = parseInt(String(r.intero) + r.anti + r.periodo, 10), prima = parseInt(String(r.intero) + r.anti, 10);
    if (!r.periodo) { return { num: prima, den: Math.pow(10, r.anti.length) }; }
    return { num: tutto - prima, den: (Math.pow(10, r.periodo.length) - 1) * Math.pow(10, r.anti.length) };
  }
  function dcFigura(r, modo) {
    if (modo === "generatrice") {
      var g = generatrice(r);
      return "<p class=\"fz-grande\">" + scrittura(r) + "</p><p class=\"fz-grande\">= " + g.num + "/" + g.den + " = " + ft(ridotta(g.num, g.den)) + "</p>";
    }
    var p = r.passi.slice(0, 12).map(function (x) { return "<span class=\"pw-chip\">resto " + x[0] + " → " + x[1] + "</span>"; }).join("");
    return "<p class=\"fz-grande\">" + r.n + " : " + r.d + " = " + scrittura(r) + "</p><div class=\"pw-riga\">" + p + (r.passi.length > 12 ? "<span class=\"pw-per\">…</span>" : "") + "</div>";
  }
  var TIPI = { "intero": "un numero intero", "limitato": "un decimale limitato", "periodico semplice": "un decimale periodico semplice", "periodico misto": "un decimale periodico misto" };
  function dcLettura(r) {
    return r.n + "/" + r.d + " è " + TIPI[r.tipo] + (r.periodo ? ": il periodo è " + r.periodo + (r.anti ? " e l'antiperiodo è " + r.anti : "") + "." : ".");
  }

  // ---------------------------------------------------------------- esponente negativo: base intera >= 2, k intero
  function potenza(a, k) { var v = Math.pow(a, Math.abs(k)); return k >= 0 ? [v, 1] : [1, v]; }
  function esp(k) { return "<sup>" + (k < 0 ? M + (-k) : k) + "</sup>"; }
  function pnFigura(a, k) {
    var h = "<ol class=\"fz-scala\">";
    for (var e = 4; e >= -4; e--) { h += "<li" + (e === k ? " class=\"qui\"" : "") + "><span>" + a + esp(e) + "</span><b>" + ft(potenza(a, e)) + "</b></li>"; }
    return h + "</ol>";
  }
  function pnLettura(a, k) {
    return k >= 0 ? a + (k === 0 ? " con esponente 0 vale 1." : " con esponente " + k + " vale " + ft(potenza(a, k)) + ": è un prodotto di " + k + " fattori uguali a " + a + ".")
      : a + " con esponente " + M + (-k) + " vale " + ft(potenza(a, k)) + ": è il reciproco di " + a + " con esponente " + (-k) + ".";
  }

  var API = { opera: opera, opFigura: opFigura, opLettura: opLettura, confronta: confronta, cfFigura: cfFigura, cfLettura: cfLettura,
    decimale: decimale, generatrice: generatrice, dcFigura: dcFigura, dcLettura: dcLettura, potenza: potenza, pnFigura: pnFigura, pnLettura: pnLettura };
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
      var v = inp.map(function (i, j) { var x = parseInt(i.value, 10); box.querySelector("[data-val='" + campi[j] + "']").textContent = x < 0 ? M + (-x) : x; return x; });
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
    widget("fr-widget", "fr", ["a", "b", "c", "d"], "+", function (v, m) { var r = opera(v[0], v[1], v[2], v[3], m); return [opFigura(r), opLettura(r)]; });
    widget("cf-widget", "cf", ["a", "b", "c", "d"], "barre", function (v, m) { var r = confronta(v[0], v[1], v[2], v[3]); return [cfFigura(r, m), cfLettura(r)]; });
    widget("dc-widget", "dc", ["n", "d"], "divisione", function (v, m) { var r = decimale(v[0], v[1]); return [dcFigura(r, m), dcLettura(r)]; });
    widget("pn-widget", "pn", ["k"], "2", function (v, m) { return [pnFigura(+m, v[0]), pnLettura(+m, v[0])]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

// ORBIT — widget del blocco di fisica "Misure e grandezze": prefissi del Sistema Internazionale, notazione scientifica.
// Ogni pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelte e slider.
// Le funzioni pure sono verificate con sympy da bozze/strumenti/verifica_misure.py.
(function () {
  "use strict";
  var M = "−";
  function esp(k) { return "<sup>" + (k < 0 ? M + (-k) : k) + "</sup>"; }
  function espT(k) {
    var sopra = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };
    return String(k).split("").map(function (c) { return sopra[c]; }).join("");
  }
  // scrittura decimale esatta di m · 10^k, con m intero positivo (senza usare numeri con la virgola)
  function decimale(m, k) {
    var s = String(m), intero, dopo;
    if (k >= 0) { intero = s + new Array(k + 1).join("0"); dopo = ""; }
    else {
      while (s.length <= -k) { s = "0" + s; }
      intero = s.slice(0, s.length + k); dopo = s.slice(s.length + k).replace(/0+$/, "");
    }
    if (intero.length > 4) { intero = intero.replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
    return intero + (dopo ? "," + dopo : "");
  }

  // ---------------------------------------------------------------- prefissi
  var PREFISSI = [["giga", "G", 9], ["mega", "M", 6], ["chilo", "k", 3], ["", "", 0], ["centi", "c", -2], ["milli", "m", -3], ["micro", "µ", -6], ["nano", "n", -9]];
  var UNITA = { m: "metro", g: "grammo", s: "secondo" };
  // i = posizione in PREFISSI; u = simbolo dell'unità senza prefisso
  function prefisso(i, u) {
    var p = PREFISSI[i];
    return { i: i, u: u, nome: p[0] + UNITA[u], simbolo: p[1] + u, k: p[2], valore: decimale(1, p[2]) };
  }
  function siFigura(r) {
    return "<ol class=\"fz-scala\">" + PREFISSI.map(function (p, j) {
      return "<li" + (j === r.i ? " class=\"qui\"" : "") + "><span>1 " + p[1] + r.u + "</span><b>10" + esp(p[2]) + " " + r.u + "</b></li>";
    }).join("") + "</ol>";
  }
  function siLettura(r) {
    return "1 " + r.simbolo + " (un " + r.nome + ") = 10" + espT(r.k) + " " + r.u + " = " + r.valore + " " + r.u + "." +
      (r.u === "g" ? " Attenzione: l’unità base della massa nel SI è il chilogrammo." : "");
  }

  // ---------------------------------------------------------------- notazione scientifica: cifre = 10..99 (mantissa in decimi), n = esponente
  function notazione(cifre, n) {
    var mant = decimale(cifre, -1);
    return { cifre: cifre, n: n, mantissa: mant, esteso: decimale(cifre, n - 1), ordine: cifre >= 50 ? n + 1 : n };
  }
  function nsFigura(r, modo) {
    var sci = r.mantissa + " · 10" + esp(r.n);
    if (modo === "ordine") {
      return "<div><p class=\"fz-grande\">" + sci + "</p><p class=\"fz-grande\">ordine di grandezza: 10" + esp(r.ordine) + "</p></div>";
    }
    return "<div><p class=\"fz-grande\">" + r.esteso + "</p><p class=\"fz-grande\">= " + sci + "</p></div>";
  }
  function nsLettura(r, modo) {
    if (modo === "ordine") {
      return "La parte numerica " + r.mantissa + (r.cifre >= 50 ? " è almeno 5: l’esponente aumenta di 1 e diventa " : " è minore di 5: l’esponente resta ") + String(r.ordine).replace("-", M) + ".";
    }
    if (r.n === 0) { return "Con esponente 0 la potenza vale 1: la virgola resta dov’è."; }
    var q = Math.abs(r.n);
    return "Partendo da " + r.mantissa + " la virgola si sposta di " + q + (q === 1 ? " posto" : " posti") + " verso " + (r.n > 0 ? "destra: il numero è grande." : "sinistra: il numero è piccolo.");
  }

  // ---------------------------------------------------------------- incertezza: tre tempi in centesimi di secondo (interi)
  // strumento con sensibilità di 1 centesimo: l'incertezza non può essere più piccola
  function incertezza(a, b, c) {
    var max = Math.max(a, b, c), min = Math.min(a, b, c), somma = a + b + c, semi = (max - min) / 2, e = Math.max(semi, 1);
    var passo = e < 9.5 ? 1 : 10, E = Math.floor(e / passo + 0.5) * passo, V = Math.floor((2 * somma + 3 * passo) / (6 * passo)) * passo;
    return { t: [a, b, c], max: max, min: min, somma: somma, semi: semi, errore: E, valore: V, cifre: passo === 1 ? 2 : 1 };
  }
  function sec(n, cifre) { return (n / 100).toFixed(cifre).replace(".", ","); }
  function inFigura(r, modo) {
    if (modo === "risultato") {
      return "<div><p class=\"fz-grande\">t = (" + sec(r.valore, r.cifre) + " ± " + sec(r.errore, r.cifre) + ") s</p></div>";
    }
    var media = (r.somma / 300).toFixed(3).replace(".", ",");
    return "<div><p class=\"fz-grande\">" + r.t.map(function (x) { return sec(x, 2); }).join(" · ") + " s</p><p class=\"fz-grande\">media ≈ " + media + " s</p></div>";
  }
  function inLettura(r, modo) {
    var s = (r.semi / 100).toFixed(3).replace(".", ",");
    if (modo === "risultato") {
      return "Semidispersione " + s + " s" + (r.semi < 1 ? ", più piccola della sensibilità: si tiene 0,01 s" : "") + ". La media si arrotonda alla stessa posizione dell’incertezza.";
    }
    return "La misura più grande è " + sec(r.max, 2) + " s, la più piccola " + sec(r.min, 2) + " s: la semidispersione è " + s + " s.";
  }

  // ---------------------------------------------------------------- equivalenze: 1 m, 1 m² o 1 m³ nelle altre unità
  var SCALINI = ["km", "hm", "dam", "m", "dm", "cm", "mm"];
  var APICE = { 1: "", 2: "²", 3: "³" };
  function equivalenza(i, p) { var k = (i - 3) * p; return { i: i, p: p, unita: SCALINI[i] + APICE[p], k: k, valore: decimale(1, k) }; }
  function umFigura(r) {
    return "<ol class=\"fz-scala\">" + SCALINI.map(function (u, j) {
      return "<li" + (j === r.i ? " class=\"qui\"" : "") + "><span>" + u + APICE[r.p] + "</span><b>10" + esp((j - 3) * r.p) + "</b></li>";
    }).join("") + "</ol>";
  }
  function umLettura(r) {
    return "1 m" + APICE[r.p] + " = " + r.valore + " " + r.unita + ". Ogni gradino vale un fattore " + Math.pow(10, r.p) + ".";
  }

  // ---------------------------------------------------------------- densità: d10 = densità in decimi di g/cm³, V in cm³
  var MATERIALI = { "7": "legno (circa)", "9": "ghiaccio", "27": "alluminio", "79": "ferro" };
  function densita(d10, V) {
    return { d10: d10, V: V, nome: MATERIALI[d10], d: decimale(d10, -1), massa: decimale(d10 * V, -1), galleggia: d10 < 10 };
  }
  function deFigura(r) {
    return "<div><p class=\"fz-grande\">m = " + r.d + " · " + r.V + "</p><p class=\"fz-grande\">= " + r.massa + " g</p><p class=\"fz-grande\">in acqua: " + (r.galleggia ? "galleggia" : "affonda") + "</p></div>";
  }
  function deLettura(r) {
    return r.V + " cm³ di " + r.nome + " (densità " + r.d + " g/cm³) hanno massa " + r.massa + " g. L’acqua ha densità 1 g/cm³.";
  }

  var API = { densita: densita, deFigura: deFigura, deLettura: deLettura,
     incertezza: incertezza, inFigura: inFigura, inLettura: inLettura, equivalenza: equivalenza, umFigura: umFigura, umLettura: umLettura,
     decimale: decimale, prefisso: prefisso, siFigura: siFigura, siLettura: siLettura, notazione: notazione, nsFigura: nsFigura, nsLettura: nsLettura };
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
    widget("si-widget", "si", [["p", function (i) { return PREFISSI[i][0] || "nessuno"; }]], "m",
      function (v, u) { var r = prefisso(v[0], u); return [siFigura(r), siLettura(r)]; });
    widget("ns-widget", "ns", [["c", function (c) { return decimale(c, -1); }], ["n", function (n) { return n < 0 ? M + (-n) : String(n); }]], "scrittura",
      function (v, m) { var r = notazione(v[0], v[1]); return [nsFigura(r, m), nsLettura(r, m)]; });
    var secondi = function (x) { return sec(x, 2); };
    widget("in-widget", "in", [["a", secondi], ["b", secondi], ["c", secondi]], "dati",
      function (v, m) { var r = incertezza(v[0], v[1], v[2]); return [inFigura(r, m), inLettura(r, m)]; });
    widget("um-widget", "um", [["u", function (i) { return SCALINI[i]; }]], "1",
      function (v, m) { var r = equivalenza(v[0], +m); return [umFigura(r), umLettura(r)]; });
    widget("de-widget", "de", [["v", function (x) { return x + " cm³"; }]], "27",
      function (v, m) { var r = densita(+m, v[0]); return [deFigura(r), deLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

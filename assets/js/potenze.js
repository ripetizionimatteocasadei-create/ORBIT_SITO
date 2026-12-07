// ORBIT — widget "proprietà delle potenze": scegli la proprietà, la base e gli esponenti
// e guarda i fattori: si contano (prodotto), si semplificano (quoziente), si raggruppano (potenza di potenza).
// La pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelta e slider.
// proprieta() è una funzione pura (numeri esatti con BigInt), verificata con sympy da bozze/strumenti/verifica_potenze.py.
(function (root) {
  "use strict";
  var MENO = "−";

  function pw(a, k) { return BigInt(a) ** BigInt(k); }
  function gcd(x, y) { x = x < 0n ? -x : x; y = y < 0n ? -y : y; while (y) { var t = y; y = x % y; x = t; } return x || 1n; }
  function Q(n, d) { if (d < 0n) { n = -n; d = -d; } var g = gcd(n, d); return { n: n / g, d: d / g }; }
  function qTxt(q) {
    var neg = q.n < 0n, n = neg ? -q.n : q.n;
    return (neg ? MENO : "") + gruppi(n.toString()) + (q.d === 1n ? "" : "/" + gruppi(q.d.toString()));
  }
  function gruppi(s) { return s.length <= 4 ? s : s.replace(/\B(?=(\d{3})+(?!\d))/g, " "); }  // 1 024 con spazio fine
  function base(a) { return a < 0 ? "(" + MENO + Math.abs(a) + ")" : String(a); }
  function pot(a, k) { return base(a) + "<sup>" + k + "</sup>"; }

  // ---------------------------------------------------------------- funzione pura
  // tipo: "prodotto" (a^m · a^n), "quoziente" (a^m : a^n), "potenza" ((a^m)^n). a, m, n interi, m e n >= 0.
  function proprieta(a, m, n, tipo) {
    var r = { tipo: tipo, a: a, m: m, n: n, definito: true };
    if (tipo === "prodotto") {
      r.sx = pot(a, m) + " · " + pot(a, n); r.k = m + n; r.regola = "si sommano gli esponenti: " + m + " + " + n + " = " + (m + n);
      if (a === 0 && (m === 0 || n === 0)) { r.definito = false; }
      else { r.vsx = Q(pw(a, m) * pw(a, n), 1n); }
    } else if (tipo === "quoziente") {
      r.sx = pot(a, m) + " : " + pot(a, n); r.k = m - n;
      r.regola = m >= n ? "si sottraggono gli esponenti: " + m + " " + MENO + " " + n + " = " + (m - n)
        : "l'esponente sotto è più grande, quindi restano " + n + " " + MENO + " " + m + " = " + (n - m) + " fattori al denominatore";
      if (a === 0) { r.definito = false; }
      else { r.vsx = Q(pw(a, m), pw(a, n)); }
    } else {
      r.sx = "(" + pot(a, m) + ")<sup>" + n + "</sup>"; r.k = m * n; r.regola = "si moltiplicano gli esponenti: " + m + " · " + n + " = " + (m * n);
      if (a === 0 && (m === 0 || n === 0)) { r.definito = false; }
      else { r.vsx = Q(pw(pw(a, m), n), 1n); }
    }
    if (r.definito) {
      if (r.k >= 0) { r.dx = pot(a, r.k); r.vdx = Q(pw(a, r.k), 1n); }
      else { r.dx = "1 : " + pot(a, -r.k); r.vdx = Q(1n, pw(a, -r.k)); }
      r.uguali = r.vsx.n === r.vdx.n && r.vsx.d === r.vdx.d;
      r.valore = qTxt(r.vdx);
    }
    // fattori da disegnare: gruppi di "chip"; nel quoziente i fattori semplificati sono marcati
    var f = base(a);
    function gruppo(k, via) { var g = []; for (var i = 0; i < k; i++) { g.push({ t: f, via: i < (via || 0) }); } return g; }
    if (tipo === "prodotto") { r.fattori = { righe: [[gruppo(m), gruppo(n)]], sep: "·" }; }
    else if (tipo === "quoziente") { var s = Math.min(m, n); r.fattori = { sopra: gruppo(m, s), sotto: gruppo(n, s) }; }
    else { var gg = []; for (var j = 0; j < n; j++) { gg.push(gruppo(m)); } r.fattori = { righe: [gg], sep: "·" }; }
    return r;
  }

  function chips(g) {
    if (!g.length) { return "<span class=\"pw-vuoto\">nessun fattore</span>"; }
    return g.map(function (c) { return "<span class=\"pw-chip" + (c.via ? " via" : "") + "\">" + c.t + "</span>"; }).join("");
  }
  // HTML della figura (stesso nella versione statica e in quella interattiva)
  function figuraHtml(r) {
    var h;
    if (r.tipo === "quoziente") {
      h = "<div class=\"pw-frazione\"><div class=\"pw-riga\">" + chips(r.fattori.sopra) + "</div><div class=\"pw-linea\"></div><div class=\"pw-riga\">" + chips(r.fattori.sotto) + "</div></div>";
    } else {
      h = "<div class=\"pw-riga\">" + r.fattori.righe[0].map(function (g) { return "<span class=\"pw-gruppo\">" + chips(g) + "</span>"; }).join("<span class=\"pw-per\">" + r.fattori.sep + "</span>") + "</div>";
    }
    return h;
  }
  function letturaHtml(r) {
    if (!r.definito) {
      return r.sx + " non ha un valore: " + (r.tipo === "quoziente" ? "non si può dividere per una potenza di 0." : "compare 0<sup>0</sup>, che non è definito.");
    }
    var conta = r.tipo === "prodotto" ? (r.m + " fattori e " + r.n + " fattori: in tutto " + r.k + ".") :
      r.tipo === "quoziente" ? ("Si semplificano " + Math.min(r.m, r.n) + " fattori sopra e sotto; " + (r.k >= 0 ? "ne restano " + r.k + " sopra." : "ne restano " + (-r.k) + " sotto.")) :
        (r.n + " gruppi da " + r.m + " fattori: in tutto " + r.k + ".");
    return conta + " Regola: " + r.regola + ". Quindi " + r.sx + " = " + r.dx + " = " + r.valore + ".";
  }

  if (typeof module !== "undefined" && module.exports) { module.exports = { proprieta: proprieta, figuraHtml: figuraHtml, letturaHtml: letturaHtml }; }
  if (typeof document === "undefined") { return; }

  // ---------------------------------------------------------------- parte nella pagina
  function init() {
    var box = document.getElementById("pot-widget");
    if (!box) { return; }
    var fig = box.querySelector("[data-pw='figura']"), lett = box.querySelector("[data-pw='lettura']");
    var ctl = box.querySelectorAll("[data-pw='controlli']");
    var inp = { a: box.querySelector("#pw-a"), m: box.querySelector("#pw-m"), n: box.querySelector("#pw-n") };
    var val = { a: box.querySelector("[data-val='a']"), m: box.querySelector("[data-val='m']"), n: box.querySelector("[data-val='n']") };
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-tipo]"));
    if (!fig || !lett || !ctl.length || !inp.a || !inp.m || !inp.n || typeof BigInt === "undefined") { return; }
    Array.prototype.forEach.call(ctl, function (e) { e.hidden = false; });
    var tipo = "prodotto";
    bott.forEach(function (bt) { if (bt.getAttribute("aria-pressed") === "true") { tipo = bt.getAttribute("data-tipo"); } });
    function render() {
      var a = parseInt(inp.a.value, 10), m = parseInt(inp.m.value, 10), n = parseInt(inp.n.value, 10);
      val.a.textContent = a < 0 ? MENO + Math.abs(a) : String(a); val.m.textContent = m; val.n.textContent = n;
      var r = proprieta(a, m, n, tipo);
      fig.innerHTML = figuraHtml(r);
      lett.innerHTML = letturaHtml(r);
    }
    ["a", "m", "n"].forEach(function (k) { inp[k].addEventListener("input", render); });
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        tipo = bt.getAttribute("data-tipo");
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        render();
      });
    });
    render();
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})(typeof window !== "undefined" ? window : globalThis);

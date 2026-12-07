// ORBIT — widget "controlla le cifre": scegli un numero e un divisore e guarda quali cifre servono al criterio.
// La pagina contiene già un esempio (HTML generato da questo stesso file con Node): lo script aggiunge scelta, casella e slider.
// controlla() è una funzione pura, verificata con sympy da bozze/strumenti/verifica_divisibilita.py.
(function () {
  "use strict";
  var MENO = "−";
  var DIVISORI = [2, 3, 4, 5, 6, 9, 10, 11, 25];
  function somma(v) { return v.reduce(function (s, x) { return s + x; }, 0); }
  function sino(x) { return x ? "sì" : "no"; }
  // n intero >= 0, d in DIVISORI. segni: per ogni cifra 0 = non serve, 1 = si usa (con 11: +1 o -1)
  function controlla(n, d) {
    var c = String(n).split("").map(Number), L = c.length, segni = c.map(function () { return 0; }), passi, ok, i;
    var ultima = c[L - 1], tot = somma(c);
    if (d === 2 || d === 5 || d === 10) {
      segni[L - 1] = 1;
      ok = d === 2 ? ultima % 2 === 0 : (d === 5 ? ultima === 0 || ultima === 5 : ultima === 0);
      passi = "L'ultima cifra è " + ultima + (d === 2 ? (ok ? ", che è pari." : ", che è dispari.") : (d === 5 ? (ok ? ": è 0 oppure 5." : ": non è né 0 né 5.") : (ok ? ": è 0." : ": non è 0.")));
    } else if (d === 4 || d === 25) {
      segni[L - 1] = 1; if (L > 1) { segni[L - 2] = 1; }
      var due = n % 100; ok = due % d === 0;
      passi = "Le ultime due cifre formano il numero " + due + ", che " + (ok ? "è" : "non è") + " un multiplo di " + d + ".";
    } else if (d === 3 || d === 9) {
      for (i = 0; i < L; i++) { segni[i] = 1; }
      ok = tot % d === 0;
      passi = "Somma delle cifre: " + (L > 1 ? c.join(" + ") + " = " : "") + tot + ", che " + (ok ? "è" : "non è") + " un multiplo di " + d + ".";
    } else if (d === 6) {
      for (i = 0; i < L; i++) { segni[i] = 1; }
      var p = ultima % 2 === 0, t = tot % 3 === 0; ok = p && t;
      passi = "Per 2: " + sino(p) + " (ultima cifra " + ultima + "). Per 3: " + sino(t) + " (somma delle cifre " + tot + "). Servono tutti e due.";
    } else {
      var testo = "", alt = 0;
      for (i = L - 1; i >= 0; i--) {
        var s = (L - 1 - i) % 2 === 0 ? 1 : -1;
        segni[i] = s; alt += s * c[i];
        testo += i === L - 1 ? String(c[i]) : (s > 0 ? " + " : " " + MENO + " ") + c[i];
      }
      ok = alt % 11 === 0;
      passi = "Da destra, a segni alterni: " + testo + (L > 1 ? " = " + (alt < 0 ? MENO + (-alt) : alt) : "") + ", che " + (ok ? "è" : "non è") + " un multiplo di 11.";
    }
    return { n: n, d: d, cifre: c, segni: segni, divisibile: ok, passi: passi };
  }
  function figuraHtml(r) {
    return "<div class=\"pw-riga\">" + r.cifre.map(function (c, i) {
      var s = r.segni[i];
      var segno = r.d === 11 ? "<small>" + (s > 0 ? "+" : MENO) + "</small>" : "";
      return "<span class=\"dv-cifra" + (s ? " usata" : "") + (s < 0 ? " meno" : "") + "\">" + segno + c + "</span>";
    }).join("") + "</div>";
  }
  function letturaHtml(r) {
    return r.passi + " Quindi " + r.n + (r.divisibile ? " è" : " non è") + " divisibile per " + r.d + ".";
  }
  if (typeof module !== "undefined" && module.exports) { module.exports = { controlla: controlla, figuraHtml: figuraHtml, letturaHtml: letturaHtml, DIVISORI: DIVISORI }; }
  if (typeof document === "undefined") { return; }

  function init() {
    var box = document.getElementById("dv-widget");
    if (!box) { return; }
    var fig = box.querySelector("[data-dv='figura']"), lett = box.querySelector("[data-dv='lettura']");
    var num = box.querySelector("#dv-num"), sl = box.querySelector("#dv-n");
    var bott = Array.prototype.slice.call(box.querySelectorAll("[data-d]"));
    if (!fig || !lett || !num || !sl) { return; }
    Array.prototype.forEach.call(box.querySelectorAll("[data-dv='controlli']"), function (e) { e.hidden = false; });
    var d = 3, n = parseInt(num.value, 10);
    function render() { var r = controlla(n, d); fig.innerHTML = figuraHtml(r); lett.textContent = letturaHtml(r); }
    num.addEventListener("input", function () {
      var v = num.value.replace(/\D/g, "").slice(0, 7);
      if (v !== num.value) { num.value = v; }
      if (v === "") { return; }
      n = parseInt(v, 10); sl.value = Math.min(n, 9999); render();
    });
    sl.addEventListener("input", function () { n = parseInt(sl.value, 10); num.value = n; render(); });
    bott.forEach(function (bt) {
      bt.addEventListener("click", function () {
        d = parseInt(bt.getAttribute("data-d"), 10);
        bott.forEach(function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); });
        render();
      });
    });
    render();
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

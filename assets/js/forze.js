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

  // ---------------------------------------------------------------- equilibrio del punto: due forze a, b in N
  function punto(a, b, modo) { return { a: a, b: b, modo: modo, R: modo === "stesso" ? a + b : modo === "opposte" ? Math.abs(a - b) : Math.sqrt(a * a + b * b) }; }
  function circa(x) { return (Math.abs(x * 10 - Math.round(x * 10)) < 1e-9 ? "= " : "≈ ") + n1(x); }
  function pmFigura(r) { return "<div><p class=\"fz-grande\">forze: " + r.a + " N e " + r.b + " N</p><p class=\"fz-grande\">risultante " + circa(r.R) + " N</p><p class=\"fz-grande\">equilibrante " + circa(r.R) + " N</p></div>"; }
  function pmLettura(r) {
    if (r.R === 0) { return "Le due forze si annullano da sole: il punto è già in equilibrio."; }
    var come = r.modo === "stesso" ? "Stesso verso: le intensità si sommano." : r.modo === "opposte" ? "Versi opposti: le intensità si sottraggono." : "Forze perpendicolari: vale il teorema di Pitagora.";
    return come + " Serve una terza forza uguale e contraria alla risultante.";
  }
  // ---------------------------------------------------------------- piano inclinato lungo 100 cm: massa in kg, altezza h in cm
  function piano(m, h, modo) {
    var P = m * 98 / 10, base = Math.sqrt(10000 - h * h), par = m * 98 * h / 1000, perp = P * base / 100;
    var att = modo === "ruvido" ? 0.5 * perp : 0;                     // coefficiente di attrito statico 0,5
    return { m: m, h: h, modo: modo, P: P, base: base, par: par, perp: perp, att: att, serve: Math.max(0, par - att) };
  }
  function piFigura(r) {
    var x = 20 + r.base * 2.4, y = 150 - r.h * 1.4, c = r.base / 100, s = r.h / 100, mx = (20 + x) / 2, my = (150 + y) / 2;
    return "<div><svg viewBox=\"0 0 300 165\" role=\"img\" aria-label=\"Blocco su un piano inclinato alto " + r.h + " centimetri e lungo 100\" style=\"width:100%;max-width:420px;height:auto\">" +
      "<path d=\"M20 150H" + x.toFixed(1) + "V" + y.toFixed(1) + "Z\" fill=\"rgba(124,108,249,.2)\" stroke=\"#7C6CF9\" stroke-width=\"2\"/>" +
      "<circle cx=\"" + (mx - s * 12).toFixed(1) + "\" cy=\"" + (my - c * 12).toFixed(1) + "\" r=\"11\" fill=\"#F2811D\"/></svg>" +
      "<p class=\"fz-grande\">lungo il piano " + circa(r.par) + " N</p><p class=\"fz-grande\">contro il piano " + circa(r.perp) + " N</p></div>";
  }
  function piLettura(r) {
    if (r.h === 0) { return "Piano orizzontale: niente spinge il blocco lungo il piano."; }
    if (r.serve === 0) { return "L’attrito basta: il blocco resta fermo senza che tu lo trattenga."; }
    return "Per tenerlo fermo devi tirare verso monte con " + (r.modo === "ruvido" ? "almeno " : "") + n1(r.serve) + " N.";
  }

  // ---------------------------------------------------------------- momento: forza in N, distanza dal perno in cm
  function n2(x) { return num(Math.round(x * 100 + (x < 0 ? -1e-7 : 1e-7)) / 100); }
  function momento(F, cm, modo) {
    var k = modo === "perp" ? 1 : modo === "obliqua" ? 0.5 : 0;        // obliqua: 30 gradi con l'asta
    return { F: F, cm: cm, modo: modo, b: cm * k / 100, M: F * cm * k / 100 };
  }
  function moFigura(r) { return "<div><p class=\"fz-grande\">forza " + r.F + " N a " + r.cm + " cm</p><p class=\"fz-grande\">braccio " + n2(r.b) + " m</p><p class=\"fz-grande\">M = " + n2(r.M) + " N·m</p></div>"; }
  function moLettura(r) {
    if (r.M === 0) { return r.modo === "parallela" ? "La retta della forza passa per il perno: il braccio è zero e l’asta non ruota." : "Senza forza, o spingendo sul perno, non c’è rotazione."; }
    return r.modo === "perp" ? "Forza perpendicolare all’asta: il braccio coincide con la distanza dal perno." : "A 30° il braccio è metà della distanza: serve il doppio della forza per lo stesso momento.";
  }
  // ---------------------------------------------------------------- coppia: due forze opposte di F newton a distanza cm
  function coppia(F, cm, verso) { return { F: F, cm: cm, verso: verso, M: (verso === "orario" ? -1 : 1) * F * cm / 100 }; }
  function cpFigura(r) { return "<div><p class=\"fz-grande\">due forze di " + r.F + " N</p><p class=\"fz-grande\">distanti " + r.cm + " cm</p><p class=\"fz-grande\">M = " + n2(r.M).replace("-", "−") + " N·m</p></div>"; }
  function cpLettura(r) { return "Risultante nulla, ma rotazione in senso " + r.verso + ": il momento è " + (r.verso === "orario" ? "negativo." : "positivo."); }

  // ---------------------------------------------------------------- baricentro di due masse (kg) agli estremi di un'asta lunga L cm
  function baricentro(m1, m2, L) { var x = L * m2 / (m1 + m2); return { m1: m1, m2: m2, L: L, x: x }; }
  function brFigura(r) {
    var X = 30 + 240 * r.x / r.L;
    return "<div><svg viewBox=\"0 0 300 90\" role=\"img\" aria-label=\"Asta con due masse e il baricentro\" style=\"width:100%;max-width:420px;height:auto\">" +
      "<path d=\"M30 40H270\" stroke=\"#fff\" stroke-width=\"4\"/><circle cx=\"30\" cy=\"40\" r=\"" + (6 + r.m1) + "\" fill=\"#22D3EE\"/><circle cx=\"270\" cy=\"40\" r=\"" + (6 + r.m2) + "\" fill=\"#7C6CF9\"/>" +
      "<path d=\"M" + X.toFixed(1) + " 46l-10 26h20z\" fill=\"#F2811D\"/></svg><p class=\"fz-grande\">G a " + (Math.abs(r.x * 10 - Math.round(r.x * 10)) < 1e-9 ? "" : "circa ") + n1(r.x) + " cm dalla prima</p></div>";
  }
  function brLettura(r) {
    if (r.m1 === r.m2) { return "Masse uguali: il baricentro è nel punto di mezzo."; }
    return "Il baricentro è più vicino alla massa maggiore, quella di " + (r.m1 > r.m2 ? "sinistra." : "destra.");
  }
  // ---------------------------------------------------------------- leva: resistenza R in N, bracci in cm
  function leva(bm, br, R) { return { bm: bm, br: br, R: R, F: R * br / bm, tipo: bm > br ? "vantaggiosa" : bm < br ? "svantaggiosa" : "indifferente" }; }
  function lvFigura(r) { return "<div><p class=\"fz-grande\">resistenza " + r.R + " N</p><p class=\"fz-grande\">forza motrice " + (Math.abs(r.F * 10 - Math.round(r.F * 10)) < 1e-9 ? "= " : "≈ ") + n1(r.F) + " N</p><p class=\"fz-grande\">leva " + r.tipo + "</p></div>"; }
  function lvLettura(r) {
    if (r.tipo === "vantaggiosa") { return "Braccio motore più lungo: spingi con meno forza della resistenza."; }
    if (r.tipo === "svantaggiosa") { return "Braccio motore più corto: serve più forza, ma la resistenza si muove di più."; }
    return "Bracci uguali: la forza motrice pareggia la resistenza.";
  }

  // trave di 400 cm appoggiata agli estremi A e B: peso P nel centro, carico Q a x cm da A
  function trave(Q, x, P) { var RB = (P * 200 + Q * x) / 400; return { Q: Q, x: x, P: P, RA: P + Q - RB, RB: RB }; }
  function erFigura(r) { return "<div><p class=\"fz-grande\">appoggio A: " + r.RA + " N</p><p class=\"fz-grande\">appoggio B: " + r.RB + " N</p><p class=\"fz-grande\">somma: " + (r.RA + r.RB) + " N</p></div>"; }
  function erLettura(r) {
    if (r.Q === 0) { return "Senza carico i due appoggi si dividono a metà il peso della trave."; }
    if (r.x === 200) { return "Carico al centro: i due appoggi lavorano allo stesso modo."; }
    return "Il carico è più vicino ad " + (r.x < 200 ? "A" : "B") + ": è " + (r.x < 200 ? "A" : "B") + " a sostenere di più.";
  }

  // legge di Stevin con g = 9,8 N/kg e pressione atmosferica 101300 Pa
  function stevin(h, d) { var pl = Math.round(d * 98 * h / 10); return { h: h, d: d, pl: pl, tot: 101300 + pl }; }
  function stFigura(r) { return "<div><p class=\"fz-grande\">dal liquido: " + r.pl + " Pa</p><p class=\"fz-grande\">totale: " + r.tot + " Pa</p></div>"; }
  function stLettura(r) { return r.h === 0 ? "In superficie c’è solo la pressione dell’atmosfera." : "La pressione dovuta al liquido cresce in proporzione alla profondità."; }
  // torchio idraulico: n = rapporto tra le sezioni S2/S1, d = corsa del pistone piccolo in cm
  function pascal(f, d, n) { return { f: f, d: d, n: n, F2: f * n, d2: d / n }; }
  function psFigura(r) { return "<div><p class=\"fz-grande\">forza sul grande: " + r.F2 + " N</p><p class=\"fz-grande\">il grande sale di " + n1(r.d2) + " cm</p></div>"; }
  function psLettura(r) { return "Forza moltiplicata per " + r.n + ", spostamento diviso per " + r.n + ": il lavoro non cambia."; }

  // vasi comunicanti: h1 cm di acqua in un ramo, liquido di densità d2 nell'altro (sopra il livello di separazione)
  function vasi(h1, d2) { return { h1: h1, d2: d2, h2: 1000 * h1 / d2 }; }
  function cm1(x) { return (Math.abs(x * 10 - Math.round(x * 10)) < 1e-9 ? "" : "circa ") + n1(x); }
  function vcFigura(r) { return "<div><p class=\"fz-grande\">acqua: " + r.h1 + " cm</p><p class=\"fz-grande\">altro liquido: " + cm1(r.h2) + " cm</p></div>"; }
  function vcLettura(r) { return r.d2 === 1000 ? "Stesso liquido: le due altezze sono uguali." : r.d2 < 1000 ? "Il liquido meno denso deve salire più in alto per premere allo stesso modo." : "Il liquido più denso si ferma più in basso."; }
  // corpo di densità d e volume V litri nel liquido di densità dl, g = 9,8
  function archimede(d, V, dl) { return { d: d, V: V, dl: dl, P: d * V * 98 / 10000, S: dl * V * 98 / 10000, esito: d < dl ? "galleggia" : d > dl ? "affonda" : "resta sospeso", imm: d < dl ? 100 * d / dl : 100 }; }
  function arFigura(r) { return "<div><p class=\"fz-grande\">peso: " + cm1(r.P) + " N</p><p class=\"fz-grande\">spinta se tutto immerso: " + cm1(r.S) + " N</p><p class=\"fz-grande\">il corpo " + r.esito + "</p></div>"; }
  function arLettura(r) { return r.d < r.dl ? "Resta immerso per " + cm1(r.imm) + "% del volume." : r.d > r.dl ? "Il peso supera la spinta anche a corpo tutto immerso." : "Peso e spinta si equivalgono: il corpo sta fermo a qualunque profondità."; }

  var API = { vasi: vasi, vcFigura: vcFigura, vcLettura: vcLettura, archimede: archimede, arFigura: arFigura, arLettura: arLettura, stevin: stevin, stFigura: stFigura, stLettura: stLettura, pascal: pascal, psFigura: psFigura, psLettura: psLettura, trave: trave, erFigura: erFigura, erLettura: erLettura, baricentro: baricentro, brFigura: brFigura, brLettura: brLettura, leva: leva, lvFigura: lvFigura, lvLettura: lvLettura, momento: momento, moFigura: moFigura, moLettura: moLettura, coppia: coppia, cpFigura: cpFigura, cpLettura: cpLettura, punto: punto, pmFigura: pmFigura, pmLettura: pmLettura, piano: piano, piFigura: piFigura, piLettura: piLettura, attrito: attrito, atFigura: atFigura, atLettura: atLettura, vincolo: vincolo, rvFigura: rvFigura, rvLettura: rvLettura, peso: peso, fpFigura: fpFigura, fpLettura: fpLettura, molla: molla, hkFigura: hkFigura, hkLettura: hkLettura };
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
    widget("vc-widget", "vc", [["h", " cm"]], "800", function (v, m) { var r = vasi(v[0], +m); return [vcFigura(r), vcLettura(r)]; });
    widget("ar-widget", "ar", [["d", " kg/m³"], ["v", " L"]], "1000", function (v, m) { var r = archimede(v[0], v[1], +m); return [arFigura(r), arLettura(r)]; });
    widget("st-widget", "st", [["h", " m"]], "1000", function (v, m) { var r = stevin(v[0], +m); return [stFigura(r), stLettura(r)]; });
    widget("ps-widget", "ps", [["f", " N"], ["d", " cm"]], "20", function (v, m) { var r = pascal(v[0], v[1], +m); return [psFigura(r), psLettura(r)]; });
    widget("er-widget", "er", [["q", " N"], ["x", " cm"]], "200", function (v, m) { var r = trave(v[0], v[1], +m); return [erFigura(r), erLettura(r)]; });
    widget("br-widget", "br", [["a", " kg"], ["b", " kg"]], "100", function (v, m) { var r = baricentro(v[0], v[1], +m); return [brFigura(r), brLettura(r)]; });
    widget("lv-widget", "lv", [["m", " cm"], ["r", " cm"]], "60", function (v, m) { var r = leva(v[0], v[1], +m); return [lvFigura(r), lvLettura(r)]; });
    widget("mo-widget", "mo", [["f", " N"], ["d", " cm"]], "perp", function (v, m) { var r = momento(v[0], v[1], m); return [moFigura(r), moLettura(r)]; });
    widget("cp-widget", "cp", [["f", " N"], ["d", " cm"]], "antiorario", function (v, m) { var r = coppia(v[0], v[1], m); return [cpFigura(r), cpLettura(r)]; });
    widget("pm-widget", "pm", [["a", " N"], ["b", " N"]], "perp", function (v, m) { var r = punto(v[0], v[1], m); return [pmFigura(r), pmLettura(r)]; });
    widget("pi-widget", "pi", [["m", " kg"], ["h", " cm"]], "liscio", function (v, m) { var r = piano(v[0], v[1], m); return [piFigura(r), piLettura(r)]; });
    widget("at-widget", "at", [["m", " kg"], ["f", " N"]], "legno", function (v, m) { var r = attrito(v[0], v[1], m); return [atFigura(r), atLettura(r)]; });
    widget("rv-widget", "rv", [["m", " kg"], ["f", " N"]], "appoggio", function (v, m) { var r = vincolo(v[0], v[1], m); return [rvFigura(r), rvLettura(r)]; });
    widget("fp-widget", "fp", [["m", " kg"]], "98", function (v, m) { var r = peso(v[0], +m); return [fpFigura(r), fpLettura(r)]; });
    widget("hk-widget", "hk", [["k", " N/m"], ["f", " N"]], "molla", function (v, m) { var r = molla(v[0], v[1]); return [hkFigura(r, m), hkLettura(r)]; });
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", init); } else { init(); }
})();

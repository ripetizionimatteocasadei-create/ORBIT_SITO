"""Prova nel browser (Playwright per Python) delle lezioni: telefono 320 px, iPhone 13 e desktop.
Controlla: nessuno scroll laterale, nessun errore JS, nessuna richiesta fuori da localhost, nessun file mancante,
widget che reagisce (pulsante + slider), 3 pulsanti "Un altro esercizio simile" che cambiano l'esercizio.
Uso: con il server attivo (python -m http.server 8765 nella radice) -> python bozze/strumenti/prova_browser.py [porta]
Per una lezione nuova aggiungi una riga a PAGINE: slug -> (id del widget, pulsante da premere, slider, zona che deve cambiare)."""
import sys
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

BASE = f"http://localhost:{sys.argv[1] if len(sys.argv) > 1 else 8765}/blog/"
PAGINE = {
    "operazioni-numeri-naturali-interi-loro-proprieta": ("prop-widget", "[data-op='*']", "#pr-a", "[data-pr='righe']"),
    "potenze-proprieta-potenze": ("pot-widget", "[data-tipo='quoziente']", "#pw-m", "[data-pw='figura']"),
    "multipli-divisori-mcd-mcm": ("md-widget", "[data-modo='mcm']", "#md-b", "[data-md='figura']"),
    "criteri-divisibilita": ("dv-widget", "[data-d='11']", "#dv-n", "[data-dv='figura']"),
    "scomposizione-fattori-primi": ("ff-widget", "[data-modo='albero']", "#ff-n", "[data-ff='figura']"),
    "espressioni-numeri-interi-risolvono": ("ex-widget", "[data-es-w='annidate']", "#ex-k", "[data-ex='figura']"),
    "frazioni-operazioni-frazioni": ("fr-widget", "[data-modo='*']", "#fr-a", "[data-fr='figura']"),
    "confrontare-frazioni": ("cf-widget", "[data-modo='comune']", "#cf-a", "[data-cf='figura']"),
    "numeri-decimali-frazione-generatrice": ("dc-widget", "[data-modo='generatrice']", "#dc-d", "[data-dc='figura']"),
    "potenze-esponente-negativo": ("pn-widget", "[data-modo='3']", "#pn-k", "[data-pn='figura']"),
    "grandezze-fisiche-unita-sistema-internazionale": ("si-widget", "[data-modo='g']", "#si-p", "[data-si='figura']"),
    "notazione-scientifica-ordine-grandezza": ("ns-widget", "[data-modo='ordine']", "#ns-n", "[data-ns='figura']"),
    "incertezza-misura-cifre-significative": ("in-widget", "[data-modo='risultato']", "#in-a", "[data-in='figura']"),
    "equivalenze-unita-misura": ("um-widget", "[data-modo='2']", "#um-u", "[data-um='figura']"),
    "densita": ("de-widget", "[data-modo='7']", "#de-v", "[data-de='figura']"),
    "grandezze-scalari-vettoriali": ("sv-widget", "[data-modo='opposto']", "#sv-m", "[data-sv='figura']"),
    "somma-differenza-vettori": ("sd-widget", "[data-modo='differenza']", "#sd-g", "[data-sd='figura']"),
    "scomposizione-vettore-componenti": ("sc-widget", "[data-modo='triangolo']", "#sc-g", "[data-sc='figura']"),
    "prodotto-scalare-prodotto-vettoriale": ("pr-widget", "[data-modo='vettoriale']", "#pr-g", "[data-pr='figura']"),
    "percentuali-calcolano": ("pc-widget", "[data-modo='sconto']", "#pc-p", "[data-pc='figura']"),
    "proporzioni-proprieta-proporzioni": ("pp-widget", "[data-modo='invertire']", "#pp-k", "[data-pp='figura']"),
    "rapporti-grandezze-proporzionali": ("gp-widget", "[data-modo='inversa']", "#gp-x", "[data-gp='figura']"),
    "insiemi-modi-rappresentarli": ("is-widget", "[data-modo='venn']", "#is-n", "[data-is='figura']"),
    "unione-intersezione-differenza-insiemi": ("ui-widget", "[data-modo='differenza']", "#ui-b", "[data-ui='figura']"),
    "forza-peso-massa": ("fp-widget", "[data-modo='16']", "#fp-m", "[data-fp='figura']"),
    "forza-elastica-legge-hooke": ("hk-widget", "[data-modo='grafico']", "#hk-f", "[data-hk='figura']"),
    "proposizioni-logiche-connettivi": ("lg-widget", "[data-modo='o']", "#lg-q", "[data-lg='figura']"),
    "quantificatori-negazione-frase": ("qn-widget", "[data-modo='esiste']", "#qn-a", "[data-qn='figura']"),
    "attrito-statico-dinamico": ("at-widget", "[data-modo='gomma']", "#at-f", "[data-at='figura']"),
    "reazioni-vincolari": ("rv-widget", "[data-modo='spinge']", "#rv-m", "[data-rv='figura']"),
    "equilibrio-punto-materiale": ("pm-widget", "[data-modo='stesso']", "#pm-a", "[data-pm='figura']"),
    "piano-inclinato-equilibrio": ("pi-widget", "[data-modo='ruvido']", "#pi-h", "[data-pi='figura']"),
    "monomi-operazioni-monomi": ("mn-widget", "[data-modo='quoziente']", "#mn-a", "[data-mn='figura']"),
    "polinomi-operazioni-polinomi": ("pl-widget", "[data-modo='differenza']", "#pl-a", "[data-pl='figura']"),
    "momento-forza": ("mo-widget", "[data-modo='obliqua']", "#mo-f", "[data-mo='figura']"),
    "coppie-forze": ("cp-widget", "[data-modo='orario']", "#cp-d", "[data-cp='figura']"),
    "prodotti-notevoli-quadrato-binomio-differenza-quadrati": ("pn-widget", "[data-modo='differenza']", "#pn-a", "[data-pn='figura']"),
    "cubo-binomio-altri-prodotti-notevoli": ("cb-widget", "[data-modo='somma']", "#cb-b", "[data-cb='figura']"),
    "baricentro": ("br-widget", "[data-modo='200']", "#br-a", "[data-br='figura']"),
    "leve": ("lv-widget", "[data-modo='120']", "#lv-m", "[data-lv='figura']"),
    "equilibrio-corpo-rigido": ("er-widget", "[data-modo='400']", "#er-x", "[data-er='figura']"),
    "scomposizione-raccoglimento-totale-parziale": ("rc-widget", "[data-modo='totale']", "#rc-a", "[data-rc='figura']"),
    "scomposizione-prodotti-notevoli": ("sn-widget", "[data-modo='cubi']", "#sn-b", "[data-sn='figura']"),
    "pressione-legge-stevin": ("st-widget", "[data-modo='920']", "#st-h", "[data-st='figura']"),
    "principio-pascal": ("ps-widget", "[data-modo='50']", "#ps-f", "[data-ps='figura']"),
    "scomposizione-trinomio-secondo-grado-1a-superiore": ("tr-widget", "[data-modo='2']", "#tr-a", "[data-tr='figura']"),
    "mcd-mcm-polinomi": ("mm-widget", "[data-modo='numeri']", "#mm-b", "[data-mm='figura']"),
    "vasi-comunicanti": ("vc-widget", "[data-modo='13600']", "#vc-h", "[data-vc='figura']"),
    "spinta-archimede-galleggiamento": ("ar-widget", "[data-modo='920']", "#ar-d", "[data-ar='figura']"),
    "frazioni-algebriche-operazioni": ("fa-widget", "[data-modo='quoziente']", "#fa-b", "[data-fa='figura']"),
    "divisione-polinomi": ("dv-widget", "[data-modo='quad']", "#dv-b", "[data-dv='figura']"),
    "regola-ruffini": ("rf-widget", "[data-modo='-1']", "#rf-d", "[data-rf='figura']"),
}
ok = True
with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctxs = {
        "320px": dict(viewport={"width": 320, "height": 640}, is_mobile=True, has_touch=True, device_scale_factor=2),
        "iPhone 13": pw.devices["iPhone 13"],
        "desktop": dict(viewport={"width": 1366, "height": 900}),
    }
    for nome, opt in ctxs.items():
        ctx = b.new_context(**opt)
        for slug, (wid, bott, slider, area) in PAGINE.items():
            p = ctx.new_page()
            errori, esterne, falliti = [], [], []
            p.on("pageerror", lambda e: errori.append(str(e)))
            p.on("console", lambda m: errori.append(m.text) if m.type == "error" else None)
            p.on("request", lambda r: esterne.append(r.url) if urlparse(r.url).hostname not in ("localhost", "127.0.0.1") and not r.url.startswith("data:") else None)
            p.on("requestfailed", lambda r: falliti.append(r.url))
            p.on("response", lambda r: falliti.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            p.goto(BASE + slug + "/", wait_until="networkidle")
            # scorre tutta la pagina (fa partire gli esercizi e le animazioni)
            h = p.evaluate("document.documentElement.scrollHeight")
            for y in range(0, h, 500):
                p.evaluate(f"window.scrollTo(0,{y})"); p.wait_for_timeout(40)
            p.wait_for_timeout(600)
            largo = p.evaluate("Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - window.innerWidth")
            # widget: controlli visibili, cambio operazione/proprietà, slider
            prima = p.locator(area).inner_html()
            p.locator(bott).dispatch_event("click")
            p.locator(slider).evaluate("e => { e.value = e.max; e.dispatchEvent(new Event('input')); }")
            dopo = p.locator(area).inner_html()
            widget_ok = prima != dopo and p.locator("#" + wid + " [hidden]").count() == 0
            # widget più largo dello schermo?
            wlargo = p.evaluate(f"document.getElementById('{wid}').getBoundingClientRect().right - window.innerWidth")
            # esercizi: 3 card con pulsante, il pulsante cambia il testo
            n_btn = p.locator(".prova .es-nuovo").count()
            cambi = 0
            for i in range(n_btn):
                card = p.locator(".prova").nth(i)
                t0 = card.locator(".prova-testo").inner_text()
                for _ in range(4):
                    card.locator(".es-nuovo").dispatch_event("click"); p.wait_for_timeout(50)
                    if card.locator(".prova-testo").inner_text() != t0: cambi += 1; break
            katex_err = p.locator(".katex-error").count()
            esito = (largo <= 0 and wlargo <= 1 and not errori and not esterne and not falliti and widget_ok and n_btn == 3 and cambi == 3 and katex_err == 0)
            ok &= esito
            print(f"[{'OK' if esito else 'NO'}] {nome:9s} {slug[:28]:28s} scroll-lat={largo} widget={'ok' if widget_ok else 'NO'} pulsanti={n_btn} cambiati={cambi} errori={errori[:2]} esterne={esterne[:2]} falliti={falliti[:3]}")
            p.close()
        ctx.close()
    b.close()
print("ESITO:", "tutto ok" if ok else "PROBLEMI")
sys.exit(0 if ok else 1)

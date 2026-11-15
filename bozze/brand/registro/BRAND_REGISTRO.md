# ORBIT — stile per la parte clienti del registro (prenotazioni)

Obiettivo: chi prenota deve ritrovare **lo stesso aspetto di orbitripetizioni.it**. La parte riservata al titolare può restare com'è. Sono vincolanti solo le cose sotto. In caso di dubbio guarda `assets/css/brand-registro.css` (valori reali) e `esempio-prenotazione.html` (resa).

## Identità in una riga
Tema **scuro unico**, card "vetro", un solo accento forte (**arancio**), gradiente arancio→viola→ciano solo sui titoli chiave, titoli grandi, testo grigio-azzurro, etichette tecniche in maiuscolo. Tono: dai del "tu", frasi corte, niente urgenza finta.

## Colori (variabili CSS già nel file)
| Nome | Valore | Uso |
|---|---|---|
| `--ink` | `#050B18` | sfondo pagina |
| `--orange` / `--orange-soft` | `#F2811D` / `#F9A752` | accento, pulsante primario (gradiente), selezioni, etichette, link |
| `--white` | `#FFFFFF` | titoli, testo principale |
| `--slate` | `#9AA7BE` | testo del corpo e etichette dei moduli |
| `--slate-light` | `#6B7690` | solo elementi non essenziali (contrasto 4,3:1: sotto 4,5) |
| `--cyan` | `#22D3EE` | focus, "libero", informazioni |
| `--violet` | `#7C6CF9` | accento secondario / sfondo |
| `--navy` | `#0B1E3D` | blu di marca |
| `--line` / `--glass` | bianco al 8% / 4,5% | bordi sottili / fondo delle card |
**Stati (estensione per le interfacce, il sito non li ha):** ok `#34D399`, errore `#FF7A7A`, attenzione `#F9A752`, info `#22D3EE`. Mai solo colore: sempre etichetta in testo ("Fatto", "Errore"…) o icona.
Gradiente di marca: `linear-gradient(135deg, #F2811D, #F9A752)` per i pulsanti; per i titoli `white → orange-soft → violet → cyan`.

## Font (ospitati nel progetto, vedi `assets/fonts/` e `assets/css/fonts.css`)
- **Space Grotesk** 500–700: titoli, numeri, pulsanti.
- **Inter** 400–700: testo e interfaccia.
- **IBM Plex Mono** 400–500: etichette in maiuscolo (`letter-spacing .06–.14em`), orari, date, codici.
Titoli: `clamp(1.9rem, 5vw, 2.8rem)`, peso 700, `letter-spacing -0.02em`. Corpo: 1rem/1.6.

## Forme e spazi
Card: raggio **20px**, bordo `--line`, riempimento `--glass`. Pulsanti **a pillola** (raggio 100px), altezza ≥ 48px. Campi: raggio 10px, altezza ≥ 48px, focus con bordo arancio e alone. Larghezza di lettura 720px (1000px per elenchi). Padding laterale ≥ 16px. Tutto ciò che si tocca ≥ 44px.

## Componenti pronti (in `brand-registro.css`)
`reg-card`, `reg-btn` (primario/secondario/ghost/pericolo), `reg-campo` (+ stato `invalido`), `reg-check`, `reg-avviso` (ok/errore/attenzione/info), `reg-passi` (indicatore dei passi), `reg-cal` (calendario), `reg-orari` (orari), `reg-dl` (riepilogo), `reg-stato` (confermata/in attesa/annullata), `reg-tabella` (diventa schede su telefono). Riusali prima di crearne di nuovi; non inventare altre tinte, font, ombre pesanti o bordi spessi.

## Accessibilità
Focus sempre visibile (contorno ciano 2px); etichetta su ogni campo; errori vicino al campo e con `aria-describedby`; `aria-pressed` sui pulsanti di selezione; contenuto comprensibile anche senza colore; rispetta `prefers-reduced-motion`; usa `<dialog>` o un pannello semplice per i modali, niente popup invasivi.

## PRIVACY E SICUREZZA (obbligatorie: clienti anche minorenni, GDPR)
1. **Nessuna risorsa da server esterni**: font, CSS, JS e icone restano nel progetto. Vietati Google Fonts, CDN pubblici, Font Awesome online, YouTube/Maps incorporati, pixel di tracciamento.
2. **Nessun servizio di terzi nelle pagine clienti senza approvazione di Matteo** (reCAPTCHA, calendari o mappe incorporati, chat, analytics, pagamenti): ognuno comunica dati a un terzo e va dichiarato nell'informativa privacy. Per proteggere i moduli usa difese lato server (limiti di richieste, token anti-CSRF, campo trappola), non strumenti di terzi.
3. **Raccogli il minimo**: solo ciò che serve a gestire la lezione. Nessun dato sensibile nelle note. Non mostrare mai dati di altri clienti.
4. **Nessun segreto nel codice** (chiavi, token, password, `.env`). Cookie solo tecnici, `Secure`, `HttpOnly`, `SameSite`.
5. **Analytics solo dopo consenso**: non aggiungere strumenti di misura o cookie senza passare dal banner del sito.
6. **Verifica prima di consegnare**: scheda Rete del browser (o uno script): ogni richiesta deve andare al dominio dell'app. Esempio incluso: l'anteprima.

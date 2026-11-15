# ORBIT | RIPETIZIONI — Identità e front-end (guida per chi costruisce pagine)

Questa guida descrive come è fatto il sito **orbitripetizioni.it** (marchio di Matteo Casadei, ripetizioni di matematica, fisica, chimica, biologia, informatica, Milano e online). Serve a mantenere lo stesso aspetto e gli stessi principi di privacy su ogni nuova pagina. I valori qui sotto sono quelli reali dei file CSS inclusi nel kit: in caso di dubbio **vince il CSS**.

## 1. Cosa trasmette il marchio
- **Metodo, non scorciatoie.** Il sito dice "ti faccio ragionare", non "ti do la soluzione". Il design è tecnico e curato, ma non freddo.
- **Orbita** come motivo: cerchi sottili, punti che girano, tre piccoli pianeti (arancio, bianco, ciano) attorno a una stella arancio. Appare nel logo, nell'etichetta di sezione e nell'hero.
- **Registro:** dare del "tu", frasi corte, tono diretto e caldo. Niente adulazione, niente urgenza finta, niente promesse di voti. Le regole di scrittura sono in `docs/REGOLE_APPRESE.md`.

## 2. Logo e icone (cartella `assets/img/`)
| File | Uso |
|---|---|
| `logo-mark.png` (124×119) | Solo il marchio (orbita con pianeta). Si usa nella barra in alto e nel footer, a lato della scritta ORBIT. |
| `logo.png` (240×227) | Marchio più grande: immagine social e dati strutturati. |
| `favicon-16.png`, `favicon-32.png`, `apple-touch-icon.png`, `../favicon.ico` | Icone del browser. |
Il logo ha sfondo trasparente ed è pensato per **sfondo scuro**. Non deformarlo, non cambiarne i colori, non metterlo su sfondi chiari o con rumore. Scritta accanto: **ORBIT** in Space Grotesk 700, maiuscolo.

## 3. Colori
Il sito ha **un solo tema, scuro** (nessun tema chiaro). Tutti i colori sono variabili CSS in `assets/css/v2.css` (`:root`), riportate anche in `tokens.css`.

| Variabile | Valore | Uso |
|---|---|---|
| `--ink` | `#050B18` | Sfondo della pagina (nero-blu profondo). |
| `--ink-2` | `#0A1730` | Sfondi secondari, copertine. |
| `--navy` / `--navy-deep` | `#0B1E3D` / `#071527` | Blu di marca, superfici profonde. |
| `--orange` | `#F2811D` | **Colore principale di marca**: pulsanti, accenti, numeri dei passi. |
| `--orange-soft` | `#F9A752` | Etichette, link, evidenziazioni di testo. |
| `--white` | `#FFFFFF` | Titoli e testo principale. |
| `--slate` | `#9AA7BE` | Testo del corpo (grigio-azzurro). |
| `--slate-light` | `#6B7690` | Testo molto secondario, date, didascalie. |
| `--cyan` | `#22D3EE` | Accento freddo: soluzioni, punti interattivi, "ok". |
| `--violet` | `#7C6CF9` | Accento: vertici, tangenti, secondo livello. |
| `--line` | `rgba(255,255,255,.08)` | Bordi sottili. |
| `--glass` / `--glass-hover` | `rgba(255,255,255,.045)` / `.08` | Riempimento delle card "vetro". |

**Gradiente di marca:** arancio → viola → ciano (`linear-gradient(90deg, orange, violet, cyan)`), usato per la barra di avanzamento e per i titoli evidenziati (`.gradient-text`). Il pulsante primario è un gradiente `orange → orange-soft` con testo `--ink`.

**Contrasto (su `--ink`)**: bianco 19,7 · slate 8,1 · arancio 7,4 · arancio chiaro 10,0 · ciano 10,9 · viola 5,0 · `--slate-light` **4,3** (sotto 4,5: usalo solo per testo secondario non essenziale e mai per informazioni importanti). Testo `--ink` sul pulsante arancio: 7,4.

**Regola dei colori:** il testo non prende mai il colore di una serie di dati; arancio = azione/marca, ciano e viola = significati nei grafici (soluzioni e vertici). Non inventare nuove tinte: usa le variabili.

## 4. Tipografia (font **ospitati sul sito**, nessuna richiesta a Google)
| Ruolo | Famiglia | Pesi | Dove |
|---|---|---|---|
| Titoli (`--display`) | **Space Grotesk** | 400, 500, 600, 700 | H1/H2/H3, numeri grandi, pulsanti, logo scritto. |
| Testo (`--body`) | **Inter** | 400, 500, 600, 700 | Corpo, interfaccia. |
| Etichette (`--mono`) | **IBM Plex Mono** | 400, 500 | Etichette in maiuscolo con spaziatura larga, date, didascalie, codice. |
Licenza di tutti e tre: SIL Open Font License 1.1 (`assets/fonts/LICENZE-FONT.txt`). I file `.woff2` sono in `assets/fonts/`, dichiarati in `assets/css/fonts.css` (`font-display: swap`, sottoinsieme latino: copre l'italiano). Simboli matematici fuori dal sottoinsieme (Δ, ≥, ≤, ≠, →) usano il font di sistema: va bene.

**Scala (valori reali):**
- Hero: `clamp(2.8rem, 6.2vw, 5.2rem)`, peso 700, `line-height 1.03`, `letter-spacing -0.02em`.
- Titolo di sezione: `clamp(1.9rem, 3.6vw, 2.9rem)`, peso 600, `letter-spacing -0.02em`.
- Titolo di articolo: `clamp(2rem, 4.4vw, 3.1rem)`.
- Corpo articolo: `1.08rem`, `line-height 1.85`, larghezza massima `720px`.
- Etichetta (`.eyebrow`): mono, `0.76rem`, maiuscolo, `letter-spacing 0.14em`, colore arancio chiaro, con piccola orbita animata.
Formule matematiche: KaTeX, pre-renderizzato nell'HTML (nessun JavaScript per leggerle), font in `assets/vendor/katex/`.

## 5. Spazi, forme, griglia
- Contenitore `.wrap`: max `1200px`, padding laterale `32px`. Colonna articolo: `720px`.
- Sezioni: `padding 150px 0` su desktop, `100px 0` sotto i 900px.
- **Card "vetro" (`.glass`)**: sfondo `--glass`, bordo `--line`, raggio **20px**, `backdrop-filter: blur(16px)`; al passaggio del mouse bordo arancio e leggero sollevamento. Sotto i 900px di larghezza il blur è tolto e il fondo diventa un blu scuro più coprente (`rgba(16,27,48,.6)`): stesso aspetto, meno costo di rendering.
- Pulsanti: pillola (raggio 100px), padding `16px 30px`, peso 600. Primario = gradiente arancio; secondario `.btn-glass`.
- Bersagli toccabili **≥ 44px** sul telefono.
- Sfondo: tre "blob" sfocati (arancio, viola, ciano) che si muovono lentamente (`#mesh`), più una grana leggerissima. Su telefono il blur è ridotto.

## 6. Componenti già pronti (classi in `v2.css`, `v2-blog.css`, `v2-blog-math.css`)
- **Struttura**: `header`/`nav` fissi con `.brand`, `.nav-links`, `.nav-cta`; `.hero-title`, `.hero-sub`, `.hero-stats`/`.stat-chip`; `.marquee`; `.section-title`, `.section-lede`, `.eyebrow`.
- **Card**: `.glass`, `.bento-grid`, `.metodo-card`, `.timeline-step`, `.course-card`, `.testimonial-card`, `.post-card`.
- **Articolo** (`.post-body`, `.math-post`): `.answer-box` (risposta breve), `.formula-box`, `.casi` (tre casi affiancati), `.passi` (passi numerati con cerchio arancio), `.prova` + `details.aiuto` (esercizi con aiuti a scalini), `.errore` (errori tipici), `.faq`, `.correlati`, `.post-cta`.
- **Widget** (JavaScript puro, funzionano da telefono): grafico a parabola con slider (`equazione2.js`), disequazioni (`disequazione2.js`), moto (`moto.js`). Sempre con la versione statica già presente nell'HTML.
Riusa questi componenti prima di inventarne di nuovi.

## 7. Movimento
Scorrimento morbido e cursore personalizzato **solo** su desktop con mouse (`hover:hover` + `pointer:fine`); animazioni di comparsa (`.reveal`). Tutto si spegne con `prefers-reduced-motion`. Su telefono: niente effetti che fanno sparire contenuto durante lo scroll (storico di un bug reale: `mix-blend-mode` su elementi a schermo intero su iOS Safari).

## 8. Accessibilità
Un solo H1; gerarchia ordinata; `alt` descrittivo su ogni immagine (vuoto solo per decorazioni); contrasto come sopra; focus visibile (contorno ciano di 2px); controlli con etichetta; il contenuto deve essere leggibile **senza JavaScript** (le interazioni migliorano la pagina ma non la reggono); `lang="it"`.

## 9. PRIVACY E SICUREZZA — regole obbligatorie
Il sito si rivolge a persone in Italia e UE: GDPR/ePrivacy valgono davvero (anche minorenni tra gli studenti). Per questo:
1. **Niente risorse da server esterni.** Font, CSS, JavaScript, librerie, icone, immagini, video: tutto **scaricato e servito dal sito**. Vietati Google Fonts (anche con `<link>`), CDN pubblici (cdnjs, jsDelivr, unpkg), Font Awesome da CDN, YouTube/Vimeo/Maps incorporati, pixel di tracciamento. Una richiesta a un server terzo comunica l'indirizzo IP del visitatore a quel terzo senza consenso.
2. **Analytics solo dopo consenso.** Google Analytics 4 e Microsoft Clarity partono **solo** se l'utente accetta nel banner (`consent.js`, non incluso in questo kit): non aggiungere altri strumenti di misura o cookie, e non caricare nulla prima del consenso. Il banner permette di cambiare scelta (link "Preferenze cookie" nel footer).
3. **Nessun dato personale nelle pagine** oltre ai contatti professionali pubblicati dal titolare. Mai nomi, foto o voti di studenti; le recensioni sono abbreviate (nome e iniziale) e vengono dal titolare. Niente dati inventati (recensioni, risultati, statistiche).
4. **Nessun segreto nel codice**: niente chiavi, token, password, file `.env`, ID interni nei file che condividi.
5. **Moduli e invii**: nessun modulo deve inviare dati a terzi non dichiarati nella Privacy Policy. Se serve un modulo nuovo, scrivilo come progetto separato da approvare.
6. **Licenze**: solo materiale con licenza che consente l'uso commerciale (font OFL, KaTeX MIT, Manim MIT). Ogni nuovo asset: indica fonte e licenza.
7. **Verifica prima di consegnare**: apri la pagina con gli strumenti del browser (scheda Rete) o con uno script e controlla che **tutte** le richieste vadano al dominio del sito. Il kit include un controllo di esempio (`bozze/strumenti/controlli_post.py`, punto 8, nel repo principale).

## 10. Fare e non fare
**Fai:** sfondo scuro, molto spazio, card vetro, titoli grandi e testo grigio-azzurro, un solo accento forte (arancio) per volta, gradiente solo nei titoli chiave, componenti riusati, mobile-first.
**Non fare:** tema chiaro; nuove tinte; ombre pesanti; bordi spessi; testo piccolo su `--slate-light`; carosello automatico; popup; animazioni che girano per sempre senza motivo; font o icone esterne; tracciatori; frasi marketing ("solo per oggi", "garantito", voti promessi); il nome del tipo di liceo ("liceo scientifico"): si scrive "1ª superiore", "2ª superiore", ecc.

## 11. Come guardare il sito di riferimento
Nella cartella del kit: `python3 -m http.server 8000`, poi apri `http://localhost:8000/` (home di esempio), `/blog/` e `/blog/come-risolvere-equazioni-secondo-grado/`. Contatti, recensioni e foto sono sostituiti da segnaposto.

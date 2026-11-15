# Messaggio da incollare nella sessione (front-end / brand ORBIT)

Ciao. Lavori sul front-end del sito **orbitripetizioni.it** (ORBIT | RIPETIZIONI, di Matteo Casadei). In questa cartella trovi il **kit di riferimento**, già scaricato in locale.

1. Leggi per prima cosa `BRAND.md`: identità, colori, font, componenti, regole di privacy. È vincolante. Poi guarda `tokens.css` e il mini-sito di riferimento: avvialo con `python3 -m http.server 8000` e apri `/`, `/blog/`, `/blog/come-risolvere-equazioni-secondo-grado/`. Le regole di scrittura sono in `docs/REGOLE_APPRESE.md`.
2. **Regole non negoziabili.**
   - **Niente risorse esterne**: nessun Google Fonts, CDN, icone online, video o mappe incorporati, pixel di tracciamento. Font, CSS e JavaScript restano nel progetto (i font sono già in `assets/fonts/`). Prima di consegnare verifica con il browser (Rete) o con uno script che **tutte le richieste vadano al dominio del sito**.
   - **Nessun dato personale, chiavi o segreti** nei file. Contatti, recensioni e foto del kit sono segnaposto: non sostituirli con dati reali, lo faccio io.
   - **Nessun deploy, nessun push su Netlify, mai.** Lavora solo in locale e consegna uno zip o i file modificati.
   - Non toccare analytics e banner dei cookie (`consent.js` non è nel kit).
3. **Stile**: un solo tema, scuro. Usa solo le variabili colore e i componenti già presenti (`v2.css`, `v2-blog.css`, `v2-blog-math.css`); non inventare tinte, font o ombre. Titoli Space Grotesk, testo Inter, etichette IBM Plex Mono. Mobile-first, bersagli toccabili ≥ 44px, `prefers-reduced-motion` rispettato, contenuto leggibile senza JavaScript.
4. **Contenuti e tono**: tu allo studente, frasi corte, niente adulazione, niente urgenza finta, niente promesse di voti, niente "liceo scientifico" (si scrive "1ª superiore", "2ª superiore", ecc.).
5. **Prima di consegnare**: un solo H1, `alt` su tutte le immagini, controllo del contrasto, anteprima desktop e telefono (screenshot), e un elenco delle richieste di rete (devono essere solo locali).
6. Se qualcosa non è chiaro, scegli il default più prudente e scrivilo in un file `DECISIONI.md`: non fermarti a chiedere.

**Il compito:** [scrivi qui cosa deve fare]

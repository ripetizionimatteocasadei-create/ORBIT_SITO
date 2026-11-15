# Kit di riferimento ORBIT (front-end e brand)

Contenuto dello zip, tutto **già scaricato e funzionante offline**:
- `BRAND.md` — identità, colori, font, componenti, privacy: **da leggere per primo**.
- `MESSAGGIO_SESSIONE.md` — il testo da incollare nella sessione che usa il kit.
- `tokens.css` — le variabili colore/font/animazione.
- `assets/css/` — `fonts.css` (font locali), `v2.css` (base e componenti), `v2-blog.css` (blog), `v2-blog-math.css` (articoli con formule e widget).
- `assets/fonts/` — Space Grotesk, Inter, IBM Plex Mono (`.woff2`, licenza SIL OFL in `LICENZE-FONT.txt`).
- `assets/vendor/katex/` — KaTeX con i suoi font (formule renderizzate in locale).
- `assets/img/` — logo, marchio, favicon.
- `assets/js/` — `v2.js` (movimento) e i tre widget (`equazione2.js`, `disequazione2.js`, `moto.js`).
- `index.html`, `blog/index.html`, `blog/come-risolvere-equazioni-secondo-grado/index.html` — pagine di riferimento. **Contatti, recensioni e foto sono segnaposto.**
- `docs/REGOLE_APPRESE.md` — regole di scrittura.

Per vederlo: `python3 -m http.server 8000` dentro la cartella, poi `http://localhost:8000/`.

**Non incluso di proposito:** file `.env` o chiavi, `consent.js` (contiene identificativi di analytics), foto di Matteo, recensioni vere, numero di telefono, email, indirizzo.

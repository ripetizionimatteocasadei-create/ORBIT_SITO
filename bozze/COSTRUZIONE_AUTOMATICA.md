# Costruzione programmata dei post: procedura di ogni esecuzione

Ogni giorno, in automatico, vengono preparate **2 lezioni** (le prossime della coda). Niente viene pubblicato: Matteo le rivede e, solo se approva, si fa l'integrazione e il merge (un deploy a lotti).

## Regole non negoziabili
1. **Nessun push o deploy su Netlify, mai.** Si pusha solo sul branch `claude/youthful-gates-kalan7` (mai `main`, mai altri branch). Nessun merge, nessuna pubblicazione.
2. **Nessuna risorsa da server esterni** (font, CDN, icone online, embed, tracciamento). Nessun dato personale, chiave o segreto nei file.
3. Ogni numero nei testi viene dal codice (sympy). Nessun conto a mente.
4. Se qualcosa non torna dopo un tentativo ragionevole di sistemarlo: **salta** quella lezione, scrivi il motivo in `bozze/coda_problemi.md` e prendi la successiva. Niente cicli infiniti.
5. Massimo 2 lezioni per esecuzione. Se i limiti di utilizzo sono vicini, fermati e salva lo stato (commit con i file già verificati).

## Passi
**0. Preparazione**
`git fetch origin claude/youthful-gates-kalan7 && git checkout claude/youthful-gates-kalan7 && git pull`, poi `bash bozze/strumenti/setup.sh` (il container è temporaneo) e, per i test nel browser, `python3 -m http.server 8765` nella radice del repo (in background).

**1. Leggi (una volta per esecuzione)**
`bozze/REGOLE_APPRESE.md` (regole di scrittura: vincolanti), `bozze/brand/BRAND.md` (colori e componenti), `bozze/PIANO_EDITORIALE.md` (solo se serve), un post modello (`bozze/discriminante/`, `bozze/disequazioni-secondo-grado/`, `bozze/velocita-media-istantanea/`: `meta.json`, `calcoli.py`, `sorgente.html`).

**2. Scegli le lezioni**
`python3 bozze/strumenti/prossime.py 2` mostra le prossime due (prima la prima ondata `*`, poi le guide già iniziate, poi l'ordine dell'albero). Se una lezione risulta troppo piccola o sovrapposta a un'altra, segnalalo in `bozze/coda_problemi.md` (non unirla in silenzio).

**3. Costruisci ogni lezione** (cartella `bozze/<nome>/`, slug da `bozze/indice/mappa_url.csv`)
- `meta.json`, `calcoli.py` (numeri con sympy, `comuni.py`), `sorgente.html` con la struttura dei post esistenti: risposta breve, aggancio con una sola domanda aperta, "Cosa hai notato?", formalizzazione, esempio svolto a passi numerati con stima e controllo, "Prova tu" con 3 esercizi e aiuti a scalini, errori (con perché e come accorgersene), problema nuovo, "In breve", "Se ti blocchi", FAQ, un solo invito finale. 1.200–1.900 parole di prosa.
- **Almeno un elemento interattivo che serve davvero.** Riusa i widget esistenti se il tema coincide; altrimenti costruiscine uno in JavaScript puro (funzione pura + parte grafica) e verificalo con sympy come `verifica_widget.py`, `verifica_disequazione.py`, `verifica_moto.py`.
- **Esercizi "Prova tu" sempre diversi**: aggiungi in `assets/js/esercizi.js` un generatore per ciascuno dei 3 esercizi (numeri "puliti", testo e soluzione coerenti), mettilo in `GEN`, aggiungi `data-es="..."` alle card `.prova` e `"esercizi.js"` in `meta.json` → `scripts`; estendi `bozze/strumenti/verifica_esercizi.py` e rilancialo (deve dare 0 errori).
- Immagine social: `python3 bozze/strumenti/og.py <slug> "<kicker>" "<titolo con <span>>" <motivo>`.
- Costruisci: `python3 bozze/strumenti/costruisci_generico.py <cartella>`.

**4. Controlli (tutti devono passare)**
`python3 bozze/strumenti/controlli_post.py <cartella>`; gli script `verifica_*.py` dei componenti usati; prova nel browser (Playwright) su telefono 320 px, iPhone 13 e desktop: nessuno scroll laterale, nessun errore, nessuna richiesta esterna, widget e "Un altro esercizio simile" funzionanti.

**5. Aggiorna e salva**
- `bozze/indice/albero.txt`: segna la lezione con `~` (bozza in revisione); `bozze/APPROVATI.md`: aggiungila a "In revisione".
- `python3 bozze/strumenti/indice.py --scrivi-blog --tutte` (aggiorna l'indice del blog con tutte le bozze pronte).
- `indice.py --scrivi-blog` scrive anche i pulsanti Precedente/Successiva nelle lezioni: va rilanciato dopo ogni ricostruzione di una pagina.
- Anteprima nel cloud: `python3 bozze/strumenti/anteprima_artifact.py <slug> <file>`, pubblicala con lo strumento Artifact (privata), aggiungi lo slug → URL in `bozze/anteprime.json`, rigenera l'indice anteprima e ripubblicalo (https://claude.ai/artifact/Em128WR2K4WTAG5xemq4cn).
- Aggiungi eventuali regole nuove a `bozze/REGOLE_APPRESE.md`.
- `git add -A && git commit` (messaggio chiaro) e `git push -u origin claude/youthful-gates-kalan7`.

**6. Avvisa Matteo**
Notifica push breve: quali 2 lezioni sono pronte, quante ne restano in coda, eventuali problemi.

## Stato
- La coda si ricalcola da `albero.txt` e dalle cartelle `blog/`: non serve un file di stato a parte.
- `python3 bozze/strumenti/prossime.py` mostra anche quante lezioni restano.
- Per mettere in pausa o cambiare il ritmo: dirlo a Claude nella sessione (la programmazione si ferma o si modifica dall'elenco delle attività programmate).

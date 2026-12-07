# Prompt per la sessione: capitolo "Numeri naturali e interi" (1ª superiore)

Sei Claude Code e lavori sul repo `ripetizionimatteocasadei-create/orbit_sito` per il blog di ORBIT | RIPETIZIONI (orbitripetizioni.it, Matteo Casadei). Il tuo compito: costruire le lezioni del capitolo **"Numeri naturali e interi"** (1ª superiore) in blocchi da 2, con la stessa procedura delle costruzioni programmate.

## Regole non negoziabili
1. **Mai push o deploy su Netlify.** Pusha solo su `claude/youthful-gates-kalan7` (mai `main`, mai altri branch). Nessun merge, nessuna pubblicazione, nessuna pull request.
2. Nessuna risorsa da server esterni (font, CDN, embed, tracciamento). Nessun dato personale o segreto nei file.
3. Ogni numero nei testi viene dal codice (sympy), mai calcolato a mente.
4. Non scrivere mai "liceo scientifico": si dice "1ª superiore" ecc.
5. Se una lezione non torna dopo un tentativo ragionevole, saltala, scrivi il motivo in `bozze/coda_problemi.md` e passa alla successiva.
6. Massimo 2 lezioni per sessione/blocco. Poi fermati e avvisa Matteo, che rivede prima del blocco successivo.

## Lezioni del capitolo (in ordine, da `bozze/indice/albero.txt`)
- Blocco 1: 1) Operazioni con i numeri naturali e interi e le loro proprietà; 2) Potenze e proprietà delle potenze
- Blocco 2: 3) Multipli e divisori, MCD e mcm; 4) Criteri di divisibilità
- Blocco 3: 5) Scomposizione in fattori primi; 6) Espressioni con i numeri interi: come si risolvono

Fai solo il blocco che ti indica Matteo (se non lo dice: il primo non ancora fatto). Gli slug sono in `bozze/indice/mappa_url.csv`.

## Come lavorare
1. `git fetch origin claude/youthful-gates-kalan7 && git checkout claude/youthful-gates-kalan7 && git pull`, poi `bash bozze/strumenti/setup.sh`. Per i test nel browser: `python3 -m http.server 8765` nella radice del repo, in background.
2. **Leggi per primo, tutto**: `bozze/COSTRUZIONE_AUTOMATICA.md` (procedura completa, passi 1-6: seguila alla lettera), `bozze/REGOLE_APPRESE.md` (regole di scrittura vincolanti), `bozze/brand/BRAND.md`, `bozze/CONOSCENZE_BLOG_ORBIT.md` (Metodo ORBIT). Poi un post modello: `bozze/disequazioni-secondo-grado/` (`meta.json`, `calcoli.py`, `sorgente.html`).
3. Strumenti già pronti (non riscriverli): `bozze/strumenti/comuni.py` (helper sympy), `costruisci_generico.py <cartella>`, `controlli_post.py <cartella>`, `og.py`, `anteprima_artifact.py`, `indice.py`, `verifica_esercizi.py`; `assets/js/esercizi.js` (generatori "Prova tu" sempre diversi); widget `equazione2.js`, `disequazione2.js`, `moto.js` (riusali solo se il tema coincide).
4. Per ogni lezione: cartella `bozze/<nome>/` con `meta.json`, `calcoli.py`, `sorgente.html`. Struttura: risposta breve, aggancio con una domanda aperta, "Cosa hai notato?", formalizzazione, esempio svolto a passi numerati con stima e controllo, "Prova tu" con 3 esercizi e aiuti a scalini, errori comuni, problema nuovo, "In breve", "Se ti blocchi", FAQ, **un solo** invito finale a ORBIT (discreto). 1.200-1.900 parole.
5. **Almeno un elemento interattivo che serve davvero** (idee: potenze → esploratore delle proprietà con base/esponenti a scelta; MCD/mcm → calcolo a passi con scomposizione; divisibilità → controllo cifra per cifra di un numero scelto; fattori primi → albero di scomposizione; espressioni → ordine delle operazioni passo per passo). JavaScript puro, funzione pura + parte grafica, verificata con sympy in uno script `verifica_*.py`.
6. "Prova tu" sempre diversi: 3 generatori per lezione in `assets/js/esercizi.js` (numeri puliti, testo e soluzione coerenti), `data-es` sulle card, `"esercizi.js"` in `meta.json` → `scripts`, estendi `verifica_esercizi.py` (deve dare 0 errori).
7. Controlli: `controlli_post.py` e gli script `verifica_*.py` devono passare; prova in Playwright su 320 px, iPhone 13 e desktop (no scroll laterale, no errori JS, no richieste esterne).
8. Aggiorna `albero.txt` (`~`), `APPROVATI.md` ("In revisione"), `python3 bozze/strumenti/indice.py --scrivi-blog --tutte`, pubblica l'anteprima come Artifact privato e aggiorna `bozze/anteprime.json` e l'indice anteprima (https://claude.ai/artifact/Em128WR2K4WTAG5xemq4cn). Nuove regole imparate → `REGOLE_APPRESE.md`. Commit e push solo su `claude/youthful-gates-kalan7`.
9. Finito il blocco: riassunto breve a Matteo (link alle anteprime, cosa verificare, eventuali dubbi) e **fermati**.

## Attenzione
Esiste un'attività programmata giornaliera che costruisce 2 lezioni dalla coda con `prossime.py`. Se quella parte mentre lavori sullo stesso capitolo, le lezioni si duplicano: Matteo la mette in pausa prima, oppure usa questo prompt solo finché il capitolo non è finito.

# Da fare (idee approvate, non ancora costruite)

## Sezione "Esercizi" (test automatici)
Stato: progettata, prototipo non iniziato. Niente push su Netlify.
- Netlify basta (statico): niente Railway, niente AI, niente account.
- Generatori già pronti in `assets/js/esercizi.js` (12 tipi, verificati con sympy): numeri casuali, correzione nel browser.
- Pagina `/esercizi/` con lo stesso albero dell'indice (materia → anno → argomento), "Fai un test" per argomento.
- Test da 10 esercizi: scelta multipla, valore numerico, vero/falso; aiuto a scalini; punteggio finale; "rifai con numeri nuovi".
- Errori → link alla lezione del blog; ogni lezione ha "Allenati su questo argomento".
- Progressi solo in `localStorage` (nessun dato personale, niente GDPR).
- Risposte numeriche: accettare forme equivalenti (1/2 = 0,5 = 2/4), con tolleranza → piccolo parser lato browser. (DA CONFERMARE con Matteo)
- Account/classifiche/tracciamento studenti: rimandato; se servirà, servizio gestito (tipo Supabase) con informativa e consenso genitori.
- Per ogni nuova lezione: 3-5 generatori + verifica sympy.

## Capitolo "Numeri naturali e interi" (1ª superiore, 6 lezioni)
Stato: da costruire (vedi `bozze/indice/albero.txt`).
1. Operazioni con i numeri naturali e interi e le loro proprietà
2. Potenze e proprietà delle potenze
3. Multipli e divisori, MCD e mcm
4. Criteri di divisibilità
5. Scomposizione in fattori primi
6. Espressioni con i numeri interi: come si risolvono
Piano: 2 lezioni per sessione/turno, revisione di Matteo tra un blocco e l'altro.

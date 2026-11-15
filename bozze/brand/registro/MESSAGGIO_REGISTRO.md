# Messaggio da incollare nella sessione del registro

Per la parte del registro che vedono i **clienti** (prenotazione delle lezioni) voglio lo stesso aspetto di orbitripetizioni.it. La parte riservata a me puoi lasciarla com'è. Il back-end e la struttura sono già a buon punto: non riscriverli, adatta solo lo strato grafico.

In questa cartella (kit già scaricato in locale) trovi:
- `BRAND_REGISTRO.md`: colori, font, forme, gradienti, accessibilità e regole di privacy (vincolante);
- `assets/css/brand-registro.css` + `assets/css/fonts.css` + `assets/fonts/`: variabili e componenti già pronti (card, pulsanti, campi, avvisi, indicatore dei passi, calendario, orari, riepilogo, stati, tabelle);
- `esempio-prenotazione.html`: la resa corretta, da aprire con `python3 -m http.server 8000` (poi `http://localhost:8000/esempio-prenotazione.html`);
- `assets/img/`: logo e favicon.

Cosa fare: applica ai componenti clienti (e solo a quelli) le classi e le variabili del kit; sostituisci i font e i colori attuali con quelli di marca. Non inventare tinte, font o ombre nuove.

Regole non negoziabili:
1. **Niente risorse da server esterni** (font, CDN, icone online, embed, tracciamento, reCAPTCHA): tutto resta nel progetto. Se un servizio di terzi sembra necessario, scegli la soluzione senza terzi e segnalamelo.
2. **Nessun dato personale o segreto** nei file di esempio o nei log; nessuna chiave nel codice.
3. **Mobile-first**: bersagli ≥ 44px, calendario e orari usabili col pollice, focus visibile, errori vicino al campo, mai solo il colore a indicare lo stato.
4. Nessun deploy o push su Netlify; lavora in locale.

Prima di consegnare: scheda Rete del browser con **tutte le richieste verso il dominio dell'app**, screenshot desktop e telefono delle schermate clienti, e un breve elenco di cosa hai cambiato. Dove manca un'informazione scegli il default più prudente e scrivilo in `DECISIONI.md`.

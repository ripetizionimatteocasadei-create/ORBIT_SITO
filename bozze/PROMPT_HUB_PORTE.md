# Prompt per la sessione locale: Hub ORBIT + skill globale "hub-orbit"

Sei Claude Code in locale sul PC Windows di Matteo (PowerShell, Python 3.13, Tailscale installato). Costruisci da solo, testa e installa tutto: Matteo non deve fare nulla a mano, a parte approvare eventuali permessi di Windows. Fai prima il lavoro in questa sessione, poi riassumi.

## Cosa vuole Matteo
Quando in una sessione Claude dice "mettilo su Hub ORBIT" (o "mettilo su hub orbit come <nome>", "metti questo progetto su hub orbit"), la sessione:
1. capisce che tipo di progetto è (sito statico, Node, Python, ecc.) e come avviarlo,
2. sceglie una porta libera, avvia il server in background (resta acceso anche chiudendo la sessione),
3. lo registra nell'Hub con una descrizione chiara,
4. gli dà il link Tailscale.
Poi Matteo apre l'Hub da telefono o PC, vede l'elenco con le descrizioni e tocca il link giusto, senza chiedersi "cos'era la porta 8765?".

## Componenti
1. **Hub** (mini web app, Python con sola libreria standard, nessuna dipendenza esterna). Cartella fuori da qualsiasi repo: `%USERPROFILE%\hub-orbit\`. Dati in un JSON (`registro.json`): nome, descrizione, cartella, comando di avvio, porta, sessione/data di creazione, ultimo avvio, stato. Pagina web con elenco (acceso/spento, controllato davvero sulla porta), link, storico, pulsanti Apri / Avvia di nuovo / Ferma / Dimentica. Le porte spente si possono riusare.
2. **Comando `porta`** (script nella stessa cartella, richiamabile da PowerShell): `add`, `lista`, `ferma`, `riavvia`, `libera`. Le porte vengono da un intervallo riservato (8700-8799); evita quelle già occupate o escluse da Windows (errore WinError 10013) controllandole davvero.
3. **Avvio automatico**: l'Hub parte da solo all'accesso a Windows (Utilità di pianificazione o cartella Esecuzione automatica, senza richiedere admin se possibile) e si riavvia se cade.
4. **Skill globale** in `%USERPROFILE%\.claude\skills\hub-orbit\SKILL.md`, valida per tutte le sessioni locali. Deve spiegare come riconoscere le richieste ("mettilo su hub orbit", "metti X su hub orbit", "cosa c'è su hub orbit", "spegni X", "riaccendi X"). Il verbo "attiva" NON deve essere il comando: Matteo lo usa spesso in altri contesti, quali comandi usare, di riusare una voce esistente dello stesso progetto invece di crearne una nuova, di scrivere una descrizione utile in italiano (cosa è, di che progetto, a cosa serve) e di comunicare a Matteo il link finale.
5. **Raggiungibilità da telefono/PC via Tailscale**: è la parte critica. Oggi un `python -m http.server` non è raggiungibile dal telefono (probabile blocco del firewall di Windows sulla rete Tailscale; la regola di prova è già stata rimossa). Verifica come funziona sul PC di Matteo e scegli la soluzione più sicura. Preferisci `tailscale serve` (inoltra a 127.0.0.1, di solito evita il firewall). **Mai `tailscale funnel`** (aprirebbe a internet): tutto deve restare solo nella tailnet di Matteo. Se serve cambiare impostazioni di Windows/firewall o installare qualcosa, spiega cosa e perché e chiedi conferma prima.

## Grafica
Usa la grafica di ORBIT (tema scuro, arancio e ciano, font Space Grotesk / Inter / IBM Plex Mono). Il repo del blog (`orbit_blog`, branch `claude/youthful-gates-kalan7`) ha tutto: `assets/css/v2.css`, `bozze/brand/BRAND.md` (colori e componenti), `assets/fonts/` e `assets/css/fonts.css`. **Copia** nell'Hub i file che servono (font compresi): la pagina non deve fare nessuna richiesta esterna (niente Google Fonts, CDN, icone online). Deve essere bella e leggibile da telefono (touch target 44 px, nessuno scroll laterale a 320 px) e da PC.

## Regole
- Niente push o deploy di niente. L'Hub non va in nessun repo GitHub e non contiene segreti.
- Nessun dato personale nelle descrizioni; il registro resta solo sul PC.
- Non toccare i progetti di Matteo oltre a quanto serve per avviarli.
- Se qualcosa richiede un permesso di Windows, chiedi a Matteo.

## Test (obbligatori, riporta l'esito di ciascuno)
1. Avvia l'Hub, apri la pagina sul PC: stile ORBIT corretto, nessuna richiesta esterna (controlla la scheda Rete con Playwright).
2. `porta add` di un server di prova: compare nell'elenco con descrizione e stato "acceso"; fermalo: passa a "spento"; riavvialo dal pulsante.
3. Simula "mettilo su hub orbit" sulla cartella del blog (`orbit_blog`): avvia il sito statico su una porta libera, registrato con descrizione.
4. **Prova vera dal telefono** (stessa tailnet): Matteo apre l'indirizzo dell'Hub e poi il link di un progetto. Guidalo passo per passo e non dichiarare finito finché non funziona davvero. Se non funziona, diagnostica (firewall, `tailscale status`, MagicDNS) e proponi la correzione.
5. Riavvia il PC (o simula il riavvio): l'Hub riparte da solo.
6. In una sessione nuova, la skill `hub-orbit` viene riconosciuta e funziona.

## Consegna
Riassunto breve: dove sta tutto, l'indirizzo dell'Hub (Tailscale), come si usa la skill, cosa è stato testato e cosa no. Aggiungi le istruzioni d'uso anche in un `LEGGIMI.md` nella cartella dell'Hub.

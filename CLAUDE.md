# Blog ORBIT | RIPETIZIONI — istruzioni per Claude

## Graphify: interroga il grafo PRIMA di leggere i file

Il progetto ha un grafo della conoscenza in `graphify-out/` (solo locale, non versionato).
Prima di aprire file per capire come funziona qualcosa, interroga il grafo:

```
python bozze/strumenti/graphify_locale.py query "domanda"        # contesto ampio
python bozze/strumenti/graphify_locale.py explain "nome_nodo"    # un nodo e i suoi vicini
python bozze/strumenti/graphify_locale.py path "A" "B"           # collegamento tra due nodi
python bozze/strumenti/graphify_locale.py affected "funzione"    # cosa si rompe se cambio X
```

Poi leggi solo i file che il grafo indica. `graphify-out/GRAPH_REPORT.md` dà la mappa generale.

Regole:
- **Solo locale.** Usa sempre `bozze/strumenti/graphify_locale.py`, mai `graphify` diretto: il wrapper
  toglie dall'ambiente ogni chiave API (sul PC c'è `DEEPSEEK_API_KEY`, che graphify userebbe in automatico
  per mandare testi a DeepSeek). Mai `graphify extract` senza `--code-only`, mai `graphify label`,
  mai `graphify add <url>`, mai estrazione semantica (né Gemini né altri backend né subagenti).
- Il grafo copre il **codice** di `assets/`, `blog/`, `bozze/` (incl. `bozze/strumenti/`): .py, .js, .mjs, .sh, .json.
  Markdown e HTML (bozze, lezioni, regole) non sono nel grafo: per quelli leggi/cerca i file come sempre.
  Cosa entra lo decide `.graphifyignore`.
- **Si aggiorna da solo**: un watcher parte all'accesso a Windows
  (`%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\graphify-orbit-blog.vbs`) e ricostruisce il grafo
  pochi secondi dopo ogni modifica al codice. Log in `graphify-out/watch.log`.
  Se il watcher non gira: `python bozze/strumenti/graphify_locale.py watch` (o `update` per un giro singolo,
  `build` per ricostruire da zero).
- `graphify-out/` è in `.gitignore`: non va mai su GitHub.

"""Graphify in modalità SOLO LOCALE per il blog Orbit.

Lancia graphify con un ambiente ripulito da ogni chiave API / endpoint LLM,
così non può mai inviare codice o testi a servizi esterni (DeepSeek, Gemini,
Anthropic, OpenAI...). Usa solo l'estrazione AST locale (--code-only) e le
etichette delle comunità calcolate in locale (nome del nodo "hub").

Uso (dalla radice del repo):
    python bozze/strumenti/graphify_locale.py build    # ricostruisce graphify-out/ da zero
    python bozze/strumenti/graphify_locale.py update   # aggiornamento incrementale
    python bozze/strumenti/graphify_locale.py watch    # watcher: aggiorna a ogni modifica
    python bozze/strumenti/graphify_locale.py query "domanda"

Il watcher parte da solo all'accesso a Windows (vedi CLAUDE.md, sezione Graphify).
Quali cartelle entrano nel grafo lo decide .graphifyignore.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]

# Variabili che potrebbero far scegliere a graphify un backend LLM remoto.
_SOSPETTE = re.compile(
    r"(_API_KEY|_API_TOKEN|_BASE_URL|_ENDPOINT)$|^(AWS_|AZURE_|GOOGLE_|GEMINI_|OLLAMA_|"
    r"ANTHROPIC_|OPENAI_|DEEPSEEK_|MOONSHOT_|KIMI_|GRAPHIFY_GEMINI)",
    re.IGNORECASE,
)


def ambiente_pulito() -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if not _SOSPETTE.search(k)}
    env["PYTHONHASHSEED"] = "0"          # cluster riproducibili
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def eseguibile() -> str:
    exe = shutil.which("graphify")
    if exe:
        return exe
    cand = Path.home() / ".local" / "bin" / ("graphify.exe" if os.name == "nt" else "graphify")
    if cand.exists():
        return str(cand)
    sys.exit("graphify non trovato: installalo con  uv tool install graphifyy")


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, resto = argv[0], argv[1:]
    if cmd == "build":
        rc = subprocess.call([eseguibile(), "extract", ".", "--code-only", "--force", *resto],
                             cwd=RADICE, env=ambiente_pulito())
        if rc:
            return rc
        # report + nomi delle comunità (senza chiavi: nomi dal nodo hub, nessuna rete)
        args, resto = ["cluster-only", "."], []
    elif cmd == "update":
        args = ["update", "."]
    elif cmd == "watch":
        # Avviato all'accesso a Windows (pythonw, senza finestra): output in graphify-out/watch.log
        log_path = RADICE / "graphify-out" / "watch.log"
        log_path.parent.mkdir(exist_ok=True)
        flags = 0x08000000 if os.name == "nt" else 0   # CREATE_NO_WINDOW
        with open(log_path, "a", encoding="utf-8") as log:
            return subprocess.call([eseguibile(), "watch", ".", *resto], cwd=RADICE,
                                   env=ambiente_pulito(), stdout=log, stderr=subprocess.STDOUT,
                                   stdin=subprocess.DEVNULL, creationflags=flags)
    elif cmd in ("query", "path", "explain", "affected", "god-nodes"):
        args = [cmd]
    else:
        sys.exit(f"comando non previsto: {cmd} (build|update|watch|query|path|explain|affected|god-nodes)")
    return subprocess.call([eseguibile(), *args, *resto], cwd=RADICE, env=ambiente_pulito())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

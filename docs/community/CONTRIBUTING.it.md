<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per aver dato un'occhiata. Questo è un repository di ricerca i cui numeri pubblicati sono sigillati, quindi alcune regole differiscono da quelle di un progetto comune.

## Preparazione

```bash
pip install -r requirements.lock   # Python 3.12 only: the sealed run depends on numpy 2.5.4 and scipy 1.18.1
pip install ruff interrogate   # only for the lint step of the gate
```

## Controlli obbligatori

Ogni modifica deve superare tutti i seguenti controlli (gli stessi eseguiti dalla CI):

```bash
python scripts/verify_chain.py && \
python run_all.py && \
ruff format --check . && ruff check . && \
interrogate .
```

## Regole

1. **Ogni numero pubblicato è verificato da un test.** Se un numero cambia, cambia il test e spiega il motivo nella pull request. Una funzionalità nuova (uno script, una fase, una figura) arriva con un test in `tests/`, aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.
2. **Non modificare mai un file congelato.** Congelati: `data/PREREGISTRATION.md`, `data/congelado/`, `data/origem/`, `data/mandatos.csv`, `data/mascara_indice.csv`, `data/parametros.json`, `output/`, `docs/paper/`, `runs/`, `requirements.lock`, `code/`, `scripts/`, `tests/`, `stata/`, `run_all.py`, `configs/stages.json`. Pubblica ogni correzione in un'errata corrige datata o in una nuova versione, senza modificare l'originale.
3. **Controlla il sigillo prima e dopo la tua modifica** con `python scripts/verify_chain.py` (il codice di uscita è il numero di discrepanze; deve restare 0). File sotto il sigillo: 70, registrati in `runs/20261107T213017Z/manifest.json`. Sotto il sigillo: `data/PREREGISTRATION.md`, `data/congelado/`, `data/origem/`, `data/mandatos.csv`, `data/mascara_indice.csv`, `data/parametros.json`, `docs/paper/`, `requirements.lock`, `code/`, `scripts/`, `tests/`, `stata/`, `run_all.py`, `configs/stages.json`. Congelati solo da questa regola, quindi una modifica lì non farebbe fallire il controllo: `output/` (file sigillati: 5 su 29), `runs/` (file sigillati: 0 su 2); `.github/` e i file della comunità ne restano fuori; se un file sigillato deve cambiare, dillo nella pull request, perché richiede un nuovo sigillo e una nuova versione.
4. **Nessun dato privato.** Nessun percorso personale, token o indirizzo e-mail privato; l'unica eccezione sono i metadati pubblici dell'autore.

## Contributi graditi

Un comando della documentazione che fallisce; un controllo di integrità che fallisce su una copia non modificata; un numero pubblicato che non corrisponde al suo output; un problema di dipendenze; un disaccordo scientifico o editoriale, come issue pubblica.

## Pull request

Descrivi in poche righe che cosa è cambiato e perché. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza Apache-2.0 per il codice e CC-BY-4.0 per testo e dati, come indicato in `NOTICE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).

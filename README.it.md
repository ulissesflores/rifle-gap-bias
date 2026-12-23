<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-it-light.svg">
  <img src="assets/brand/banner-it-dark.svg" width="100%" alt="Dati mancanti al cambio di sindaco fanno dire al test che il sindaco conta: l'89,4% delle basi simulate rifiuta un'ipotesi nulla vera al livello del 5%, con correlazione seriale di 0,217, nel panel di 5.468 comuni">
</picture>

# Il sindaco migliora la città oltre il caso? Un dato mancante al cambio di sindaco fa dire sì al test

**In dati simulati in cui nessun sindaco conta, un periodo mancante accanto a un cambio di sindaco in ogni comune di un
panel ampio fa sì che il test di inferenza per randomizzazione per gli effetti del leader (RIFLE) di Berry e Fowler rifiuti
molto più del 5% nominale, con correlazione seriale e con le impostazioni predefinite del pacchetto.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24044367.svg)](https://doi.org/10.5281/zenodo.24044367)
![License: Apache-2.0 (code)](https://img.shields.io/badge/code-Apache--2.0-blue)
![License: CC BY 4.0 (text and figures)](https://img.shields.io/badge/text%20%26%20figures-CC%20BY%204.0-lightgrey)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-green)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18553/badge)](https://www.bestpractices.dev/projects/18553)

</div>

> [!IMPORTANT]
> **Risultato.** In dati simulati senza effetto del sindaco e con correlazione seriale di 0,217, il test al 5% ha
> rifiutato l'ipotesi nulla vera nell'**89,4%** delle basi quando a ogni comune mancava un periodo accanto a un cambio di
> sindaco, nel panel di 5.468 comuni brasiliani. Con esito simulato e lo schema di dati mancanti di un indice reale, nei 1.854 comuni
> con una lacuna all'interno della serie, ha rifiutato nel **34,8%**. L'opzione `nostitch`, del pacchetto stesso, ha
> portato entrambi i casi sotto il 5%. Tutto è stato misurato in una traduzione del pacchetto in Python, non ancora
> confrontata con quello ufficiale in Stata.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-it-light.svg">
  <img src="assets/brand/cards-it-dark.svg" width="100%" alt="Quota di basi simulate che rifiutano un'ipotesi nulla vera al livello del 5%, con correlazione seriale di 0,217 e la lacuna accanto a un cambio di sindaco: 6,8% con 50 comuni, 35,2% con 1.000, 89,4% con 5.468; con l'opzione nostitch, 1,2%">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/verify-light.gif">
  <img src="assets/demo/verify-dark.gif" width="100%" alt="Terminale: scripts/verify_chain.py stampa CHAIN INTACT con la testa della catena e poi 447 basi su 500 rifiutano un'ipotesi nulla vera (89,4%)">
</picture></p>
<p align="center"><sub>Registrazione del terminale: la catena di hash viene verificata offline e il numero principale è letto dal file dei risultati sigillato (<code>assets/demo/verify-*.tape</code>, registrato con vhs; il testo del terminale è in inglese).</sub></p>

## L'articolo

| Lingua | PDF | DOCX |
|---|---|---|
| Portoghese (Brasile), originale | [`paper-final.pdf`](docs/paper/paper-final.pdf) | [`paper-final.docx`](docs/paper/paper-final.docx) |
| Inglese, traduzione | [`paper-final-en.pdf`](docs/paper/paper-final-en.pdf) | [`paper-final-en.docx`](docs/paper/paper-final-en.docx) |
| Spagnolo, traduzione | [`paper-final-es.pdf`](docs/paper/paper-final-es.pdf) | [`paper-final-es.docx`](docs/paper/paper-final-es.docx) |
| Italiano, traduzione | [`paper-final-it.pdf`](docs/paper/paper-final-it.pdf) | [`paper-final-it.docx`](docs/paper/paper-final-it.docx) |

Ogni edizione ha le proprie figure e la Tabella 1 nella propria lingua. I lettori di ebraico possono fare riferimento all'edizione inglese.

## Che cosa apporta questo lavoro

1. **La dimensione del problema** sulla struttura reale dei mandati di un panel ampio, in una traduzione del percorso
   predefinito del codice ufficiale: con la lacuna accanto a un cambio di sindaco, dal 6,8% con 50 comuni (intervallo al 95% da 4,75 a 9,37, che include
   il 5%) all'89,4% con 5.468.
2. **Gli esempi di inversione di segno**: la stessa lacuna breve favorisce l'adattamento reale quando separa leader
   diversi che non ritornano, e può spingere il test verso il lato conservativo all'interno di un mandato o quando il
   leader ritorna (Sezione 3.2, con enumerazione esatta).
3. **Come decidere quando usare `nostitch`**, che gli autori del pacchetto già forniscono: misurare l'ampiezza del test
   sotto l'ipotesi nulla con la struttura reale di mandati e lacune. La posizione della lacuna e l'autocorrelazione residua
   aiutano a sospettare il problema, ma da sole non bastano.

## In sintesi

| Voce | Valore |
|---|---|
| Test studiato | RIFLE (Berry & Fowler, 2021), pacchetto Stata `rifle` (SSC S458461), percorso predefinito |
| Struttura | mandati reali di 5.468 comuni, dieci mezzi mandati dal 2005 al 2024 (su 5.568: quelli con un sindaco in tutti i dieci periodi e almeno due sindaci) |
| Esito | sintetico: AR(1) gaussiano, ρ = 0,217 (calibrato sull'indice dello studio di origine; l'autocorrelazione misurata nell'indice era 0,084, prima della correzione del bias) |
| Livello nominale | 5%: un test della dimensione giusta rifiuta un'ipotesi nulla vera nel 5% delle basi |
| Celle | 500 basi e 1.000 permutazioni ciascuna; intervalli esatti di Clopper-Pearson |

## Avvio rapido

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.lock
.venv/bin/python run_all.py              # light path: minutes
.venv/bin/python run_all.py --completo   # re-runs the simulations: hours of CPU
```

Output atteso del percorso leggero (il `chain_head` è quello dell'esecuzione sigillata in `runs/`):

```text
[PASS] CHAIN INTACT — chain_head <hex> (<run_id>)
... passed
[OK] .../output/results.json (21 fontes conferidas)
[PASS] figuras, tabelas, numeros ancorados e locales — tudo bate
[PASS] replicação concluída; cadeia íntegra
```

## Risultati

| Cella (traduzione in Python, non confrontata con Stata) | 50 comuni | 1.000 | 5.468 |
|---|---|---|---|
| Lacuna accanto a un cambio di sindaco, cucita | 6,8% | 35,2% | 89,4% |
| Lacuna nel periodo 9, cucita | 8,2% | 26,2% | 76,6% |
| Lacuna interna casuale, cucita | 7,8% | 14,4% | 34,6% |
| Lacuna accanto a un cambio di sindaco, `nostitch` | — | — | 1,2% |
| Lacuna nel periodo 9, `nostitch` | — | 4,6% | 1,6% |
| Lacuna casuale, due o più sindaci per blocco, `nostitch` | — | 6,2% (869 comuni) | — |
| Nessuna lacuna | — | 2,2% | 0,2% |

Tutte le celle qui sopra hanno correlazione seriale di 0,217. Senza di essa, la lacuna nel periodo 9 dà il 6,4% con
1.000 comuni (intervallo al 95% da 4,42 a 8,92), compatibile con il 5%. Con lo schema di dati mancanti dell'indice dello
studio di origine, nei 1.854 comuni con una lacuna interna, l'unione dà il 34,8% e `nostitch` il 3,6%. Nel panel
completo `nostitch` è conservativo: rifiuta meno del 5%, anche se più dello 0,2% senza lacune.

![Figura 2](output/figures/fig2_escala.it.png)

La Tabella 1 completa, con il numero effettivo di comuni e di osservazioni in ogni cella, si trova in
[`output/tables/tab1_celulas.it.md`](output/tables/tab1_celulas.it.md).

## Che cosa si afferma e che cosa no

| Si afferma | Non si afferma |
|---|---|
| L'unione predefinita gonfia l'ampiezza del test quando la lacuna separa sindaci diversi, in presenza di correlazione seriale, e più nei panel ampi esaminati | Che un qualsiasi risultato pubblicato da Berry e Fowler sia errato |
| `nostitch` elimina questa inflazione nelle celle testate, con potenza simile a quella del controllo dove è stata misurata | Che `nostitch` sia una garanzia universale, o che preservi la potenza in ogni posizione della lacuna |
| Questi tassi valgono per una traduzione in Python del percorso predefinito del pacchetto | Che il pacchetto ufficiale in Stata sia stato eseguito: lo script di confronto in `stata/` non è stato provato |
| Con l'unione predefinita, nei tre schemi di lacuna provati, il rifiuto è più alto con 1.000 che con 50 comuni, e ancora più alto con 5.468 | Che questa relazione sia isolata dalla composizione del panel |

**Congelato, non rieseguito qui:** il motore di simulazione dello studio di origine stesso, il vecchio pilota e
l'analisi dei dati reali (dipendono da dati con identificatori personali). Vedi [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integrità

`configs/stages.json` definisce una catena di Merkle a stadi (ambiente, preregistrazione, dati, catene di origine,
codice, output congelati, risultati, tabelle, articolo). `scripts/build_run.py` sigilla un'esecuzione in
`runs/<UTC>/manifest.json` con `checksums.sha256`; `python scripts/verify_chain.py` ricalcola tutto dal disco ed esce
con il numero di discrepanze (0 = integra).

## Lingua dei file

Il README principale (`README.md`), `REPRODUCIBILITY.md`, `docs/algorithm.md` e i metadati sono in inglese, con README
in altre quattro lingue. I commenti del codice, i nomi dei test, i messaggi degli script, la preregistrazione (un
documento datato), gli output congelati e le catene di hash di origine sono in portoghese e restano come sono stati
registrati: tradurli significherebbe riscrivere evidenze sigillate.

## Struttura delle cartelle

```text
code/            rifle.ado port, anonymized panel, Python-translation simulations, results assembly
data/            mandatos.csv (anonymized tenures), mascara_indice.csv, parametros.json,
                 PREREGISTRATION.md, numeros_publicados.json (every anchored number of the paper, per edition)
data/congelado/  21 outputs of the origin study with pinned sha256
data/origem/     hash chains of the origin study (pilot, analysis, preregistration)
docs/paper/      the paper in four editions (PDF and DOCX)
assets/         README pictures drawn by code (brand/) and terminal recordings (demo/); outside the seal
docs/            algorithm.md (formal specification of the test and the mechanism) and the log of the
                 full run (byte-for-byte equality)
locales/         figure and table labels in pt-BR, en, es and it
output/          results.json, figures (PNG and SVG) and Table 1, in four languages
runs/            the sealed run (manifest.json + checksums.sha256)
scripts/         figures, table, number verifier, provenance chain
stata/           rifle_celulas.do (comparison with the official package; untested)
tests/           tests that lock the published numbers
```

## Autore

**Carlos Ulisses Flores** — Codex Hash Research Laboratory, Codex Hash Ltda., Brasile

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue)](http://lattes.cnpq.br/6905246706890561)

[Pagina del progetto](https://ulissesflores.com/it/repositorios/rifle-gap-bias)

## Citazione

DOI di concetto (tutte le versioni, risolve sempre all'ultima): [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367). Ogni release ha inoltre
un proprio DOI di versione, elencato nel record di Zenodo. Vedere [`CITATION.cff`](CITATION.cff).

```bibtex
@software{flores_2026_rifle_gap_bias,
  author    = {Flores, Carlos Ulisses},
  title     = {Does a mayor improve a city beyond chance? Missing data at a change of mayor makes the test say yes: Replication package},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24044367},
  url       = {https://github.com/ulissesflores/rifle-gap-bias}
}
```

## Licenza

Codice sotto Apache-2.0; testo dell'articolo e figure sotto CC BY 4.0. Vedi [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

- Berry, C. R., & Fowler, A. (2021). Leadership or luck? Randomization inference for leader effects in politics,
  business, and sports. *Science Advances*, 7(4), eabe3404. https://doi.org/10.1126/sciadv.abe3404
- Berry, C. R., & Fowler, A. (2018). *RIFLE: Stata module to perform randomization inference for leader effects*
  (SSC S458461). https://ideas.repec.org/c/boc/bocode/s458461.html

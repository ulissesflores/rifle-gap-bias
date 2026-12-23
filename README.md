<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-light.svg">
  <img src="assets/brand/banner-dark.svg" width="100%" alt="Missing data at a change of mayor makes the test say the mayor matters: 89.4% of simulated datasets reject a true null at the 5% level, with serial correlation of 0.217, in the panel of 5,468 municipalities">
</picture>

# Does a mayor improve a city beyond chance? Missing data at a change of mayor makes the test say yes

**In simulated data where no mayor matters, one missing period next to a change of mayor in every municipality of a large
panel makes Berry and Fowler's randomization inference test for leader effects (RIFLE) reject far more often than its
nominal 5%, under serial correlation and with the package's default settings.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24044367.svg)](https://doi.org/10.5281/zenodo.24044367)
![License: Apache-2.0 (code)](https://img.shields.io/badge/code-Apache--2.0-blue)
![License: CC BY 4.0 (text and figures)](https://img.shields.io/badge/text%20%26%20figures-CC%20BY%204.0-lightgrey)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-green)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18553/badge)](https://www.bestpractices.dev/projects/18553)

</div>

> [!IMPORTANT]
> **Finding.** In simulated data with no mayor effect and serial correlation of 0.217, the 5% test rejected the true
> null in **89.4%** of the datasets when every municipality was missing one period next to a change of mayor, in the panel of 5,468
> Brazilian municipalities. With simulated outcomes and the missing-data pattern of a real index, in the 1,854
> municipalities with a gap inside the series, it rejected in **34.8%**. The package's own `nostitch` option brought both
> below 5%. All of this was measured in a Python translation of the package, not yet compared with the official Stata one.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-light.svg">
  <img src="assets/brand/cards-dark.svg" width="100%" alt="Share of simulated datasets that reject a true null at the 5% level, with serial correlation of 0.217 and the gap next to a change of mayor: 6.8% with 50 municipalities, 35.2% with 1,000, 89.4% with 5,468; with the nostitch option, 1.2%">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/verify-light.gif">
  <img src="assets/demo/verify-dark.gif" width="100%" alt="Terminal: scripts/verify_chain.py prints CHAIN INTACT with the chain head, then 447 of 500 datasets reject a true null (89.4%)">
</picture></p>
<p align="center"><sub>Terminal recording: the hash chain is verified offline, then the headline number is read from the sealed results file (<code>assets/demo/verify-*.tape</code>, recorded with vhs; the terminal text is in English).</sub></p>

## The paper

| Language | PDF | DOCX |
|---|---|---|
| Portuguese (Brazil), original | [`paper-final.pdf`](docs/paper/paper-final.pdf) | [`paper-final.docx`](docs/paper/paper-final.docx) |
| English, translation | [`paper-final-en.pdf`](docs/paper/paper-final-en.pdf) | [`paper-final-en.docx`](docs/paper/paper-final-en.docx) |
| Spanish, translation | [`paper-final-es.pdf`](docs/paper/paper-final-es.pdf) | [`paper-final-es.docx`](docs/paper/paper-final-es.docx) |
| Italian, translation | [`paper-final-it.pdf`](docs/paper/paper-final-it.pdf) | [`paper-final-it.docx`](docs/paper/paper-final-it.docx) |

Each edition has its figures and Table 1 in its own language. Hebrew readers are served by the English edition.

## What this work contributes

1. **The size of the problem** on the real tenure structure of a large panel, in a translation of the default path
   of the official code: with the gap next to a change of mayor, from 6.8% with 50 municipalities (95% interval 4.75 to 9.37, which includes 5%)
   to 89.4% with 5,468.
2. **The sign-change examples**: the same short gap favors the real fit when it separates different leaders who do
   not return, and can push the test to the conservative side inside a tenure or when the leader returns
   (Section 3.2, with exact enumeration).
3. **How to decide when to use `nostitch`**, which the package authors already provide: measure the test size under the null
   with the real structure of tenures and gaps. The position of the gap and the residual autocorrelation help to suspect a
   problem, but are not enough on their own.

## At a glance

| Item | Value |
|---|---|
| Test studied | RIFLE (Berry & Fowler, 2021), Stata package `rifle` (SSC S458461), default path |
| Structure | real tenures of 5,468 municipalities, ten half-terms from 2005 to 2024 (of 5,568: those with a mayor in all ten periods and at least two mayors) |
| Outcome | synthetic: Gaussian AR(1), ρ = 0.217 (calibrated on the origin study's index; the autocorrelation measured in the index was 0.084, before bias correction) |
| Nominal level | 5%: a test of the right size rejects a true null in 5% of the datasets |
| Cells | 500 datasets and 1,000 permutations each; exact Clopper-Pearson intervals |

## Quick start

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.lock
.venv/bin/python run_all.py              # light path: minutes
.venv/bin/python run_all.py --completo   # re-runs the simulations: hours of CPU
```

Expected output of the light path (the `chain_head` is the one of the sealed run in `runs/`):

```text
[PASS] CHAIN INTACT — chain_head <hex> (<run_id>)
... passed
[OK] .../output/results.json (21 fontes conferidas)
[PASS] figuras, tabelas, numeros ancorados e locales — tudo bate
[PASS] replicação concluída; cadeia íntegra
```

## Results

| Cell (Python translation, not compared with Stata) | 50 municipalities | 1,000 | 5,468 |
|---|---|---|---|
| Gap next to a change of mayor, stitched | 6.8% | 35.2% | 89.4% |
| Gap in period 9, stitched | 8.2% | 26.2% | 76.6% |
| Random interior gap, stitched | 7.8% | 14.4% | 34.6% |
| Gap next to a change of mayor, `nostitch` | — | — | 1.2% |
| Gap in period 9, `nostitch` | — | 4.6% | 1.6% |
| Random gap, two or more mayors per block, `nostitch` | — | 6.2% (869 municipalities) | — |
| No gap | — | 2.2% | 0.2% |

Every cell above has serial correlation of 0.217. Without it, the gap in period 9 gives 6.4% with 1,000 municipalities
(95% interval 4.42 to 8.92), compatible with 5%. With the missing-data pattern of the origin study's index, in the 1,854
municipalities with an interior gap, stitching gives 34.8% and `nostitch` 3.6%. In the full panel `nostitch` is
conservative: it rejects less than 5%, though more than the 0.2% with no gap.

![Figure 2](output/figures/fig2_escala.en.png)

The full Table 1, with the effective number of municipalities and observations in each cell, is in
[`output/tables/tab1_celulas.en.md`](output/tables/tab1_celulas.en.md).

## What is and isn't claimed

| Claimed | Not claimed |
|---|---|
| Default stitching inflates test size when the gap separates different mayors, under serial correlation, and more so in the large panels examined | That any published result by Berry and Fowler is wrong |
| `nostitch` removes this inflation in the cells tested, with power similar to the control where it was measured | That `nostitch` is a universal guarantee, or that it preserves power at every gap position |
| These rates hold for a Python translation of the package's default path | That the official Stata package was run: the comparison script in `stata/` is untested |
| With default stitching, in the three gap patterns tested, rejection is higher with 1,000 than with 50 municipalities, and higher still with 5,468 | That this relation is isolated from the composition of the panel |

**Frozen, not re-run here:** the origin study's own simulation engine, the old pilot and the analysis of the real
data (they depend on data with personal identifiers). See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integrity

`configs/stages.json` defines a staged Merkle chain (environment, preregistration, data, origin chains, code,
frozen outputs, results, tables, paper). `scripts/build_run.py` seals a run in `runs/<UTC>/manifest.json` with
`checksums.sha256`; `python scripts/verify_chain.py` recomputes everything from disk and exits with the number of
mismatches (0 = intact).

## Language of the files

This README, `REPRODUCIBILITY.md`, `docs/algorithm.md` and the metadata are in English, with READMEs in four more
languages. Code comments, test names, script messages, the preregistration (a dated document), the frozen outputs
and the origin hash chains are in Portuguese and stay as recorded: translating them would rewrite sealed evidence.

## Layout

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

## Author

**Carlos Ulisses Flores** — Codex Hash Research Laboratory, Codex Hash Ltda., Brazil

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue)](http://lattes.cnpq.br/6905246706890561)

[Project page](https://ulissesflores.com/en/repositorios/rifle-gap-bias)

## Citation

Concept DOI (all versions, always resolves to the latest): [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367). Each release also
has its own version DOI, listed on the Zenodo record. See [`CITATION.cff`](CITATION.cff).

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

## License

Code under Apache-2.0; paper text and figures under CC BY 4.0. See [`NOTICE`](NOTICE).

## Anchor references

- Berry, C. R., & Fowler, A. (2021). Leadership or luck? Randomization inference for leader effects in politics,
  business, and sports. *Science Advances*, 7(4), eabe3404. https://doi.org/10.1126/sciadv.abe3404
- Berry, C. R., & Fowler, A. (2018). *RIFLE: Stata module to perform randomization inference for leader effects*
  (SSC S458461). https://ideas.repec.org/c/boc/bocode/s458461.html

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-es-light.svg">
  <img src="assets/brand/banner-es-dark.svg" width="100%" alt="Datos faltantes en el cambio de alcalde hacen que la prueba diga que él importa: el 89,4% de las bases simuladas rechazan una nula verdadera al nivel del 5%, con correlación serial de 0,217, en el panel de 5.468 municipios">
</picture>

# ¿El alcalde mejora la ciudad más allá del azar? Un dato faltante en el cambio de alcalde hace que la prueba diga que sí

**En datos simulados en los que ningún alcalde importa, un período faltante junto a un cambio de alcalde en cada municipio
de un panel grande hace que la prueba de inferencia por aleatorización para efectos del líder (RIFLE) de Berry y Fowler
rechace mucho más que su 5% nominal, con correlación serial y con la configuración por defecto del paquete.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24044367.svg)](https://doi.org/10.5281/zenodo.24044367)
![License: Apache-2.0 (code)](https://img.shields.io/badge/code-Apache--2.0-blue)
![License: CC BY 4.0 (text and figures)](https://img.shields.io/badge/text%20%26%20figures-CC%20BY%204.0-lightgrey)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-green)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18553/badge)](https://www.bestpractices.dev/projects/18553)

</div>

> [!IMPORTANT]
> **Hallazgo.** En datos simulados sin efecto del alcalde y con correlación serial de 0,217, la prueba al 5% rechazó la
> hipótesis nula verdadera en el **89,4%** de las bases cuando a cada municipio le faltaba un período junto a un cambio de
> alcalde, en el panel de 5.468 municipios brasileños. Con un resultado simulado y el patrón de datos faltantes de un índice real, en
> los 1.854 municipios con una laguna dentro de la serie, rechazó en el **34,8%**. La opción `nostitch`, del propio
> paquete, llevó ambos casos a menos del 5%. Todo se midió en una traducción del paquete a Python, aún no comparada con
> el oficial en Stata.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-es-light.svg">
  <img src="assets/brand/cards-es-dark.svg" width="100%" alt="Proporción de bases simuladas que rechazan una nula verdadera al nivel del 5%, con correlación serial de 0,217 y la laguna junto a un cambio de alcalde: 6,8% con 50 municipios, 35,2% con 1.000, 89,4% con 5.468; con la opción nostitch, 1,2%">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/verify-light.gif">
  <img src="assets/demo/verify-dark.gif" width="100%" alt="Terminal: scripts/verify_chain.py imprime CHAIN INTACT con la cabeza de la cadena y luego 447 de 500 bases rechazan una nula verdadera (89,4%)">
</picture></p>
<p align="center"><sub>Grabación del terminal: la cadena de hashes se verifica sin conexión y el número principal se lee del archivo de resultados sellado (<code>assets/demo/verify-*.tape</code>, grabado con vhs; el texto del terminal está en inglés).</sub></p>

## El artículo

| Idioma | PDF | DOCX |
|---|---|---|
| Portugués (Brasil), original | [`paper-final.pdf`](docs/paper/paper-final.pdf) | [`paper-final.docx`](docs/paper/paper-final.docx) |
| Inglés, traducción | [`paper-final-en.pdf`](docs/paper/paper-final-en.pdf) | [`paper-final-en.docx`](docs/paper/paper-final-en.docx) |
| Español, traducción | [`paper-final-es.pdf`](docs/paper/paper-final-es.pdf) | [`paper-final-es.docx`](docs/paper/paper-final-es.docx) |
| Italiano, traducción | [`paper-final-it.pdf`](docs/paper/paper-final-it.pdf) | [`paper-final-it.docx`](docs/paper/paper-final-it.docx) |

Cada edición trae sus figuras y la Tabla 1 en su propio idioma. Los lectores de hebreo cuentan con la edición en inglés.

## Qué aporta este trabajo

1. **La magnitud del problema** en la estructura real de mandatos de un panel grande, en una traducción del camino
   por defecto del código oficial: con la laguna junto a un cambio de alcalde, del 6,8% con 50 municipios (intervalo del 95% de 4,75 a 9,37, que incluye
   el 5%) al 89,4% con 5.468.
2. **Los ejemplos de cambio de signo**: la misma laguna corta favorece el ajuste real cuando separa líderes distintos
   que no regresan, y puede empujar la prueba hacia el lado conservador dentro de un mandato o cuando el líder regresa
   (Sección 3.2, con enumeración exacta).
3. **Cómo decidir cuándo usar `nostitch`**, que los autores del paquete ya ofrecen: medir el tamaño de la prueba bajo la
   hipótesis nula con la estructura real de mandatos y lagunas. La posición de la laguna y la autocorrelación residual
   ayudan a sospechar el problema, pero no bastan por sí solas.

## De un vistazo

| Elemento | Valor |
|---|---|
| Prueba estudiada | RIFLE (Berry & Fowler, 2021), paquete de Stata `rifle` (SSC S458461), camino por defecto |
| Estructura | mandatos reales de 5.468 municipios, diez medios mandatos de 2005 a 2024 (de 5.568: los que tienen alcalde en los diez períodos y al menos dos alcaldes) |
| Variable de resultado | sintética: AR(1) gaussiano, ρ = 0,217 (calibrado en el índice del estudio de origen; la autocorrelación medida en el índice fue 0,084, antes de la corrección de sesgo) |
| Nivel nominal | 5%: una prueba del tamaño correcto rechaza una hipótesis nula verdadera en el 5% de las bases |
| Celdas | 500 bases y 1.000 permutaciones cada una; intervalos exactos de Clopper-Pearson |

## Inicio rápido

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.lock
.venv/bin/python run_all.py              # light path: minutes
.venv/bin/python run_all.py --completo   # re-runs the simulations: hours of CPU
```

Salida esperada del camino ligero (el `chain_head` es el de la ejecución sellada en `runs/`):

```text
[PASS] CHAIN INTACT — chain_head <hex> (<run_id>)
... passed
[OK] .../output/results.json (21 fontes conferidas)
[PASS] figuras, tabelas, numeros ancorados e locales — tudo bate
[PASS] replicação concluída; cadeia íntegra
```

## Resultados

| Celda (traducción a Python, no comparada con Stata) | 50 municipios | 1.000 | 5.468 |
|---|---|---|---|
| Laguna junto a un cambio de alcalde, cosida | 6,8% | 35,2% | 89,4% |
| Laguna en el período 9, cosida | 8,2% | 26,2% | 76,6% |
| Laguna interior aleatoria, cosida | 7,8% | 14,4% | 34,6% |
| Laguna junto a un cambio de alcalde, `nostitch` | — | — | 1,2% |
| Laguna en el período 9, `nostitch` | — | 4,6% | 1,6% |
| Laguna aleatoria, dos o más alcaldes por bloque, `nostitch` | — | 6,2% (869 municipios) | — |
| Sin laguna | — | 2,2% | 0,2% |

Todas las celdas de arriba tienen correlación serial de 0,217. Sin ella, la laguna en el período 9 da el 6,4% con 1.000
municipios (intervalo del 95% de 4,42 a 8,92), compatible con el 5%. Con el patrón de datos faltantes del índice del
estudio de origen, en los 1.854 municipios con laguna interior, la unión da el 34,8% y `nostitch`, el 3,6%. En el panel
completo, `nostitch` es conservador: rechaza menos del 5%, aunque más que el 0,2% sin laguna.

![Figura 2](output/figures/fig2_escala.es.png)

La Tabla 1 completa, con el número efectivo de municipios y de observaciones en cada celda, está en
[`output/tables/tab1_celulas.es.md`](output/tables/tab1_celulas.es.md).

## Qué se afirma y qué no

| Se afirma | No se afirma |
|---|---|
| La unión por defecto infla el tamaño de la prueba cuando la laguna separa alcaldes distintos, bajo correlación serial, y más en los paneles grandes examinados | Que algún resultado publicado de Berry y Fowler sea erróneo |
| `nostitch` elimina esta inflación en las celdas probadas, con una potencia similar a la del control donde se midió | Que `nostitch` sea una garantía universal, o que preserve la potencia en toda posición de la laguna |
| Estas tasas valen para una traducción a Python del camino por defecto del paquete | Que se ejecutó el paquete oficial en Stata: el guion de comparación en `stata/` no se ha probado |
| Con la unión por defecto, en los tres patrones de laguna probados, el rechazo es mayor con 1.000 que con 50 municipios, y aún mayor con 5.468 | Que esta relación esté aislada de la composición del panel |

**Congelado, no se vuelve a ejecutar aquí:** el propio motor de simulación del estudio de origen, el piloto antiguo y
el análisis de los datos reales (dependen de datos con identificadores personales). Véase [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integridad

`configs/stages.json` define una cadena de Merkle por etapas (entorno, prerregistro, datos, cadenas de origen, código,
salidas congeladas, resultados, tablas, artículo). `scripts/build_run.py` sella una ejecución en
`runs/<UTC>/manifest.json` con `checksums.sha256`; `python scripts/verify_chain.py` recalcula todo desde el disco y
termina con el número de discrepancias (0 = íntegra).

## Idioma de los archivos

El README principal (`README.md`), `REPRODUCIBILITY.md`, `docs/algorithm.md` y los metadatos están en inglés, con
READMEs en cuatro idiomas más. Los comentarios del código, los nombres de las pruebas, los mensajes de los scripts, el
prerregistro (un documento fechado), las salidas congeladas y las cadenas de hash de origen están en portugués y se
mantienen tal como se registraron: traducirlos reescribiría evidencia sellada.

## Estructura de carpetas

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

## Autor

**Carlos Ulisses Flores** — Codex Hash Research Laboratory, Codex Hash Ltda., Brasil

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue)](http://lattes.cnpq.br/6905246706890561)

[Página del proyecto](https://ulissesflores.com/es/repositorios/rifle-gap-bias)

## Cita

DOI de concepto (todas las versiones, siempre resuelve a la más reciente): [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367). Cada release tiene además
su propio DOI de versión, indicado en el registro de Zenodo. Véase [`CITATION.cff`](CITATION.cff).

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

## Licencia

Código bajo Apache-2.0; texto del artículo y figuras bajo CC BY 4.0. Véase [`NOTICE`](NOTICE).

## Referencias de anclaje

- Berry, C. R., & Fowler, A. (2021). Leadership or luck? Randomization inference for leader effects in politics,
  business, and sports. *Science Advances*, 7(4), eabe3404. https://doi.org/10.1126/sciadv.abe3404
- Berry, C. R., & Fowler, A. (2018). *RIFLE: Stata module to perform randomization inference for leader effects*
  (SSC S458461). https://ideas.repec.org/c/boc/bocode/s458461.html

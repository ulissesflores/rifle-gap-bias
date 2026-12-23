<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-pt-BR-light.svg">
  <img src="assets/brand/banner-pt-BR-dark.svg" width="100%" alt="Dado faltando na troca de prefeito faz o teste dizer que o prefeito importa: 89,4% das bases simuladas rejeitam uma hipótese nula verdadeira ao nível de 5%, com correlação serial de 0,217, no painel de 5.468 municípios">
</picture>

# O prefeito melhora a cidade além do acaso? Dado faltando na troca de prefeito faz o teste dizer que sim

**Em dados simulados em que nenhum prefeito importa, um período faltando junto a uma troca de prefeito em cada município de
um painel grande faz o teste de inferência por aleatorização para efeitos de líder (RIFLE) de Berry e Fowler rejeitar muito
mais do que os 5% nominais, com correlação serial e na configuração padrão do pacote.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24044367.svg)](https://doi.org/10.5281/zenodo.24044367)
![License: Apache-2.0 (code)](https://img.shields.io/badge/code-Apache--2.0-blue)
![License: CC BY 4.0 (text and figures)](https://img.shields.io/badge/text%20%26%20figures-CC%20BY%204.0-lightgrey)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-green)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18553/badge)](https://www.bestpractices.dev/projects/18553)

</div>

> [!IMPORTANT]
> **Achado.** Em dados simulados sem efeito de prefeito e com correlação serial de 0,217, o teste a 5% rejeitou a
> hipótese nula verdadeira em **89,4%** das bases quando faltava a cada município um período junto a uma troca de prefeito, no painel de
> 5.468 municípios brasileiros. Com desfecho simulado e o padrão de dados faltantes de um índice real, nos 1.854
> municípios com lacuna no interior da série, rejeitou em **34,8%**. A opção `nostitch`, do próprio pacote, levou os dois
> casos para menos de 5%. Tudo foi medido numa tradução do pacote para Python, ainda não comparada com o oficial em Stata.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-pt-BR-light.svg">
  <img src="assets/brand/cards-pt-BR-dark.svg" width="100%" alt="Parcela das bases simuladas que rejeitam uma hipótese nula verdadeira ao nível de 5%, com correlação serial de 0,217 e a lacuna junto a uma troca de prefeito: 6,8% com 50 municípios, 35,2% com 1.000, 89,4% com 5.468; com a opção nostitch, 1,2%">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/verify-light.gif">
  <img src="assets/demo/verify-dark.gif" width="100%" alt="Terminal: scripts/verify_chain.py imprime CHAIN INTACT com a cabeça da cadeia e depois 447 de 500 bases rejeitam uma hipótese nula verdadeira (89,4%)">
</picture></p>
<p align="center"><sub>Gravação do terminal: a cadeia de hashes é verificada offline e o número principal é lido do arquivo de resultados selado (<code>assets/demo/verify-*.tape</code>, gravado com vhs; o texto do terminal está em inglês).</sub></p>

## O artigo

| Idioma | PDF | DOCX |
|---|---|---|
| Português (Brasil), original | [`paper-final.pdf`](docs/paper/paper-final.pdf) | [`paper-final.docx`](docs/paper/paper-final.docx) |
| Inglês, tradução | [`paper-final-en.pdf`](docs/paper/paper-final-en.pdf) | [`paper-final-en.docx`](docs/paper/paper-final-en.docx) |
| Espanhol, tradução | [`paper-final-es.pdf`](docs/paper/paper-final-es.pdf) | [`paper-final-es.docx`](docs/paper/paper-final-es.docx) |
| Italiano, tradução | [`paper-final-it.pdf`](docs/paper/paper-final-it.pdf) | [`paper-final-it.docx`](docs/paper/paper-final-it.docx) |

Cada edição traz suas figuras e a Tabela 1 no próprio idioma. Leitores de hebraico são atendidos pela edição em inglês.

## O que este trabalho traz

1. **O tamanho do problema** na estrutura real de mandatos de um painel grande, numa tradução do caminho padrão
   do código oficial: com a lacuna junto a uma troca de prefeito, de 6,8% com 50 municípios (intervalo de 95% de 4,75 a 9,37, que inclui 5%)
   a 89,4% com 5.468.
2. **Os exemplos de troca de sinal**: a mesma lacuna curta favorece o ajuste real quando separa líderes diferentes que
   não voltam, e pode empurrar o teste para o lado conservador dentro de um mandato ou quando o líder volta
   (Seção 3.2, com enumeração exata).
3. **Como decidir quando usar `nostitch`**, que os autores do pacote já oferecem: medir o tamanho do teste sob o nulo com
   a estrutura real de mandatos e lacunas. A posição da lacuna e a autocorrelação residual ajudam a suspeitar do problema,
   mas não bastam sozinhas.

## Visão rápida

| Item | Valor |
|---|---|
| Teste estudado | RIFLE (Berry & Fowler, 2021), pacote Stata `rifle` (SSC S458461), caminho padrão |
| Estrutura | mandatos reais de 5.468 municípios, dez meios-mandatos de 2005 a 2024 (de 5.568: os que têm prefeito nos dez períodos e ao menos dois prefeitos) |
| Desfecho | sintético: AR(1) gaussiano, ρ = 0,217 (calibrado no índice do estudo de origem; a autocorrelação medida no índice foi 0,084, antes da correção de viés) |
| Nível nominal | 5%: um teste do tamanho certo rejeita uma hipótese nula verdadeira em 5% das bases |
| Células | 500 bases e 1.000 permutações cada; intervalos exatos de Clopper-Pearson |

## Início rápido

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.lock
.venv/bin/python run_all.py              # light path: minutes
.venv/bin/python run_all.py --completo   # re-runs the simulations: hours of CPU
```

Saída esperada do caminho leve (o `chain_head` é o da execução selada em `runs/`):

```text
[PASS] CHAIN INTACT — chain_head <hex> (<run_id>)
... passed
[OK] .../output/results.json (21 fontes conferidas)
[PASS] figuras, tabelas, numeros ancorados e locales — tudo bate
[PASS] replicação concluída; cadeia íntegra
```

## Resultados

| Célula (tradução para Python, não comparada com o Stata) | 50 municípios | 1.000 | 5.468 |
|---|---|---|---|
| Lacuna junto a uma troca de prefeito, unida | 6,8% | 35,2% | 89,4% |
| Lacuna no período 9, unida | 8,2% | 26,2% | 76,6% |
| Lacuna interior aleatória, unida | 7,8% | 14,4% | 34,6% |
| Lacuna junto a uma troca de prefeito, `nostitch` | — | — | 1,2% |
| Lacuna no período 9, `nostitch` | — | 4,6% | 1,6% |
| Lacuna sorteada, dois ou mais prefeitos por bloco, `nostitch` | — | 6,2% (869 municípios) | — |
| Sem lacuna | — | 2,2% | 0,2% |

Todas as células acima têm correlação serial de 0,217. Sem ela, a lacuna no período 9 dá 6,4% com 1.000 municípios
(intervalo de 95% de 4,42 a 8,92), compatível com 5%. Com o padrão de dados faltantes do índice do estudo de origem, nos
1.854 municípios com lacuna interior, a junção dá 34,8% e o `nostitch`, 3,6%. No painel completo, o `nostitch` é
conservador: rejeita menos de 5%, embora mais que os 0,2% sem lacuna.

![Figura 2](output/figures/fig2_escala.pt-br.png)

A Tabela 1 completa, com o número efetivo de municípios e de observações em cada célula, está em
[`output/tables/tab1_celulas.pt-br.md`](output/tables/tab1_celulas.pt-br.md).

## O que se afirma e o que não se afirma

| Afirmado | Não afirmado |
|---|---|
| A junção padrão infla o tamanho do teste quando a lacuna separa prefeitos diferentes, sob correlação serial, e mais nos painéis grandes examinados | Que algum resultado publicado de Berry e Fowler esteja errado |
| `nostitch` remove essa inflação nas células testadas, com poder semelhante ao do controle onde foi medido | Que `nostitch` seja uma garantia universal, ou que preserve o poder em toda posição de lacuna |
| Estas taxas valem para uma tradução em Python do caminho padrão do pacote | Que o pacote oficial em Stata foi rodado: o roteiro de comparação em `stata/` não foi testado |
| Com a junção padrão, nos três padrões de lacuna testados, a rejeição é maior com 1.000 do que com 50 municípios, e maior ainda com 5.468 | Que essa relação esteja isolada da composição do painel |

**Congelado, não reexecutado aqui:** o próprio motor de simulação do estudo de origem, o piloto antigo e a análise dos
dados reais (dependem de dados com identificadores pessoais). Ver [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integridade

`configs/stages.json` define uma cadeia de Merkle em estágios (ambiente, pré-registro, dados, cadeias de origem,
código, saídas congeladas, resultados, tabelas, artigo). `scripts/build_run.py` sela uma execução em
`runs/<UTC>/manifest.json` com `checksums.sha256`; `python scripts/verify_chain.py` recalcula tudo a partir do disco
e sai com o número de divergências (0 = íntegra).

## Idioma dos arquivos

O README principal (`README.md`), o `REPRODUCIBILITY.md`, o `docs/algorithm.md` e os metadados estão em inglês, com
READMEs em mais quatro idiomas. Comentários de código, nomes de testes, mensagens de scripts, o pré-registro (um
documento datado), as saídas congeladas e as cadeias de hash de origem estão em português e ficam como foram
registrados: traduzi-los reescreveria evidência selada.

## Estrutura de pastas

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

[Página do projeto](https://ulissesflores.com/repositorios/rifle-gap-bias)

## Citação

DOI de conceito (todas as versões, sempre resolve para a mais recente): [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367). Cada release também
tem seu próprio DOI de versão, listado no registro do Zenodo. Veja [`CITATION.cff`](CITATION.cff).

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

## Licença

Código sob Apache-2.0; texto do artigo e figuras sob CC BY 4.0. Ver [`NOTICE`](NOTICE).

## Referências-âncora

- Berry, C. R., & Fowler, A. (2021). Leadership or luck? Randomization inference for leader effects in politics,
  business, and sports. *Science Advances*, 7(4), eabe3404. https://doi.org/10.1126/sciadv.abe3404
- Berry, C. R., & Fowler, A. (2018). *RIFLE: Stata module to perform randomization inference for leader effects*
  (SSC S458461). https://ideas.repec.org/c/boc/bocode/s458461.html

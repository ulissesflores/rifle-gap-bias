# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check the opening, two ``nostitch`` rows and the paragraph below the table of the five READMEs.

The expected values are read from ``output/results.json``.

Kept beside the pictures, outside the provenance chain, because it checks presentation only.

Usage
-----
    python -m pytest -q assets/brand/test_readme_numbers.py

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765
https://github.com/ulissesflores/rifle-gap-bias
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
SCALE, JUDGES, SMALL, MASK = (
    R[k]["celulas"] for k in ("ado_escala", "ado_juizes", "ado", "ado_mascara_real")
)


@pytest.mark.parametrize("lang", ["", ".pt-BR", ".es", ".it", ".he"])
def test_readme_states_the_sealed_rates(lang):
    """The opening, the results table and the paragraph below it carry the sealed values."""
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8")
    if lang not in ("", ".he"):
        text = re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", text)
        text = re.sub(r"(?<=\d),(?=\d)", ".", text)
    else:
        text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)
    opening = re.search(r"> \[!IMPORTANT\]\n((?:> .*\n)+)", text)[1]
    stitched, kept = MASK["interior_costura"], MASK["interior_nostitch"]
    next_to_change = SCALE["na_troca_N5468"]["taxa_pct"]
    for value in (next_to_change, stitched["taxa_pct"]):
        assert f"**{value}%**" in opening
    for value in (f"{R['ado_escala']['rho']:.3f}", stitched["municipios"], "Python", "Stata"):
        assert str(value) in opening
    fixed = JUDGES["na_troca_nostitch_N5468"]["taxa_pct"]
    assert max(fixed, kept["taxa_pct"]) < 5
    assert f"`nostitch` | — | — | {fixed}% |" in text
    drawn = next(c for c in SMALL.values() if c["municipios"] == 869)
    assert f"`nostitch` | — | {drawn['taxa_pct']}% (869 " in text
    no_rho = SMALL["p9_rho0"]
    low, high = no_rho["ic95_pct"]
    below = text[text.index("(869 ") :]
    for value in (f"{no_rho['taxa_pct']}%", low, high, f"{kept['taxa_pct']}%"):
        assert str(value) in below

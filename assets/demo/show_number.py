# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Print the headline cell of the paper straight from the sealed results file.

Purpose
-------
Show, in the terminal recording of the README, that a published number is read from
``output/results.json`` and not typed anywhere.

Inputs
------
``output/results.json`` (read only), relative to the repository root.

Outputs
-------
One line on standard output.

Usage
-----
    python3 assets/demo/show_number.py

Status
------
Presentation tooling for the README; it computes nothing.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/rifle-gap-bias
"""

import json
from pathlib import Path


def main():
    """Print how many of the datasets reject a true null in the headline cell."""
    root = Path(__file__).resolve().parents[2]
    results = json.loads((root / "output" / "results.json").read_text(encoding="utf-8"))
    cell = results["ado_escala"]["celulas"]["na_troca_N5468"]
    print(
        f"{cell['rejeicoes']} of {cell['bases']} datasets reject a true null "
        f"({cell['taxa_pct']}%): gap next to a change of mayor, {cell['N']:,} municipalities"
    )


if __name__ == "__main__":
    main()

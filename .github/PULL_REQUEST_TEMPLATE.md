## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python scripts/verify_chain.py`
- [ ] `python run_all.py`
- [ ] `ruff format --check . && ruff check .`
- [ ] `interrogate .`
- [ ] I did not edit a frozen file (`data/PREREGISTRATION.md`, `data/congelado/`, `data/origem/`, `data/mandatos.csv`, `data/mascara_indice.csv`, `data/parametros.json`, `output/`, `docs/paper/`, `runs/`, `requirements.lock`, `code/`, `scripts/`, `tests/`, `stata/`, `run_all.py`, `configs/stages.json`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] New functionality has a test in `tests/`, added in this pull request
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.

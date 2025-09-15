# arc-agi

Bootstrap repo for arc-agi. Minimal skeleton for WSL development.

Run locally (CPU-first):
```bash
# Option A: poetry
# curl -sSL https://install.python-poetry.org | python3 -
# poetry install

# Option B: venv + pip
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt

python src/scripts/train.py
```

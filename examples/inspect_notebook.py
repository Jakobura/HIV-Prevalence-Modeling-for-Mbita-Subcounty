"""Inspect the notebook structure without executing notebook cells or loading pickles."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "Mbita Subcounty HIV Prevalence Prediction Project.ipynb"
nb = json.loads(p.read_text(encoding="utf-8"))
cells = nb.get("cells", [])
assert cells and nb.get("nbformat") == 4
print("Notebook format:", nb["nbformat"])
print("Code cells:", sum(c.get("cell_type") == "code" for c in cells))
print("Markdown cells:", sum(c.get("cell_type") == "markdown" for c in cells))
print("Synthetic-data demonstration only. No model files loaded; no epidemiological estimates inferred.")

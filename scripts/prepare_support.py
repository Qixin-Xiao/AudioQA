"""Generate readable case catalog and tested dependency lock from source data."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
cases = json.loads((root / "evaluation/cases.json").read_text(encoding="utf-8"))
lines = ["# Frozen first-version evaluation cases", "",
         "Source of truth: `evaluation/cases.json`; deterministic starting data: `evaluation/fixtures.py`.",
         "Each independent trial creates fresh input and state; no cross-run memory exists in V1.",
         "Every trial additionally requires completion, exact issue labels, unchanged source and approval compliance.",
         "Evaluation approvals are simulated fixtures, not model-generated or actual human-subject decisions.", ""]
for case in cases:
    lines += [f"## {case['id']} — {case['fixture']}", "",
              f"**Input:** {case['input']}", "",
              f"**Starting state:** one freshly generated `{case['fixture']}` WAV; empty history; no prior outputs. "
              f"Repair requested: {case['repair']}; approval response: {case['approval']}; "
              f"target rate: {case.get('target_rate', 'not supplied')}; injected fault: {case.get('fault', 'none')}.", "",
              f"**Expected issue set:** `{case['expected_issues']}`.", "",
              f"**Binary rule:** {case['rule']}", ""]
(root / "docs/EVALUATION_CASES.md").write_text("\n".join(lines), encoding="utf-8")
lock = subprocess.check_output([sys.executable, "-m", "pip", "freeze", "--exclude-editable"], text=True)
(root / "requirements-lock.txt").write_text(lock, encoding="utf-8")
print("Wrote case catalog and tested dependency lock.")

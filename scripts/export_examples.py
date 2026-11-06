"""Export successful real-run traces and synthetic A/B audio for reviewers."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("batch", type=Path)
args = parser.parse_args()
batch = args.batch.resolve()
records = json.loads((batch / "trials.json").read_text(encoding="utf-8"))["records"]
for policy in ("baseline", "agent"):
    candidates = [r for r in records if r["policy"] == policy and r["pass"]]
    if not candidates:
        continue
    record = next((r for r in candidates if r["case"] == "C06"), candidates[0])
    run = Path(record["run_dir"])
    dest = batch / "successful_examples" / policy / record["case"]
    dest.mkdir(parents=True, exist_ok=True)
    for filename in ("trace.jsonl", "state.json", "report.json", "report.html"):
        (dest / filename).write_bytes((run / filename).read_bytes())
    source = run.parent.parent / "input/input.wav"
    (dest / "input.wav").write_bytes(source.read_bytes())
    for output in (run / "repaired").glob("*.wav"):
        (dest / "repaired").mkdir(exist_ok=True)
        (dest / "repaired" / output.name).write_bytes(output.read_bytes())
    page = (dest / "report.html").read_text(encoding="utf-8")
    page = page.replace("</h1>", '</h1><p>Original synthetic input</p><audio controls src="input.wav"></audio>', 1)
    (dest / "report.html").write_text(page, encoding="utf-8")
    print(f"Exported {policy} {record['case']}: {dest}")

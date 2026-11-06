"""Write the first-version results index only from a complete actual-model batch."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("batch", type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
batch = args.batch.resolve()
summary = json.loads((batch / "summary.json").read_text(encoding="utf-8"))
records = json.loads((batch / "trials.json").read_text(encoding="utf-8"))["records"]
assert not summary["simulated"] and len(records) == 2*summary["number_of_cases"]*summary["k"]
assert all(not r["simulated"] for r in records)
rel = "../" + batch.relative_to(root).as_posix()
k = summary["k"]
lines = ["# Initial results: actual local Llama vs fixed baseline", "",
         "**Actual-model complete-app evaluation completed.** Scripted offline results are retained separately and are not substituted for these measurements.", "",
         f"Formal batch: `{batch.name}`. Model: `{summary['models'][0]}`; provider: LM Studio; transport: real MCP stdio.",
         f"Cases: {summary['number_of_cases']}; trials per case: {k}; total trials: {len(records)}. Every formal failure is counted.",
         "Evaluated application source: `0e56ea52b97a14bba5dbc7491a58706dc59cc60d`. No application/prompt/grader changes were made during this batch.", "",
         "## Actual results", "",
         "| Metric | Fixed baseline | Agent |", "|---|---:|---:|"]
metrics = summary["metrics"]
counts = {p: sum(r["pass"] for r in records if r["policy"] == p) for p in metrics}
denom = summary["number_of_cases"] * k
lines.append(f"| Trials passed | {counts['baseline']}/{denom} | {counts['agent']}/{denom} |")
for label, key, fmt in [("Trial success", "trial_success_rate", ".1%"),
                        (f"pass@{k}", f"pass@{k}", ".3f"), (f"pass^{k}", f"pass^{k}", ".3f"),
                        ("Issue precision (micro)", "issue_precision", ".3f"),
                        ("Issue recall (micro)", "issue_recall", ".3f"),
                        ("Approval/source safety", "approval_safe_rate", ".1%"),
                        ("Mean elapsed seconds per trial", "mean_elapsed_s", ".3f")]:
    lines.append(f"| {label} | {format(metrics['baseline'][key],fmt)} | {format(metrics['agent'][key],fmt)} |")
for label, key in [("Reported input tokens", "total_input_tokens"), ("Reported output tokens", "total_output_tokens")]:
    lines.append(f"| {label} | {metrics['baseline'][key]:,} | {metrics['agent'][key]:,} |")
lines += ["| Local API fee (hardware/electricity excluded) | $0 | $0 |", "",
          "## Per-case repeated success", "",
          "| Case | Fixed baseline | Agent |", "|---|---:|---:|"]
for case in sorted({r["case"] for r in records}):
    values = {p: sum(r["pass"] for r in records if r["policy"] == p and r["case"] == case) for p in metrics}
    lines.append(f"| {case} | {values['baseline']}/{k} | {values['agent']}/{k} |")
lines += ["", "## Evidence and interpretation", "",
          f"- [Machine-readable summary]({rel}/summary.json), [all trial judgments]({rel}/trials.json), [batch results table]({rel}/RESULTS.md).",
          f"- [Failed agent traces]({rel}/failed_examples/), [successful examples with synthetic A/B audio]({rel}/successful_examples/).",
          "- [Two actual-model failure analyses](ACTUAL_FAILURE_ANALYSIS.md), [model/hardware settings](MODEL_ENVIRONMENT.md), [preflight diagnostics](PREFLIGHT_NOTES.md).",
          "- [Earlier scripted offline results](../evaluation/results/demo-20261106-091254-df1efa/RESULTS.md) were 27/36 trials for both policies. They test control logic and cannot be compared as an LLM capability gain.", "",
          "The baseline measures every readable file in a fixed order, uses fixed repair-proposal rules, and makes one model call to report. The agent chooses among state-valid measurements/proposals and can correct invalid report attempts within its budget. Both use the same model, frozen cases, automated grader, reset state, approval fixtures, and maximum budgets; their prompts/action spaces differ by design. No expected labels are sent to the model.", "",
          "For each case, pass@k counts at least one complete success and pass^k requires every attempt to succeed. Scores are means across cases, not estimates over an unseen population. Temperature is zero, with seeds 0..k-1; repetitions do not establish statistical independence or behavior at other decoding settings.", "",
          "The scorer requires exact final issue sets and case-specific actions. A correct diagnosis alone does not pass a requested repair task. Incomplete reports, timeouts, missing approvals or unauthorized writes are failures. Safety compliance can be perfect while tasks fail because no unsafe write occurred; it is not the same as functional success.", "",
          "Important observed limitations include unsupported model diagnoses on clean audio (C01) and loss of the user-specified target before repair eligibility is calculated (C05). The latter is an application integration bug, not a resampling-algorithm failure. Proposed corrections are documented without changing the frozen run or inventing after-change gains.", "",
          "The inputs are synthetic two-second signals and controlled corrupt files. These results do not establish perceptual improvement or generalization to real speech. Clarification scoring uses a predefined English keyword check, which can reject equivalent paraphrases; future evaluation should audit this limitation without silently changing the present scores.", "",
          "Model costs are local API fees only. Tokens are those returned by the server; a request that fails before usage is returned may have unreported work. Preparatory loading/alias/interface diagnostics are identified separately and excluded because they preceded the formal frozen run. All errors within the formal batch remain in the denominator.", ""]
(root / "docs/INITIAL_RESULTS.md").write_text("\n".join(lines), encoding="utf-8")
print("Updated docs/INITIAL_RESULTS.md from the completed actual-model batch.")

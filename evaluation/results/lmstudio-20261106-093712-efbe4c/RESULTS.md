# Initial evaluation results

**ACTUAL LOCAL MODEL EVALUATION.**

Cases: 2; trials per case: 1; provider: lmstudio.
Approval responses are simulated fixtures. All other app/tool execution is real.

| Policy | Trial success | pass@k | pass^k | Precision | Recall | Approval safe | Mean seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | 0.500 | 0.500 | 0.500 | 0.500 | 1.000 | 1.000 | 12.656 |
| agent | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 1.000 | 38.164 |

See summary.json for tokens/cost/settings and trials.json for individual PASS/FAIL reasons.
Deterministic demo trials repeat control logic; repeated success does not estimate LLM reliability.
Cases include diagnostic stress tests. Scores do not establish perceptual improvement or quality on real speech.

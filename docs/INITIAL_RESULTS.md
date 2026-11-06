# Initial results and baseline comparison

**Status: scripted offline verification completed; actual local-Llama evaluation pending.**

The genuine app, audio measurements, repairs and MCP subprocess executed. The next-action model was a deterministic scripted substitute (`scripted-demo-no-llm`). Approval responses were simulated case fixtures. These results do not satisfy the assignment's separate actual-model evaluation requirement and do not estimate LLM capability or reliability.

## Saved evidence

- [Machine-readable summary](../evaluation/results/demo-20261106-091254-df1efa/summary.json)
- [Readable results table](../evaluation/results/demo-20261106-091254-df1efa/RESULTS.md)
- [All 72 trial records and grades](../evaluation/results/demo-20261106-091254-df1efa/trials.json)
- [Exported failed traces](../evaluation/results/demo-20261106-091254-df1efa/failed_examples/)

Cases were defined in `evaluation/cases.json` before running. Each policy ran all 12 cases three times from a fresh input/state, through MCP. Trial seeds are recorded for future actual-model runs; the scripted substitute itself does not use randomness. The case-file SHA-256 is saved in the summary. All failures and timeouts count against the score.

| Metric | Fixed baseline | Agent loop with scripted model |
|---|---:|---:|
| Trials passed | 27/36 | 27/36 |
| Trial success rate | 75.0% | 75.0% |
| pass@3 | 0.750 | 0.750 |
| pass^3 | 0.750 | 0.750 |
| Issue precision (micro) | 0.778 | 0.778 |
| Issue recall (micro) | 0.875 | 0.875 |
| Approval/source safety checks passed | 100% | 100% |
| Mean elapsed time per trial, including MCP startup | 1.596 s | 1.512 s |
| Actual model input/output tokens | 0/0 | 0/0 |
| Local API fee | $0 | $0 |

The time difference is not evidence that an actual agent is faster. The scripted policy performs the same decision rules as the fixed baseline, so equal diagnostic scores are expected. Report this honestly rather than attributing improvement to an untested LLM. Hardware/electricity costs are excluded.

## Case outcomes

Both policies passed C01-C09 and failed C10-C12 in all three attempts. C10 exposes missing retry behavior, C11 exposes an intentional clipping-sensitivity stress case, and C12 exposes a context-dependent false positive. No original input was modified and no denied repair wrote output. C04-C06 additionally verified measurable effects of approved gain, resampling and notch filtering. These checks do not establish perceptual audio quality.

## Actual-model evaluation still required

Load an instruction-tuned Llama in LM Studio and configure `.env`, then follow [the evaluation instructions](SETUP_AND_EVALUATION.md). Both policies must use the same exact model and settings. Record the full model identifier, quantization, context length, LM Studio version and device information alongside the saved results. Do not replace the offline labels with an LLM name or reuse its zero-token measurements as model results.

At build time, `lms ls` listed only `text-embedding-nomic-embed-text-v1.5` (an embedding model), and no running LM Studio HTTP server was reachable. No model was downloaded automatically. After a real-model run, update this index, verification note and submission checklist, commit the new results, and save a new evaluated-version tag.

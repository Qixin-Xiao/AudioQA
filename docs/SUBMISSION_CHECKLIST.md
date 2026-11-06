# First-version submission checklist

## Prepared in this repository

- [x] Runnable CLI application with synthetic demo data generator.
- [x] One-page English plan and source.
- [x] At least two useful tools, both connected through MCP.
- [x] Explicit state, validated arguments, error handling, action/time/token limits.
- [x] Model/tool/result traces, local API fee, tokens and elapsed time.
- [x] Separate human approval before creating processed audio; denied approvals preserve originals.
- [x] Twelve cases with inputs, fresh fixture state and predefined binary rules.
- [x] Initial **simulated** results and baseline comparison, 3 trials per case.
- [x] Actual local Llama comparison, 12 cases x 3 trials x 2 policies; results kept separate from simulations.
- [x] Architecture block diagram and setup/evaluation commands.
- [x] At least two actual-model failed-run analyses with exported traces; earlier scripted analysis retained.
- [x] Improvement plan, sample comparison and three-bullet verification note.
- [x] Original Git snapshot/tag `v0.1.0-first-version`; evaluated package tag `v0.1.1-first-version-evaluated` (verify with Git).

- [x] Load instruction-tuned Llama in LM Studio and start the local API server.
- [x] Run the full actual-model evaluation; save model identifier/settings and results.
- [x] Inspect model findings and update initial-results discussion, failure analyses and verification note to match evidence.

## Still required before calling the course submission complete

- [ ] Confirm any instructor-specific SDK requirement and syllabus AI-use wording.
- [ ] Push the repository and the final first-version tag to your own Git host; ensure instructor access.
- [ ] Submit the repository URL, exact commit hash, plan and supporting materials through the LMS by November 8, 2026. The assignment gives no time-of-day here; check the LMS.

Do not submit simulated results as actual Llama results. No repository upload, account action or LMS submission has been performed by the build process.

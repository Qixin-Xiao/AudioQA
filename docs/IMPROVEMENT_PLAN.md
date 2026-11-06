# Improvement plan after the first version

## First priority: bounded retry for transient read-only tool failures

**Trace motivating the change:** C10's measurement tool fails once, but the scripted policy treats the attempt as definitive evidence that a valid WAV cannot be read. Add typed tool error codes (`transient`, `invalid_input`, `permission`, `timeout`) and one host-enforced retry for transient read-only calls. Never automatically retry a mutation or convert a denied approval into a retry.

**Test before keeping the change:** run baseline, frozen V1 and modified agent on the same cases and budgets. C10 must obtain successful measurements after exactly one retry; C08 must still report corrupt audio rather than repeatedly retrying it; approval-denied C07 and normal C01 must remain correct. Inject repeated failures to verify termination, and compare extra tool/model calls, tokens and elapsed time. Keep the change only if useful gains do not introduce safety regressions; otherwise revert it and report why.

## Next candidates, not implemented in V1

1. Improve clipping evidence and strict-request sensitivity while testing clean high-peak signals for false positives (C11).
2. Separate observed narrowband components from a context-dependent interference diagnosis (C12). Verify with actual model runs and a small, manually reviewed set of real recordings.
3. For the final submission only, add saved-progress recovery, duplicate-external-action protection and one correctable/deletable memory rule. Expand to at least 20 frozen cases, with at least five reserved unfamiliar cases. Add interruption/recovery, denied approval and malicious-content cases, and incorporate the class security exercise.

The first-version submission proposes these changes; it does not invent after-change results. Preserve the current source tag and evaluation artifacts so before/after comparisons remain reproducible.

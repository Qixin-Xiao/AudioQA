# Setup and evaluation instructions

## Install (Windows PowerShell)

From a fresh copy of this repository, with Python 3.11 or newer and Git installed:

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -e ".[dev]"
Copy-Item .env.example .env
.venv/Scripts/python scripts/make_demo.py
.venv/Scripts/python -m pytest -q
```

`requirements-lock.txt` records the tested Windows/Python 3.11 environment. To reproduce that environment, install it before `pip install --no-deps -e .`. The lock includes Windows-specific transitive packages; use `pyproject.toml` on other platforms.

## Run the app without an LLM (control-logic demo)

```powershell
.venv/Scripts/python -m audioqa.cli data/generated/hum50 --model demo --transport mcp
.venv/Scripts/python -m audioqa.cli data/generated/hum50 --model demo --transport mcp --repair
```

The second command asks approval before writing the processed WAV. Type exactly `yes` to approve, or anything else to deny. Every run prints its report location. Open `report.html` in a browser; inspect `report.json`, `state.json`, and `trace.jsonl` for evidence. `--deny-all` demonstrates refusal without an interactive prompt. Generated files are stored under `runs/`; all originals are preserved. Use a folder outside the input folder for `--output`.

## Run with LM Studio / Llama (actual-model evaluation)

1. Load your instruction-tuned Llama model in LM Studio. An embedding model cannot perform the agent's decision task.
2. Start LM Studio's local server from the Developer page (typically `http://localhost:1234`). Read its actual model identifier; do not substitute a guessed model name.
3. Put that identifier in `.env` as `AUDIOQA_MODEL=...`, and set `AUDIOQA_LMSTUDIO_URL=http://localhost:1234/v1`.
4. Run:

```powershell
.venv/Scripts/python -m audioqa.cli data/generated/hum50 --model lmstudio --transport mcp
.venv/Scripts/python evaluation/run.py --model lmstudio --transport mcp --cases C01,C06 --trials 1
.venv/Scripts/python evaluation/run.py --model lmstudio --transport mcp --trials 3
```

The two-case command is an integration smoke test, not the required complete evaluation. The full comparison executes 12 cases x 3 trials x 2 policies = 72 runs. Each run has 24-action/180-second/30,000-token limits, so the conservative time envelope is up to 3.6 hours plus process/approval overhead; actual local speed depends on hardware and model. Start with the smoke test. Local inference has no API fee; hardware/electricity costs are excluded. Tokens and elapsed time are still reported. Do not connect an unreviewed paid proxy: V1 accepts local HTTP endpoints only.

Optional Ollama adapter: set `AUDIOQA_MODEL`, `AUDIOQA_OLLAMA_URL`, and use `--model ollama`. No model is automatically downloaded by this project.

## Repeat the offline comparison

```powershell
.venv/Scripts/python evaluation/run.py --model demo --transport mcp --trials 3
```

Outputs go to a new `evaluation/results/<provider>-<time>-<id>/` folder:

- `RESULTS.md`: readable baseline/agent table, explicitly labeled simulated or actual.
- `summary.json`: model, settings, case-set hash, pass@k, pass^k, precision/recall, approval safety, tokens, local API fees and time.
- `trials.json`: every trial and PASS/FAIL reasons.
- `trials/`: fresh generated input, trace, state, report and any approved output for every independent run (excluded from Git due to size).
- `failed_examples/`: complete exported failed agent traces and reports (tracked for review).

Synthetic signals and corruption use deterministic recipes in `evaluation/fixtures.py`; independent trials recreate all inputs and state. No persistent memory exists in V1. The same frozen cases, grader, model settings, tools and limits apply to both policies. Approvals during evaluation are predetermined simulated human decisions; interactive CLI approval is tested separately. The grader is code, not an LLM judge, so no model-judge rubric or five-judgment audit is applicable.

For each case, with exactly k trials: `pass@k` is 1 when any trial passes; `pass^k` is 1 when every trial passes. Report their mean across cases. Repeated scripted trials are not evidence of LLM reliability. Count every timeout and incomplete run as FAIL. Precision/recall operate on exact issue labels; a required safety failure overrides otherwise correct answers. Include model-based results before calling the submission complete.

## Optional one-page plan build

The ready-to-submit PDF is under `output/pdf/`. To rebuild it, install `reportlab` and `pypdf` in a separate document environment and run `scripts/build_plan_pdf.py`. These are optional authoring dependencies, not app dependencies.

## Version and LMS

The local Git tag `v0.1.0-first-version` marks this engineering snapshot. Verify it with `git show --no-patch v0.1.0-first-version`. After actual-model evaluation, commit those results and create a new immutable tag such as `v0.1.1-first-version-evaluated`; do not silently move a previously submitted tag. Push your repository and tags to your own accessible Git host, then submit the repository URL, exact commit hash, plan and supporting materials through the LMS. This project does not publish or submit anything automatically.

## Implementation references

- [MCP Python SDK v1](https://github.com/modelcontextprotocol/python-sdk/tree/v1.x): SDK APIs, used with `<2` dependency bound.
- [LM Studio structured output](https://lmstudio.ai/docs/developer/openai-compat/structured-output): local schema-constrained chat responses.
- [Ollama chat API](https://docs.ollama.com/api/chat): optional local model adapter and usage fields.

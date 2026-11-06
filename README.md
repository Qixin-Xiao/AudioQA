# AudioQA — Audio Quality Diagnosis and Controlled Repair

**EE 599 | Individual project | First version | Python 3.11+**

AudioQA helps students and junior audio/ML engineers inspect short WAV recordings, identify measurable defects, and approve limited processing. A model chooses validated tool actions from intermediate evidence. Audio is processed by DSP code, not by asking a language model to guess numerical measurements.

**Current submission status:** runnable engineering prototype, scripted offline verification, and actual local-Llama evaluation. The actual comparison uses `meta-llama-3.1-8b-instruct:2` through LM Studio, 12 frozen cases, three trials per case, and both baseline/agent policies (72 runs). See the saved results for failures and limitations; an available interface alone is not treated as evidence of success.

## Start here

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -e ".[dev]"
.venv/Scripts/python scripts/make_demo.py
.venv/Scripts/python -m audioqa.cli data/generated/hum50 --model demo --transport mcp --repair
```

The app asks approval before creating processed audio. Open the printed HTML report path. For actual Llama inference, configure `.env` from `.env.example` and replace `--model demo` with `--model lmstudio`.

## First-version submission materials

| Requirement | Location |
|---|---|
| One-page English project plan | [Plan source](docs/PLAN_V1.md), [one-page PDF](output/pdf/AudioQA_First_Version_Plan.pdf) |
| Runnable app; two useful tools through MCP | [CLI](src/audioqa/cli.py), [host loop](src/audioqa/engine.py), [MCP tools](src/audioqa/mcp_server.py) |
| At least 10 predefined cases and rules | [12 cases](evaluation/cases.json), [readable case catalog](docs/EVALUATION_CASES.md) |
| Initial evaluation and baseline comparison | [Results index](docs/INITIAL_RESULTS.md), [evaluation runner](evaluation/run.py) |
| Architecture block diagram | [Architecture](docs/ARCHITECTURE.md) |
| Setup and evaluation commands | [Instructions](docs/SETUP_AND_EVALUATION.md) |
| Two actual-model failed-case analyses | [Actual failure analysis](docs/ACTUAL_FAILURE_ANALYSIS.md); [earlier scripted analysis](docs/FAILURE_ANALYSIS.md) |
| Improvement plan | [Improvement plan](docs/IMPROVEMENT_PLAN.md) |
| Permissions and risks | [Threat model](docs/THREAT_MODEL.md) |
| Saved version | Original tag `v0.1.0-first-version`; evaluated package tag `v0.1.1-first-version-evaluated` |
| Submission readiness | [Checklist](docs/SUBMISSION_CHECKLIST.md) |

## Scope

- Input: 1-8 top-level `.wav` files; mono/stereo; 8-96 kHz; nonempty, at most 30 seconds and 32 MiB per file.
- Measurements: frame-energy silence, low RMS level, clipped-sample proportion, explicit target-rate mismatch, and strong 50/60 Hz spectral candidates.
- Processing: bounded gain, 50/60 Hz notch, and explicitly requested resampling. Each output is an independent alternative from the original. No overwrite, deletion, external messages, or paid services.
- Reports: file-level model findings separated from deterministic measured flags, approval decisions, processed audio playback, raw traces, tokens, local API fees, and elapsed time.
- V1 excludes general denoising, speech transcription, perceptual quality claims, faithful clipping reconstruction, cross-run memory and resume/recovery. Those final-version requirements are not claimed as complete.
- Known actual-run limitation: a model can omit the user-known inspection target, preventing the agent path from exposing resampling (C05); reports can contain unsupported diagnoses (C01). These are recorded failures with proposed corrections, not silently hidden by the demo.

## Comparison with sample projects

**What was used?** The assignment's research/data-analysis assistant subjects informed the general tool/evidence/report pattern. No linked sample application's code was copied or run as a starting repository. The implementation uses the MCP Python SDK as a dependency and follows its documented server/client APIs; LM Studio's documentation informed the local HTTP adapter. The host-controlled action loop and validation follow ideas taught in course Sessions 1-4. This is a custom Python loop, not a claim of using the OpenAI Agents SDK. If the instructor requires that particular SDK rather than the taught loop pattern, confirm before submission and adapt the host accordingly.

**What is different?** AudioQA is specialized to short audio, deterministic DSP measurements, host approval for new audio outputs, source integrity checks, and context-sensitive interpretation of spectral candidates. No browser automation, retrieval system, or multi-agent framework is added.

**What was contributed and tested?** `audio.py` implements audio measurements and bounded transforms; `engine.py` implements the validated agent loop, approval, state and trace; `mcp_server.py`/`transport.py` implement MCP integration; `model.py` connects local Llama inference with state-dependent action schemas; `evaluation/` implements known-defect fixtures and full-app grading. Tests cover source preservation, denied/approved writes, path restrictions, invalid model actions, local endpoint restrictions, antiphase stereo, schema constraints, and actual MCP round trips. Actual Llama decision quality is measured in the saved 72-trial comparison, including failures.

## Syllabus verification note

- **Models used:** actual `meta-llama-3.1-8b-instruct:2` (Meta Llama 3.1 8B Instruct, GGUF Q4_K_S) in LM Studio 0.4.28; scripted `DemoModel` for separately labeled offline verification. Project code/documents were drafted with Codex assistance; verify the assistant's model identifier in your app if your syllabus requires the exact authoring model name.
- **How tested:** 15 automated tests, genuine MCP subprocess calls, and 12 frozen cases x three trials x two policies with the actual local model; independent input/state resets, deterministic scoring, saved results and example traces. Approval decisions during evaluation are simulated fixtures.
- **Known failure/limitation:** unsupported model diagnoses on clean audio and lost inspection-target propagation in the agent path; default clipping/hum heuristics have further limits. The benchmark is synthetic and does not establish real-speech perceptual quality or general reliability.

No credentials are committed. Generated audio is synthetic. Follow the syllabus AI-use policy and be able to explain and modify all submitted code.

# First-version architecture

```mermaid
flowchart TD
    U["User: folder, request, target rate"] --> UI["Python command-line interface"]
    UI --> HOST["Host agent loop: validate actions, enforce limits"]
    HOST <-->|"Structured proposals / measured context"| LLM["Local Llama via LM Studio API"]
    HOST <-->|"stdio MCP requests / results"| MCP["Read-only MCP server"]
    MCP --> META["inspect_audio: level, clipping, silence, metadata"]
    MCP --> SPEC["analyze_spectrum: 50/60 Hz candidates"]
    WAV[("Selected WAV input folder")] -->|"Bounded reads"| META
    WAV -->|"Bounded reads"| SPEC
    HOST -->|"Concrete repair + source digest"| APPROVAL{"Human approval"}
    U -->|"yes / deny"| APPROVAL
    APPROVAL -->|"Approved only"| REPAIR["Host repair: gain, notch, resample"]
    APPROVAL -->|"Denied: record and continue"| HOST
    WAV -->|"Read original"| REPAIR
    REPAIR -->|"New audio, then remeasure"| OUT[("Run folder: processed alternatives")]
    REPAIR -->|"Measurements / write result"| HOST
    HOST -->|"Every step, result, approval, tokens, cost, time"| TRACE[("state.json + trace.jsonl")]
    HOST -->|"Measured evidence + model findings"| REPORT["JSON / HTML report"]
    TRACE -->|"Automated grading"| EVAL["12 cases; baseline vs agent; pass@3 / pass^3"]
    REPORT --> EVAL
```

## Boundaries and actual implementation

- `src/audioqa/engine.py`: application-controlled loop, Pydantic report validation, tool argument checks, step/time/token limits, approval and logging.
- `src/audioqa/model.py`: LM Studio/Ollama adapters; structured next-action proposals; a separately labeled scripted demo.
- The LM Studio adapter constrains action-specific argument shapes and removes completed measurements from the next-step schema. It exposes only evidence-supported, user-requested repair candidates; the model still chooses which available analyses/proposals to use and interprets the final findings. Baseline inference is constrained to a final report after its fixed pipeline.
- `src/audioqa/mcp_server.py` and `transport.py`: real MCP stdio server/client, two read-only tools. Direct mode is an offline adapter, not an MCP demonstration.
- `src/audioqa/audio.py`: bounded DSP calculations and transformations.
- `evaluation/run.py`: independent case fixtures, simulated approval responses, objective grader, repeated-trial summaries.

Default limits: 24 actions, 180 seconds of agent work, 30,000 reported model tokens, 1,200 output tokens per model call, 15 seconds per measurement call. Approval waiting is human-paced and can exceed the wall-clock limit; no further model action starts once the limit is reached. The model token limit is checked between calls; one in-flight request can cross it. State snapshots in V1 support inspection only, not resuming. There is no cross-run memory.

No audio write tool is exposed through MCP. Model and tool requests cannot approve themselves. Every approved repair is an independent alternative from the original; this version does not compose a multi-stage repair chain. Local reports and diagnostic logs are app-generated outputs; original user audio is never overwritten.

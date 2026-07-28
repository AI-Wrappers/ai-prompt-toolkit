---
name: ai-prompt-toolkit
description: Multi-skill toolkit for generating, structuring, and converting AI image prompts across target architectures (FLUX.1, SDXL / CLIP L). Supports single prompt generation, group generation from YAML theme specs, CLIP L conversion, token length control, hex color prompting, advanced typography, token budget dynamic chunking, zero-setup uv auto-environment, and deterministic Python helper scripts.
---

# `ai-prompt-toolkit`

The `ai-prompt-toolkit` multi-skill aggregates LLM prompt generation and conversion workflows for downstream GenAI models (FLUX.1 and SDXL / CLIP L). It handles single prompt generation, group expansions from complex YAML theme specifications, prompt format conversions, token length limits, hex color codes, typography, and large-array chunking.

---

## When to Use

Use this skill whenever the user asks to:
1. **Generate FLUX.1 or SDXL prompts** from text prompts or YAML theme files (e.g., *"generate prompts for these themes for flux1"*).
2. **Expand themes into prompt groups** with specific group sizes or token constraints.
3. **Convert prompts to CLIP L format** (e.g., *"adapt these prompts to CLIP L format"*, generating `pos` and `neg` tag-based prompts).
4. **Batch process large prompt/theme files** cleanly into structured JSON.

---

## Architecture & Sub-Skill Router

Execution is segregated by **Target Model Architecture** and **Function Type**. Match the user request to the corresponding sub-skill file:

```
                          ┌─────────────────────────────┐
                          │   User Request Received     │
                          └──────────────┬──────────────┘
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
     [ Architecture: FLUX.1 ]                       [ Architecture: SDXL / CLIP L ]
                 │                                               │
   ┌─────────────┴─────────────┐                                 │
   ▼                           ▼                                 ▼
Function 1                  Function 2                       Function 3
Single Prompt               Group Prompts                    CLIP L Converter
subskills/flux1/            subskills/flux1/                 subskills/sdxl/
single_prompt.md            group_prompts.md                 clipl_converter.md
```

### Router Mapping Table

| Target Architecture | Function / Task | Trigger Example | Sub-Skill File |
| :--- | :--- | :--- | :--- |
| `flux1` | Function 1: Single Prompt | *"Generate a flux1 prompt for a cyberpunk cat"* | [`subskills/flux1/single_prompt.md`](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/subskills/flux1/single_prompt.md) |
| `flux1` | Function 2: Group Prompts | *"Generate groups for these themes for flux1"* | [`subskills/flux1/group_prompts.md`](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/subskills/flux1/group_prompts.md) |
| `sdxl` | Function 3: CLIP L Converter | *"Convert these prompts to CLIP L format"* | [`subskills/sdxl/clipl_converter.md`](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/subskills/sdxl/clipl_converter.md) |

---

## Reusable Instruction Modules (`modules/`)

- 🎨 [**`modules/flux_prompt_rules.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/flux_prompt_rules.md): FLUX prompt engineering standard (77-token CLIP L frontloading rule, positive replacements, hex color `#RRGGBB` rules, typography, camera optics, lighting).
- 📐 [**`modules/data_schemas.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/data_schemas.md): Details the 3 input YAML theme schemas, `global-cfg` cascading parameter inheritance (`Variation` -> `Theme` -> `Global` -> `Default`), and output JSON schemas.
- 🏷️ [**`modules/naming_conventions.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/naming_conventions.md): Defines the strict naming formula `<yyyymmdd>_<ownerPrefix>_<group_number>_<name>`.
- ⚙️ [**`modules/group_processing.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/group_processing.md): Specifies theme expansion, variation handling, and non-monotony rules.
- 📦 [**`modules/chunking_strategy.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/chunking_strategy.md): Rules for chunked batch processing based on dynamic prompt token budgets.

---

## Schemas & Examples (`schemas/` & `examples/`)

- 📝 [**`schemas/input_theme_schema.json`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/schemas/input_theme_schema.json): Flexible JSON Schema for validating input YAML theme specifications.
- 📝 [**`schemas/output_prompt_schema.json`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/schemas/output_prompt_schema.json): Flexible JSON Schema for validating generated prompt JSON outputs.
- 📄 [**`examples/input_themes_example.yaml`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/examples/input_themes_example.yaml): Reference input YAML specification.
- 📄 [**`examples/output_prompts_example.json`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/examples/output_prompts_example.json): Reference output JSON specification.

---

## Environment & Zero-Setup Execution (`pyproject.toml` + `scripts/`)

The skill manages its Python environment via **`pyproject.toml`** and **`uv`**.
When installing via `npx skills add` or cloning, **`uv run` automatically sets up dependencies (`pyyaml`, `tiktoken`, `rich`) on first execution without any manual build step required**.

If `uv` is unavailable, scripts automatically fallback to standard `python3` with built-in BPE estimation.

Master CLI Orchestrator:
- 🛠️ [**`scripts/run_toolkit.py`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/scripts/run_toolkit.py): Unified CLI tool:
  - `uv run python scripts/run_toolkit.py parse examples/input_themes_example.yaml` (Parse & resolve theme cascading)
  - `uv run python scripts/run_toolkit.py budget examples/input_themes_example.yaml` (Calculate tiktoken budget & chunking plan)
  - `uv run python scripts/run_toolkit.py fix-names examples/output_prompts_example.json --owner arti` (Validate/fix naming)
  - `uv run python scripts/run_toolkit.py convert examples/output_prompts_example.json --output clipl.json` (Convert to CLIP L)
  - `uv run python scripts/run_toolkit.py merge chunk1.json chunk2.json --output final.json` (Merge chunks)

---

## General Agent Execution Workflow

1. **Identify Architecture & Function:** Determine target model (`flux1` or `sdxl`) and operation type (single, group, converter).
2. **Calculate Token Budget & Chunk Plan:** Run `uv run python scripts/run_toolkit.py budget input.yaml` to establish optimal input/output token chunk boundaries with `tiktoken`.
3. **Generate Prompts:** Process themes applying rules from `subskills/` and `modules/flux_prompt_rules.md`.
4. **Format & Validate Naming:** Run `uv run python scripts/run_toolkit.py fix-names output.json --owner <prefix>` to ensure zero-padded naming compliance.
5. **Merge Chunks (if batch execution):** Run `uv run python scripts/run_toolkit.py merge chunk1.json chunk2.json --output final.json` to combine chunk outputs.
6. **Convert (if SDXL / CLIP L):** Run `uv run python scripts/run_toolkit.py convert input.json --output clipl.json` to produce tag-based CLIP L JSON output.
---
name: ai-prompt-toolkit
description: Multi-skill toolkit for generating, structuring, and formatting FLUX.1 AI image prompts.
---

# `ai-prompt-toolkit`

The `ai-prompt-toolkit` provides a collection of clean, task-focused subskills and deterministic Python CLI utilities for generating and structuring **FLUX.1** AI image prompts.

---

## 🚀 Registered Agent Skill

- 🎨 [**`skills/flux1`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/skills/flux1/SKILL.md): Comprehensive FLUX.1 prompt engineering skill for generating single prompts (`single_prompt`) or structured prompt variation groups (`group_prompts`) from YAML themes.

---

## 📚 Core Modules & Schemas

- 🎨 [**`modules/flux_prompt_rules.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/flux_prompt_rules.md): FLUX.1 prompt engineering rules (77-token CLIP L dual-encoder rule, positive replacements, hex colors, optics, typography).
- 📐 [**`modules/data_schemas.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/data_schemas.md): Input YAML 3 schemas and Output JSON schemas.
- 🏷️ [**`modules/naming_conventions.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/naming_conventions.md): Standard nomenclature `<yyyymmdd>_<owner>_<group>_<prompt>_<slug>`.
- ⚙️ [**`modules/group_processing.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/group_processing.md): Group variation generation rules & cascading parameter inheritance.

---

## 🛠️ Python CLI Utilities (`scripts/`)

- 📐 [**`scripts/theme_parser.py`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/scripts/theme_parser.py): Parses input YAML theme files and resolves cascading parameter inheritance (`global-cfg` $\to$ `theme` $\to$ `variation`).
- 🏷️ [**`scripts/name_formatter.py`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/scripts/name_formatter.py): Validates and formats group and prompt names according to zero-padded standards (`<yyyymmdd>_<owner>_<group>_<prompt>_<slug>`).
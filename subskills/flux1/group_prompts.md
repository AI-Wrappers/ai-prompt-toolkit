# Sub-Skill: `flux1/group_prompts`

**Target Model:** `FLUX.1`  
**Function Type:** Group & Multi-Group Prompt Generation (Function 2)

---

## 1. Overview

Generates one or multiple groups of `FLUX.1` prompts from a theme YAML file or theme string, resolving cascading inheritance, group sizes, FLUX prompt rules, and chunking over large arrays.

---

## 2. Shared Modules Integration

This sub-skill combines all modular instruction blocks:
- 🎨 [**`flux_prompt_rules.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/flux_prompt_rules.md) - FLUX prompt engineering rules (77-token dual-encoder rule, positive replacements, hex colors, typography, optics).
- 📐 [**`data_schemas.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/data_schemas.md) - Input YAML 3 schemas & Output JSON schemas.
- 🏷️ [**`naming_conventions.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/naming_conventions.md) - Group & prompt item naming formulas.
- ⚙️ [**`group_processing.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/group_processing.md) - Parameter inheritance & group variation resolution.
- 📦 [**`chunking_strategy.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/chunking_strategy.md) - Safe batch processing for multi-theme YAML files.

---

## 3. Execution Workflow

1. **Parse Input File / Themes:** Read `themes` array and `global-cfg` from input YAML.
2. **Batch Processing:** If `themes` count > 5, execute in chunks using `chunking_strategy.md`.
3. **Group Generation:** For each theme in the current chunk:
   - Resolve `group-size` (default: 5).
   - Generate group name: `<yyyymmdd>_<ownerPrefix>_<group_number>_<theme_slug>`.
   - Generate individual prompts applying `group_processing.md` and `flux_prompt_rules.md`.
4. **Structure Output:**
   - Single group output: `{ "group_name": "...", "prompts": [...] }`
   - Multi-group output: `{ "groups": [ { "group_name": "...", "prompts": [...] }, ... ] }`
5. **Save File:** Save formatted JSON output.

# Sub-Skill: `flux1/single_prompt`

**Target Model:** `FLUX.1`  
**Function Type:** Single Prompt Generation (Function 1)

---

## 1. Overview

Generates a single, highly-detailed natural language prompt for `FLUX.1` based on a theme or user brief, adhering to token length limits, 77-token CLIP L front-loading, hex color rules, typography specs, and naming standards.

---

## 2. Shared Modules Integration

This sub-skill relies on the following modular instruction blocks:
- 🎨 [**`flux_prompt_rules.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/flux_prompt_rules.md) - FLUX prompt engineering rules (77-token dual-encoder rule, positive replacements, hex colors, typography, lighting, optics).
- 📐 [**`data_schemas.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/data_schemas.md) - Input/Output JSON schema format.
- 🏷️ [**`naming_conventions.md`**](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/naming_conventions.md) - Item identifier naming `<yyyymmdd>_<ownerPrefix>_<group_num>_<prompt_num>_<name>`.

---

## 3. Token Length Constraints

Respect token length boundaries configured in `global-cfg` or passed via user prompt:
- **`min_prompt_length`** (Default: 77 tokens): Ensure rich, descriptive detail.
- **`prefer_prompt_length`** (Default: 120 tokens): Target optimal descriptive density.
- **`max_prompt_length`** (Default: 300 tokens): Do not exceed maximum token threshold.

---

## 4. Execution Workflow

1. Read theme / prompt description input.
2. Apply `flux_prompt_rules.md`:
   - Place core subject, composition, optics, and quoted text in the **first 77 tokens** (CLIP L encoder).
   - Use natural prose, no quality buzzwords, no weight syntax.
   - Use `#RRGGBB (color name)` for exact color matching.
   - Apply positive replacement strategy for unwanted elements.
3. Construct identifier: `<yyyymmdd>_<ownerPrefix>_0001_01_<slug>`.
4. Output JSON object:
```json
{
  "name": "260727_arti_0001_01_fluffy_tabby_lantern",
  "pos": "An ultra-detailed dark fantasy digital painting of..."
}
```

---
name: flux1
description: FLUX.1 prompt engineering skill for generating single natural language prompts or structured prompt variation groups from YAML themes.
---

# `flux1` Prompt Engineering Skill

Generates single highly-detailed prose prompts or structured multi-prompt variation groups for **FLUX.1** adhering strictly to Black Forest Labs prompting best practices.

---

## 🔀 Execution Modes

### Mode 1: Single Prompt Generation (`single_prompt`)
Use when asked to generate a single prompt for a theme, concept, or user brief (e.g., *"generate a flux1 prompt for a cyberpunk tea house"*).

**Rules:**
- **CLIP L 77-Token Front-Loading:** Front-load primary subject, main composition, optics, and quoted text in first 77 tokens. Tail contains ambient details.
- **Natural Prose:** Descriptive English sentences. No tag lists, no weight syntax `(word:1.2)`, no quality buzzwords (`photorealistic`, `8k`).
- **Hex Colors:** `#RRGGBB (color name)` pairs (max 3–5 per prompt).
- **Positive Replacement:** Replace exclusions with positive visual terms (no negative prompts).
- **Typography:** Exact rendered text in double quotes `"TEXT"` with font style/position.

**Output JSON Format:**
```json
{
  "name": "260801_arti_0001_01_cyberpunk_tea_house",
  "pos": "A wide environmental photograph of a futuristic cyberpunk tea house interior, shot on 35mm lens. A glowing neon sign above the counter reads \"CYBER TEA\" in sharp cyan letters..."
}
```

---

### Mode 2: Group Prompts Generation (`group_prompts`)
Use when asked to expand a YAML theme file or list into structured prompt variation groups (e.g., *"generate prompts for themes/260 for flux1"*).

**Rules:**
- **Parameter Resolution:** Run `uv run python scripts/theme_parser.py <input.yaml>` to parse YAML schemas (1, 2, 3) and resolve cascading inheritance ($\text{Variation} \to \text{Theme} \to \text{Global CFG}$).
- **FLUX Rules & Non-Monotony:** Apply Mode 1 FLUX rules + vary camera angles, lighting, background elements, and framing across variations within each group.
- **Naming Enforcement:** Validate and fix naming using `uv run python scripts/name_formatter.py`.
  - Group: `<yyyymmdd>_<owner>_<groupNum:04d>_<theme_slug>`
  - Item: `<yyyymmdd>_<owner>_<groupNum:04d>_<promptNum:02d>_<slug>`

**Output JSON Format:**
```json
{
  "groups": [
    {
      "group_name": "260801_arti_0001_cyberpunk_street",
      "prompts": [
        {
          "name": "260801_arti_0001_01_noodle_vendor",
          "pos": "A medium wide photograph of a futuristic cyberpunk street..."
        },
        {
          "name": "260801_arti_0001_02_hologram_alleyway",
          "pos": "An eye-level shot looking down a narrow wet neon alleyway..."
        }
      ]
    }
  ]
}
```

---

## 📚 Shared Modules Integration

- 🎨 [**`modules/flux_prompt_rules.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/flux_prompt_rules.md) - FLUX prompt engineering rules.
- 📐 [**`modules/data_schemas.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/data_schemas.md) - Input YAML & Output JSON schemas.
- 🏷️ [**`modules/naming_conventions.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/naming_conventions.md) - Nomenclature rules.
- ⚙️ [**`modules/group_processing.md`**](file:///home/kharma/Downloads/generate%202.07.26/.agents/skills/ai-prompt-toolkit/modules/group_processing.md) - Group variation & cascading parameter resolution.

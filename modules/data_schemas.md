# Module: Data Schemas & Cascading Rules

This module defines the input YAML schemas, global configuration cascading rules, output JSON specs, and validation schema files for the `ai-prompt-toolkit` multi-skill.

---

## 1. Input YAML Theme Schemas

Input theme files contain a top-level `global-cfg` section (optional) and a mandatory `themes` array. Reference example file: [`examples/input_themes_example.yaml`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/examples/input_themes_example.yaml).

Validation JSON Schema: [`schemas/input_theme_schema.json`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/schemas/input_theme_schema.json).

### Schema 1: Simple Scalar String
Minimal single-line theme string. Inherits all settings from `global-cfg` or defaults.
```yaml
themes:
  - "Cyberpunk street vendors under heavy neon rain"
```

### Schema 2: Descriptive Theme with Directives
Used for concepts with hard constraints (`directive`) and detailed descriptions.
```yaml
themes:
  - name: _                                    # '_' instructs AI to generate a concise English slug
    theme: Cyberpunk Street                    # Short theme title
    directive: "must contain only people as main subject"  # Hard Constraint (highest priority rule)
    description: |
      A detailed multi-line description of a futuristic street filled with shops
      and dense night atmosphere.
```

### Schema 3: Detailed Hierarchical Theme with Variations
Full control over group size, aspect ratios, subjects, composition, environment, style, and individual frame variations.
```yaml
themes:
  - name: Cyberpunk Vendors                   # Theme name / group identifier
    group-size: 25                            # Overrides global group-size
    aspect_ratio: "16:9"                      # Overrides global aspect_ratio
    subject: cybernetic character             # Base subject for variations
    composition: medium shot, eye level
    environment: wet rainy alleyway, neon cyan signs
    style: 35mm street photo, volumetric lighting
    variations:
      - subject: noodle bar chef cooking steaming ramen
        composition: close-up on hands and bowl
      - subject: cybernetic mechanic repairing a drone
        aspect_ratio: "3:4"
        environment: cluttered futuristic garage
```

---

## 2. Cascading Inheritance Rules (Priority Order)

When building a prompt, resolve parameters in the following priority order:
$$\text{Variation Level} \longrightarrow \text{Theme Level} \longrightarrow \text{Global Level (global-cfg)} \longrightarrow \text{Default Values}$$

| Parameter | Default Value | Scope | Notes |
| :--- | :--- | :--- | :--- |
| `group-size` | `5` | Global -> Theme | Number of prompts in group |
| `aspect_ratio` | `"1:1"` | Global -> Theme -> Variation | Aspect ratio specification |
| `composition` | `None` | Global -> Theme -> Variation | Framing, camera angle |
| `environment` | `None` | Global -> Theme -> Variation | Background / scene context |
| `style` | `""` | Global -> Theme -> Variation | Artistic / render style |
| `style-preambula-weight` | `0.0` | Global | Preambula influence weight (0.0 - 1.0) |
| `min_prompt_length` | `77` | Global | Token length minimum |
| `prefer_prompt_length` | `120` | Global | Target preferred token length |
| `max_prompt_length` | `300` | Global | Token length upper bound |

---

## 3. Output JSON Schemas

Validation JSON Schema: [`schemas/output_prompt_schema.json`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/schemas/output_prompt_schema.json).
Reference example file: [`examples/output_prompts_example.json`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/examples/output_prompts_example.json).

### 1) Single Prompt JSON (`FLUX.1`)
```json
{
  "name": "260727_arti_0001_01_fluffy_tabby_lantern",
  "pos": "An ultra-detailed dark fantasy digital painting..."
}
```

### 2) Single Prompt JSON (`SDXL / CLIP L`)
```json
{
  "name": "260727_arti_0001_01_fluffy_tabby_lantern",
  "pos": "dark fantasy digital painting, fluffy orange tabby cat, bronze lantern, masterpiece",
  "neg": "blurry, lowres, distorted, extra limbs, photorealistic, worst quality"
}
```

### 3) Flux Group JSON
```json
{
  "group_name": "260727_arti_0001_fantasy_autumn_cat",
  "prompts": [
    {
      "name": "260727_arti_0001_01_fluffy_tabby_lantern",
      "pos": "An ultra-detailed..."
    }
  ]
}
```

### 4) Array of Groups JSON
```json
{
  "groups": [
    {
      "group_name": "260727_arti_0001_fantasy_autumn_cat",
      "prompts": [...]
    },
    {
      "group_name": "260727_arti_0002_cyberpunk_street",
      "prompts": [...]
    }
  ]
}
```

> [!IMPORTANT]
> **Custom Output Field Overrides:**
> If the user prompt explicitly requests modified key names (e.g. `"prompt_text"` instead of `"pos"`, or `"negative"` instead of `"neg"`), apply the requested keys in the output JSON. Do NOT modify the canonical schema reference file.

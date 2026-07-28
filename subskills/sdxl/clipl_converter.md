# Sub-Skill: `sdxl/clipl_converter`

**Target Model:** `SDXL / CLIP L`  
**Function Type:** Prompt Format Converter (Function 3)

---

## 1. Overview

Converts FLUX positive natural-language prompts into SDXL / CLIP L compatible tag-based positive (`pos`) and negative (`neg`) prompts. It accepts **single prompts, array of prompts, single group, or array of prompt groups**, preserving the input wrapper structure while enforcing CLIP L token limits and tag formatting.

---

## 2. Input Structure Flexibility

The converter dynamically detects and processes four input formats:

1. **Single Prompt Object:** `{ "name": "...", "pos": "..." }`
2. **Array of Prompts:** `[ { "name": "...", "pos": "..." }, ... ]`
3. **Single Group Object:** `{ "group_name": "...", "prompts": [...] }`
4. **Array of Groups Object:** `{ "groups": [ { "group_name": "...", "prompts": [...] }, ... ] }`

---

## 3. CLIP L Conversion Rules

### Positive Prompt (`pos`):
- **Tag Structure:** Convert natural prose into concise, comma-separated keywords and visual tags (e.g., `dark fantasy, fluffy cat, bronze lantern, atmospheric lighting, masterpiece`).
- **Token Constraint:** Strictly limit length to **~75 tokens** (standard CLIP L text encoder limit).
- **Core Subject First:** Place primary subject and style tags at the front of the prompt.

### Negative Prompt (`neg`):
- Generate contextual negative tags complementing the positive prompt (e.g., `blurry, lowres, bad anatomy, deformed, photorealistic, worst quality`).

---

## 4. Shared Modules Integration

- [`data_schemas.md`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/data_schemas.md) - Output SDXL schema structure.
- [`chunking_strategy.md`](file:///home/kharma/Downloads/generate%202.07.26/ai-prompt-toolkit/modules/chunking_strategy.md) - Batch conversion strategy for large prompt arrays.

---

## 5. Execution Workflow

1. Read input prompt(s) or JSON file.
2. Determine input structure type (Single, Array, Group, Array of Groups).
3. If array size > 10 items, split execution into chunks using `chunking_strategy.md`.
4. For each prompt item:
   - Extract FLUX positive prose.
   - Convert prose -> CLIP L positive tag list (max 75 tokens).
   - Generate tailored negative prompt tags (`neg`).
   - Retain existing `name` key or assign via `naming_conventions.md`.
5. Re-wrap into original JSON structure and save output file.

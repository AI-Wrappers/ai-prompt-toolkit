# Module: Group Expansion & Variation Resolution

This module provides the shared logic for resolving theme parameters, expanding prompt groups, and maintaining variation quality across target model sub-skills (`flux1` and `sdxl`).

---

## 1. Group Size Resolution

1. Check explicit theme `group-size` property.
2. If absent, check `global-cfg` -> `group-size`.
3. If absent, fallback to default `group-size = 5`.

---

## 2. Variation Resolution & Expansion Workflow

When expanding a theme into a group of $N$ prompts (`group-size = N`):

### Case A: Explicit Variations Provided (Schema 3)
1. Process each variation in the `variations` array sequentially.
2. Resolve missing fields in each variation by pulling from Theme Level -> Global Level -> Defaults.
3. If $N > \text{len(variations)}$, generate $N - \text{len(variations)}$ additional unique variations using the Theme Level `subject`, `composition`, `environment`, and `style`.

### Case B: No Explicit Variations Array (Schema 1 & Schema 2)
1. Take base theme subject / description.
2. Apply mandatory `directive` (if present in Schema 2) as a non-negotiable hard constraint to **every single prompt** in the group.
3. Generate $N$ diverse visual variations by altering:
   - **Composition & Perspective:** Micro/macro framing, camera angle (close-up, medium shot, low angle, wide shot).
   - **Lighting & Atmosphere:** Time of day, ambient lighting accents, weather/environmental interplay.
   - **Action & Micro-details:** Texture details, subtle subject actions, surrounding focal props.

---

## 3. Coherence & Non-Monotony Rules

- **Zero Duplication:** No two prompts in the same group may share identical phrasing or sentence structure.
- **Style Consistency:** All prompts within a group must maintain the core artistic aesthetic (e.g. style preamble or theme `style`).
- **Parameter Alignment:** Always respect resolved aspect ratio and explicit subject boundaries.

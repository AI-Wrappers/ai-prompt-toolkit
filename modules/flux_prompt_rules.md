# Module: FLUX Prompting Rules & Best Practices

This module synthesizes the prompt engineering rules from `flux_prompt_agent.md` and the BFL FLUX Best Practices guide (`.agents/skills/flux-best-practices/`). It serves as the authoritative standard for generating high-quality FLUX prompts across all `flux1` sub-skills.

---

## 1. Core Principles & Language Rules

1. **Natural Language Prose over Keywords:**
   - Write in flowing, natural English sentences (prose).
   - **STRICTLY AVOID** tag salads or `Key: Value` endings (e.g. do NOT write `Colors: orange. Lighting: rim`). Weave all attributes naturally into sentences.
2. **NO Quality Buzzwords:**
   - **Do NOT use** abstract buzzwords (e.g., `hyperrealistic`, `8k`, `300 DPI`, `commercial quality`, `ultra sharp`, `photorealistic`). The T5 text encoder ignores these or attempts to render them as physical text in the image.
3. **No Weight Syntax:**
   - FLUX does not support prompt weights like `(word:1.2)` or `(word)++`. Use natural emphasis phrases instead (e.g., *"with emphasis on..."*, *"focusing on..."*).
4. **No "White Background" (Dev Blur Fix):**
   - Asking for a *"white background"* in FLUX.1 [dev] causes blurriness. Instead, use *"solid light gray background"*, *"clean off-white backdrop"*, or *"isolated on a uniform light gray studio backdrop"*.

---

## 2. Dual-Encoder Rule & 77-Token Front-Loading

FLUX uses a dual text encoder system:
- **CLIP L (ViT-L/14):** Strict maximum of **77 tokens**. Content beyond 77 tokens is **truncated** by CLIP L.
- **T5-XXL:** Reads up to 256/512 tokens for complex details and background.

### Restructuring Formula:
$$\text{[0 - 77 Tokens: Subject + Core Composition + Style + Tech Specs]} \;\longrightarrow\; \text{[Tail: Micro-details + Atmosphere + Background]}$$

1. **Front-load the core subject & text:** Make sure the main character/object, shot type, and quoted text appear in the first 25–40 tokens.
2. **Layer Hierarchically:** Move from subject $\to$ foreground $\to$ background.

---

## 3. Replacement Strategy (Working Without Negative Prompts)

Most FLUX models do not support negative prompts. AI models ignore negations (e.g., *"a person without glasses"* generates glasses).

Use **Positive Replacement Alternatives**:

| Desired Exclusion | Positive Alternative Phrase |
| :--- | :--- |
| No people | `empty`, `deserted`, `solitary`, `uninhibited` |
| No text | `clean unmarked surfaces`, `blank`, `unbranded` |
| No clothes | `bare skin`, `natural artistic form` |
| No color | `monochrome`, `black and white film`, `grayscale` |
| No modern items | `period-accurate`, `historical`, `traditional` |
| No background | `isolated on a solid light gray background` |

---

## 4. Precision Hex Color Prompting (`#RRGGBB`)

FLUX supports hex color codes for exact color matching and brand consistency.

### Rules for Hex Colors:
1. **Always pair Hex Code with Color Name:** Never write `#2C3E50` alone; write `#2C3E50 (dark blue-gray)`.
2. **Use Signal Keywords:** `color #02eb3c`, `hex #edfa3c`, `in #FF5733`, `using color code #3498DB`.
3. **Associate with Specific Objects:** `"walls in #F5F5F5 (warm white)", "accent pillow in #E74C3C (vibrant red)"`.
4. **Limit Palette:** Use 3–5 hex colors maximum per prompt.
5. **Gradients:** `"gradient starting from color #FF6B6B (coral) to #4ECDC4 (teal)"`.

---

## 5. Typography & Text Rendering

FLUX renders text accurately when prompted using this 3-step method:

1. **Quotation Marks:** Always enclose exact text in double quotes: `"TODAY'S SPECIAL"`.
2. **Placement & Hierarchy:** Specify exact position (`centered in storefront window`, `large headline at top above small subtext`).
3. **Font Style & Typography:**
   - **Sans-Serif:** `bold geometric sans-serif`, `condensed grotesque typeface`, `Swiss modernist`.
   - **Serif:** `high-contrast Didone serif`, `classic art deco serif masthead`.
   - **Script/Handwritten:** `flowing calligraphic script with flourishes`, `connected brush script`, `sketchy pencil handwriting`.
   - **Display/Monospace:** `retro 1970s bubble letters`, `distressed concert poster lettering`, `terminal monospace`.
4. **Text Effects:**
   - *Neon:* `glowing pink neon sign spelling "OPEN 24/7" with blue tube outline and slight reflection`.
   - *3D/Metallic:* `"GOLD" in raised 3D metallic gold letters with realistic reflections`.
   - *Embossed/Gradient:* `"PREMIUM" embossed into leather`, `"SUMMER" with gradient fill from #FF6B6B to #4ECDC4`.
5. **Front-Load Text:** Place text descriptions in the first 30 tokens for maximum accuracy.

---

## 6. Advanced Camera, Lighting, & Materials

### Photography & Optics
- **Camera Bodies:** `shot on Hasselblad X2D` (medium format detail), `shot on Leica M10` (rangefinder tonality), `shot on Sony A7IV`, `shot on 35mm Kodak Portra 400 film`.
- **Lenses & Aperture:** `85mm f/1.4` (creamy bokeh portrait), `24mm f/2.8` (environmental wide angle), `tilt-shift lens` (miniature or architectural precision), `macro lens` (extreme micro detail).

### Lighting Techniques
- **Portrait:** `Rembrandt lighting` (45° key light with triangle shadow on cheek), `Butterfly lighting`, `Split lighting`, `Loop lighting`.
- **Atmospheric:** `Volumetric light rays filtering through fog/dust`, `rim lighting creating edge glow`, `warm golden hour sunlight`, `cool blue hour ambient light`.

### Transparent & See-Through Materials
- Explicitly state placement and light interaction: `"Neon sign visible through a rain-soaked glass terrarium, creating subtle distortion and colorful reflections"`.
- Use effects like `floating dust motes`, `volumetric haze`, or `subtle lens flare`.

# 🚀 AI Prompt Toolkit (`ai-prompt-toolkit`)

[ **English** | [Українська](#-інструкція-українською-мовою) ]

---

# 🌐 English Documentation

`ai-prompt-toolkit` is a powerful multi-skill toolkit for generating, structuring, token-budgeting, and converting AI image prompts for downstream GenAI models (**FLUX.1** and **SDXL / CLIP L**).

It bridges **deterministic Python automation** (YAML parsing, token counting via `tiktoken`, naming validation, output chunk merging) with **creative AI prompt engineering** to produce aesthetically rich and precise prompts.

---

## ⚡ Installation & Zero-Setup

### 1. Install via `npx skills` CLI (Recommended)
You can install this skill directly into your agent workspace using `npx skills`:

```bash
npx skills add AI-Wrappers/ai-prompt-toolkit
```

### 2. Manual / Git Clone Installation
Alternatively, clone or copy this repository into your `.agents/skills/` directory:

```bash
git clone https://github.com/AI-Wrappers/ai-prompt-toolkit.git .agents/skills/ai-prompt-toolkit
```

### 💡 Zero-Setup Execution (`uv` Auto-Environment)
- **No Manual Build Required:** When running scripts for the first time via `uv run python scripts/...`, `uv` **automatically creates the `.venv` and installs required packages (`pyyaml`, `tiktoken`, `rich`) in ~1 second**.
- **No `uv`? No Problem:** If `uv` is not installed, all scripts automatically fallback to standard `python3` using built-in standard library utilities and BPE token estimation.

---

## 🌟 Key Features

1. **FLUX.1 Prompt Generation (Single & Group Prompts):**
   - Natural prose generation adhering to FLUX prompt engineering standards.
   - **77-Token CLIP L Front-Loading:** The first 77 tokens prioritize the main subject, composition, optics, and quoted text; fine micro-details and atmosphere follow in the prompt tail for T5-XXL.
   - **Precision Hex Colors:** Color palette specification using `#RRGGBB (color name)` syntax.
   - **Advanced Typography:** Support for exact quoted text `"TEXT"`, font style categories, placement, and 3D/neon effects.
   - **Positive Replacement Strategy:** Replaces negative prompts with positive descriptive alternatives (e.g. `deserted` instead of `no people`, `solid light gray` instead of `white background`).

2. **SDXL / CLIP L Format Converter:**
   - Converts natural language FLUX prose into tag-based positive (`pos`) prompts limited to **~75 CLIP tokens**.
   - Generates complementary negative prompt tags (`neg`).
   - Supports 4 input/output formats: Single Prompt, Array of Prompts, Single Group, or Array of Groups.

3. **Flexible 3-Schema Input YAML Parsing:**
   - **Schema 1 (Scalar):** Simple single-line theme strings.
   - **Schema 2 (Descriptive):** Themes with hard constraints (`directive`) and detailed descriptions.
   - **Schema 3 (Detailed Hierarchical):** Full control over `group-size`, `aspect_ratio`, `subject`, `composition`, `environment`, `style`, and individual `variations`.

4. **Cascading Inheritance Rules:**
   $$\text{Variation Level} \longrightarrow \text{Theme Level} \longrightarrow \text{Global Level (global-cfg)} \longrightarrow \text{Default Values}$$

5. **Strict Naming Standard:**
   $$\text{Group: } <yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<name>$$
   $$\text{Prompt: } <yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<prompt\_num>\_<name>$$

6. **Dynamic Prompt Budgeting & Chunking:**
   - Token counting using `tiktoken (cl100k_base)` to calculate output budgets and partition themes into optimal chunks to prevent model output truncation.

---

## 📂 Directory Structure

```
ai-prompt-toolkit/
├── SKILL.md                          # Main Skill entry point & AI router
├── README.md                         # Bilingual User Guide & Documentation (this file)
├── pyproject.toml                    # UV environment configuration (pyyaml, tiktoken, rich)
├── .gitignore                        # Environment & temp file exclusions
├── modules/                          # Reusable instruction modules
│   ├── flux_prompt_rules.md         # FLUX prompting standard (77-token, hex colors, typography)
│   ├── data_schemas.md              # Cascading rules & JSON specs
│   ├── naming_conventions.md        # Naming formulas
│   ├── group_processing.md          # Group expansion & variation rules
│   └── chunking_strategy.md         # Dynamic token budget chunking
├── subskills/                        # Model-segregated sub-skills
│   ├── flux1/                       # FLUX.1 pipeline (single_prompt.md, group_prompts.md)
│   └── sdxl/                        # SDXL pipeline (clipl_converter.md)
├── scripts/                          # Deterministic Python scripts
│   ├── run_toolkit.py               # Master CLI orchestrator
│   ├── token_calculator.py          # Tokenizer & token budget calculator
│   ├── theme_parser.py              # YAML parser & cascading resolver
│   ├── name_formatter.py            # Naming engine & validator
│   ├── json_merger.py               # JSON chunk accumulator & re-indexer
│   └── clipl_tagger.py              # FLUX to CLIP L tag converter
├── schemas/                          # Flexible JSON Schemas for validation
│   ├── input_theme_schema.json      # Schema for input YAML theme files
│   └── output_prompt_schema.json     # Schema for generated prompt JSON files
└── examples/                         # Reference input & output files
    ├── input_themes_example.yaml    # Example input YAML themes
    └── output_prompts_example.json   # Example generated JSON output
```

---

## 💬 Usage via AI Agent

Trigger the skill using natural language:

- **Generate FLUX.1 Prompt Groups:**
  > *"Generate FLUX.1 prompt groups from input_themes.yaml using owner prefix arti"*
- **Generate Single FLUX.1 Prompt:**
  > *"Generate a single FLUX.1 prompt for a cyberpunk cat with max 150 tokens"*
- **Convert Prompts to CLIP L:**
  > *"Adapt these FLUX prompts into CLIP L format"*

---

## 🛠️ CLI Execution (Developers)

Run commands using `uv` via the master orchestrator `run_toolkit.py`:

```bash
# 1. Parse & resolve YAML theme cascading rules:
uv run python scripts/run_toolkit.py parse examples/input_themes_example.yaml

# 2. Compute exact tiktoken budget & optimal chunking plan:
uv run python scripts/run_toolkit.py budget examples/input_themes_example.yaml

# 3. Format & validate group/item naming in JSON output:
uv run python scripts/run_toolkit.py fix-names examples/output_prompts_example.json --owner arti --date 260728

# 4. Convert FLUX JSON prompts into SDXL / CLIP L format:
uv run python scripts/run_toolkit.py convert examples/output_prompts_example.json --output clipl_output.json

# 5. Merge multiple chunk JSON files into final output:
uv run python scripts/run_toolkit.py merge chunk1.json chunk2.json --owner arti --output final.json
```

---

<br>

---

# 🇺🇦 Інструкція українською мовою

`ai-prompt-toolkit` — це мульти-скіл та інструментарій для розширення можливостей генерації, структурування та конвертації промптів для моделей зображень (**FLUX.1** та **SDXL / CLIP L**).

Він поєднує **детерміновану роботу Python-скриптів** (парсинг YAML, токенізація через `tiktoken`, перевірка іменування, об'єднання чанків) та **творчі можливості штучного інтелекту** для створення точних промптів.

---

## ⚡ Встановлення та Zero-Setup

### 1. Встановлення через CLI `npx skills` (Рекомендовано)
Скіл можна додати у ваш робочий простір прямо через `npx skills`:

```bash
npx skills add AI-Wrappers/ai-prompt-toolkit
```

### 2. Встановлення вручну / Git Clone
Або склонуйте/скопіюйте репозиторій у папку `.agents/skills/`:

```bash
git clone https://github.com/AI-Wrappers/ai-prompt-toolkit.git .agents/skills/ai-prompt-toolkit
```

### 💡 Авто-розгортання без збірки (Zero-Setup `uv`)
- **Ручна збірка не потрібна:** Під час першого виклику будь-якого скрипта через `uv run python scripts/...`, інструмент `uv` **автоматично розгортає віртуальне середовище `.venv` та підтягує залежності (`pyyaml`, `tiktoken`, `rich`) за 1 секунду**.
- **Якщо `uv` відсутній:** Якщо у вашій системі немає `uv`, усі скрипти автоматично перемикаються на стандартний `python3` з вбудованим BPE-алгоритмом.

---

## 🌟 Основні можливості

1. **Генерація FLUX.1 промптів (Поодинокі та Групи):**
   - **Правило 77 токенів CLIP L:** Перші 77 токенів фокусуються на суб'єкті, ракурсі, оптиці та тексті; хвіст промпту виділяється під деталі та атмосферу для T5-XXL.
   - **Точні HEX-кольори:** Формат палітри `#RRGGBB (color name)`.
   - **Детальна типографіка:** Текст у лапках `"TEXT"`, стилі шрифтів, позиціонування та 3D/неонові ефекти.
   - **Позитивна заміна:** Заміна негативних промптів позитивними альтернативами (наприклад, `deserted` замість `no people`, `solid light gray` замість `white background`).

2. **Конвертер у формат SDXL / CLIP L:**
   - Перетворення прози у список тегів з лімітом **~75 токенів**.
   - Формування негативного промпта (`neg`).
   - Підтримка 4 форматів: поодинокий промпт, масив промптів, одна група або масив груп.

3. **Підтримка 3 схем вхідних файлів YAML:**
   - **Схема 1 (Скалярна):** Рядкові теми.
   - **Схема 2 (Описова):** Теми з жорстким обмеженням (`directive`) та деталями.
   - **Схема 3 (Детальна):** Повний контроль над `group-size`, `aspect_ratio`, `subject`, `composition`, `environment`, `style` та `variations`.

4. **Каскадне успадкування:**
   $$\text{Variation Level} \longrightarrow \text{Theme Level} \longrightarrow \text{Global Level (global-cfg)} \longrightarrow \text{Default Values}$$

5. **Стандарт Суворого Іменування:**
   $$\text{Група: } <yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<slug>$$
   $$\text{Промпт: } <yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<prompt\_num>\_<slug>$$

6. **Пакетне токен-чанкування:**
   - Розрахунок токенів через `tiktoken` для захисту від обриву відповіді ШІ.

---

## 💬 Як користуватися через ШІ-Агента

- **Генерація груп для Flux 1:**
  > *"Згенеруй промпти за файлом themes.yaml для flux1 для префікса arti"*
- **Генерація одиночного промпта:**
  > *"Згенеруй одиночний промпт для flux1 на тему кіберпанк кота з обмеженням 150 токенів"*
- **Конвертація у CLIP L:**
  > *"Адаптуй ці згенеровані промпти у формат CLIP L"*

---

## 🛠️ CLI Команди (Розробка)

```bash
# 1. Розпарсити YAML-файл тем:
uv run python scripts/run_toolkit.py parse examples/input_themes_example.yaml

# 2. Розрахувати токен-бюджет через tiktoken:
uv run python scripts/run_toolkit.py budget examples/input_themes_example.yaml

# 3. Перевірити та відформатувати іменування у JSON:
uv run python scripts/run_toolkit.py fix-names examples/output_prompts_example.json --owner arti --date 260728

# 4. Конвертувати промпти Flux у CLIP L:
uv run python scripts/run_toolkit.py convert examples/output_prompts_example.json --output clipl_output.json

# 5. Об'єднати декілька чанків JSON:
uv run python scripts/run_toolkit.py merge chunk1.json chunk2.json --owner arti --output final_prompts.json
```

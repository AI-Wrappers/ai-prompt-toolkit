# Module: Naming Conventions Standard

This module defines the mandatory naming format for generated groups and prompts across all sub-skills in `ai-prompt-toolkit`.

---

## 1. Primary Naming Formula

All generated groups and prompt identifiers must adhere strictly to the following formula:

$$\text{<yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<name>}$$

### Parameters Breakdown

1. **`yyyymmdd` (6 digits):**
   - Represents the current date in 6-digit `YYMMDD` format (e.g., `260727` for July 27, 2026).
   - If not specified by user prompt, use current date.

2. **`ownerPrefix` (string):**
   - The prefix passed in the user prompt (e.g., `arti`, `lilea`, `user`).
   - Lowercase alphanumeric characters only, no spaces or special characters.

3. **`group_number` (4 digits, zero-padded):**
   - 4-digit zero-padded integer starting from `0001` (e.g., `0001`, `0002`, `0042`, `0105`).
   - Increments monotonically for each theme/group processed in a single run or across continuous batches.

4. **`name` (slug string):**
   - Concise, lowercased, underscore-separated theme descriptor (e.g., `cyberpunk_street`, `fantasy_autumn_cat`).
   - If `name: _` in input YAML, the AI generates a succinct 2-4 word English slug representing the main theme concept.

---

## 2. In-Group Prompt Item Naming

For individual prompt items nested within a group (`prompts` array):

$$\text{<yyyymmdd>\_<ownerPrefix>\_<group\_number>\_<prompt\_num>\_<item\_name>}$$

- **`prompt_num` (2 digits, zero-padded):** 2-digit zero-padded index inside the group starting from `01` (e.g., `01`, `02`, `05`, `25`).
- **`item_name`:** Concise slug describing the specific subject or variation of that prompt.

### Concrete Examples

#### Group Identifier:
`260727_arti_0001_fantasy_autumn_cat`

#### Prompts inside Group `0001`:
1. `260727_arti_0001_01_fluffy_tabby_lantern`
2. `260727_arti_0001_02_special_cyber_cat`
3. `260727_arti_0001_03_cat_in_autumn_leaves`

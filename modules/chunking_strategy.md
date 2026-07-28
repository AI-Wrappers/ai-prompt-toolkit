# Module: Large-Array Chunking & Prompt Budgeting

This module details the dynamic chunked execution strategy for processing large input theme sets or prompt arrays without context degradation, truncation, or hallucinations.

---

## 1. Distinction: `group-size` vs. `chunk-size`

- **`group-size` (YAML parameter):** Defines the number of output prompt variations to generate *inside a single theme group* (e.g. `group-size: 5` or `group-size: 25`).
- **Chunk Size / Batching (Execution parameter):** Defines how many themes/prompts the LLM processes in a single turn.

---

## 2. Dynamic Prompt Budget Chunking

Rather than fixed theme counts, batching is calculated dynamically based on the **total target generated prompt count per turn**:

1. **Target Prompt Budget Per Turn:** ~**20 to 30 generated prompts** max per response turn.
2. **Dynamic Adjustment Examples:**
   - If themes have `group-size = 5`: A chunk will contain **4–5 themes** ($5 \times 5 = 25$ prompts).
   - If a theme has `group-size = 25`: A chunk will contain **1 theme** ($1 \times 25 = 25$ prompts).
   - If themes are scalar (`group-size = 1`): A chunk will contain **20–25 themes** ($25 \times 1 = 25$ prompts).

---

## 3. Chunk Execution Lifecycle

```
Input File (YAML / JSON)
        │
        ▼
   [ Chunk 1: Budget <= 25 Prompts ]  ──► Generate Prompts ──► Append to JSON (Group 0001..)
        │
        ▼
   [ Chunk 2: Budget <= 25 Prompts ]  ──► Generate Prompts ──► Append to JSON (Group 0005..)
        │
        ▼
   [ Chunk N: Remaining Budget ]       ──► Generate Prompts ──► Finalize Output JSON via json_merger.py
```

---

## 4. Execution Verification Checklist

- [ ] `group-size` inside each theme dictates prompt output length for that group.
- [ ] Chunking splits themes dynamically so no single response turn exceeds ~25–30 prompts.
- [ ] Group numbers are strictly zero-padded and continuous (`0001`, `0002`, `0003`...) across chunk boundaries via `json_merger.py`.

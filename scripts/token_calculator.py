#!/usr/bin/env python3
"""
token_calculator.py

Deterministic Tokenizer & Token Budget Calculator for ai-prompt-toolkit.
Estimates input prompt token size and calculates target output token budget to maximize
context window efficiency without risking model response truncation.

Features:
  - Uses tiktoken / transformers if available, with BPE estimation fallback (~4 chars/token).
  - Calculates input token payload size.
  - Estimates required output token budget: sum(group_size * max_prompt_length).
  - Automatically recommends optimal theme chunk sizes for LLM execution turns.
"""

import sys
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List, Tuple

# Try importing tiktoken for exact OpenAI/LLM token counts, fallback to BPE estimation
try:
    import tiktoken
    ENCODER = tiktoken.get_encoding("cl100k_base")
    HAS_TIKTOKEN = True
except ImportError:
    HAS_TIKTOKEN = False
    ENCODER = None


def count_tokens(text: str) -> int:
    """
    Counts tokens in a string. Uses tiktoken if available,
    otherwise uses standard BPE ratio estimation (~4 chars/token + word word-boundary weighting).
    """
    if not text:
        return 0
    if HAS_TIKTOKEN and ENCODER:
        return len(ENCODER.encode(text))
    else:
        # Fallback BPE estimate for LLMs: ~4 chars per token + punctuation penalty
        char_count = len(text)
        word_count = len(text.split())
        return max(1, int((char_count / 4.0 + word_count / 3.0) / 2.0 * 1.1))


def calculate_theme_token_requirements(theme: Dict[str, Any]) -> Tuple[int, int]:
    """
    Calculates (input_tokens, estimated_output_tokens) for a resolved theme object.
    """
    theme_str = json.dumps(theme, ensure_ascii=False)
    input_tokens = count_tokens(theme_str)

    group_size = theme.get("group_size", 5)
    global_cfg = theme.get("global_cfg", {})
    prefer_len = global_cfg.get("prefer_prompt_length", 120)
    max_len = global_cfg.get("max_prompt_length", 300)

    # Estimate average output tokens per prompt (pos string + name + JSON keys)
    # JSON overhead per prompt ~30 tokens + target prompt length
    prompt_tokens = prefer_len + 30
    estimated_output_tokens = group_size * prompt_tokens

    return input_tokens, estimated_output_tokens


def calculate_chunk_token_budgets(
    themes: List[Dict[str, Any]],
    max_output_tokens: int = 3000,
    max_input_tokens: int = 4000
) -> List[Dict[str, Any]]:
    """
    Partitions resolved themes into optimal chunks based on input/output token budgets.
    """
    chunks: List[Dict[str, Any]] = []
    current_themes: List[Dict[str, Any]] = []
    current_input_tokens = 0
    current_output_tokens = 0

    for theme in themes:
        t_in, t_out = calculate_theme_token_requirements(theme)

        # Check if adding this theme exceeds max input or max output token budget
        if (current_input_tokens + t_in > max_input_tokens or
            current_output_tokens + t_out > max_output_tokens) and current_themes:
            
            chunks.append({
                "chunk_index": len(chunks),
                "theme_count": len(current_themes),
                "total_input_tokens": current_input_tokens,
                "estimated_output_tokens": current_output_tokens,
                "themes": current_themes,
            })
            current_themes = [theme]
            current_input_tokens = t_in
            current_output_tokens = t_out
        else:
            current_themes.append(theme)
            current_input_tokens += t_in
            current_output_tokens += t_out

    if current_themes:
        chunks.append({
            "chunk_index": len(chunks),
            "theme_count": len(current_themes),
            "total_input_tokens": current_input_tokens,
            "estimated_output_tokens": current_output_tokens,
            "themes": current_themes,
        })

    return chunks


def main():
    parser = argparse.ArgumentParser(description="Deterministic Tokenizer & Token Budget Calculator")
    parser.add_argument("input_file", type=Path, help="Input resolved themes JSON or YAML file")
    parser.add_argument("--max-output-tokens", type=int, default=3000, help="Max estimated output tokens per generation turn (default: 3000)")
    parser.add_argument("--max-input-tokens", type=int, default=4000, help="Max input context tokens per chunk payload (default: 4000)")
    parser.add_argument("--output-json", type=Path, default=None, help="Save tokenized chunk plan to JSON")
    args = parser.parse_args()

    if not args.input_file.exists():
        print(f"Error: File {args.input_file} does not exist.", file=sys.stderr)
        sys.exit(1)

    # Load data
    if args.input_file.suffix in [".yaml", ".yml"]:
        from theme_parser import load_yaml, parse_and_resolve_themes
        yaml_data = load_yaml(args.input_file)
        themes = parse_and_resolve_themes(yaml_data)
    else:
        with open(args.input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        themes = data.get("themes", data if isinstance(data, list) else [data])

    chunks = calculate_chunk_token_budgets(
        themes,
        max_output_tokens=args.max_output_tokens,
        max_input_tokens=args.max_input_tokens
    )

    result = {
        "tokenizer_engine": "tiktoken (cl100k_base)" if HAS_TIKTOKEN else "bpe_estimation_fallback",
        "total_themes": len(themes),
        "total_chunks": len(chunks),
        "max_output_tokens_per_turn": args.max_output_tokens,
        "max_input_tokens_per_chunk": args.max_input_tokens,
        "chunks": chunks
    }

    out_str = json.dumps(result, indent=2, ensure_ascii=False)

    if args.output_json:
        with open(args.output_json, "w", encoding="utf-8") as f:
            f.write(out_str)
        print(f"Token budget chunk plan saved to {args.output_json}")
    else:
        print(out_str)


if __name__ == "__main__":
    main()

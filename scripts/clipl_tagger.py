#!/usr/bin/env python3
"""
clipl_tagger.py

Deterministic CLIP L converter script for ai-prompt-toolkit.
Converts FLUX prose prompts into SDXL / CLIP L tag-based positive ('pos') and negative ('neg') prompts.
Handles:
  - Single Prompt JSON
  - Array of Prompts JSON
  - Single Group JSON
  - Array of Groups JSON

Features:
  - Tag extraction: strips prose fillers, splits into comma-separated tags.
  - Token constraint: enforces max 75 CLIP tokens.
  - Tailored negative prompt generation.
"""

import sys
import re
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List, Union

DEFAULT_NEG_PROMPT = "blurry, lowres, bad anatomy, deformed, extra limbs, photorealistic, worst quality, watermark, signature"

# Common prose filler words to remove or simplify when converting to tags
STOP_WORDS = {
    "a", "an", "the", "of", "and", "in", "on", "at", "to", "for", "with",
    "by", "about", "against", "between", "into", "through", "during",
    "before", "after", "above", "below", "from", "up", "down", "is",
    "are", "was", "were", "be", "been", "being", "have", "has", "had",
    "showing", "depicting", "featuring", "rendered", "painted", "shot"
}


def prose_to_clipl_tags(prose: str, max_tokens: int = 75) -> str:
    """
    Converts a natural language prose prompt into comma-separated CLIP L tags,
    respecting a maximum token budget (approx 75 tokens).
    """
    # Clean string and split by clauses or commas
    cleaned = re.sub(r"[\r\n\t]+", " ", prose)
    clauses = [c.strip() for c in re.split(r"[,;.]+", cleaned) if c.strip()]

    tags: List[str] = []
    current_token_count = 0

    for clause in clauses:
        # Split clause into words
        words = clause.split()
        if not words:
            continue

        # Filter out leading filler words if clause is purely descriptive
        meaningful = [w for w in words if w.lower() not in STOP_WORDS or len(words) <= 3]
        if not meaningful:
            meaningful = words

        tag_str = " ".join(meaningful)
        # Rough token approximation (1.3 tokens per word)
        tag_tokens = max(1, int(len(tag_str.split()) * 1.3))

        if current_token_count + tag_tokens > max_tokens:
            break

        tags.append(tag_str)
        current_token_count += tag_tokens

    return ", ".join(tags) or prose[:150]


def convert_prompt_item(item: Dict[str, Any], default_neg: str = DEFAULT_NEG_PROMPT) -> Dict[str, Any]:
    """Converts a single prompt object to SDXL / CLIP L format (adds/updates 'pos' and 'neg')."""
    converted = item.copy()
    raw_pos = item.get("pos", item.get("prompt", ""))
    
    if raw_pos:
        converted["pos"] = prose_to_clipl_tags(raw_pos)

    if "neg" not in converted or not converted["neg"]:
        converted["neg"] = default_neg

    return converted


def convert_structure(
    data: Union[Dict[str, Any], List[Any]], default_neg: str = DEFAULT_NEG_PROMPT
) -> Union[Dict[str, Any], List[Any]]:
    """Recursively converts single prompt, array of prompts, single group, or array of groups."""
    if isinstance(data, list):
        return [convert_structure(element, default_neg) for element in data]

    elif isinstance(data, dict):
        # Case 1: Array of Groups JSON
        if "groups" in data and isinstance(data["groups"], list):
            return {
                "groups": [
                    {
                        "group_name": grp.get("group_name", "group"),
                        "prompts": [convert_prompt_item(p, default_neg) for p in grp.get("prompts", [])]
                    }
                    if isinstance(grp, dict) else grp
                    for grp in data["groups"]
                ]
            }

        # Case 2: Single Group JSON
        elif "group_name" in data and "prompts" in data:
            return {
                "group_name": data["group_name"],
                "prompts": [convert_prompt_item(p, default_neg) for p in data.get("prompts", [])]
            }

        # Case 3: Single Prompt JSON
        elif "pos" in data or "name" in data:
            return convert_prompt_item(data, default_neg)

    return data


def main():
    parser = argparse.ArgumentParser(description="Deterministic CLIP L Converter & Tag Extractor")
    parser.add_argument("input_json", type=Path, help="Input JSON file with FLUX prompts")
    parser.add_argument("--output-json", type=Path, default=None, help="Output destination JSON file")
    parser.add_argument("--neg-prompt", type=str, default=DEFAULT_NEG_PROMPT, help="Default negative prompt tags")
    args = parser.parse_args()

    if not args.input_json.exists():
        print(f"Error: {args.input_json} does not exist.", file=sys.stderr)
        sys.exit(1)

    with open(args.input_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    converted = convert_structure(data, default_neg=args.neg_prompt)
    out_str = json.dumps(converted, indent=2, ensure_ascii=False)

    if args.output_json:
        with open(args.output_json, "w", encoding="utf-8") as f:
            f.write(out_str)
        print(f"Converted CLIP L JSON saved to {args.output_json}")
    else:
        print(out_str)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
theme_parser.py

Deterministic YAML parser and cascading parameter resolver for ai-prompt-toolkit.
Handles 3 input theme schemas:
  - Schema 1: Scalar string theme
  - Schema 2: Simple theme with 'theme', 'directive', 'description', 'name: _'
  - Schema 3: Detailed theme with 'group-size', 'aspect_ratio', 'subject', 'variations', etc.

Cascading Priority:
  Variation Level -> Theme Level -> Global Level (global-cfg) -> Defaults

Chunking Strategy:
  - 'group-size' defines the number of prompt variations to generate INSIDE each theme group.
  - Chunking for LLM batching can be split by number of themes OR by total target prompt count per batch
    (e.g., max 25-30 prompts per generation turn to prevent output truncation).
"""

import sys
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List, Optional

try:
    import yaml
except ImportError:
    print("Error: PyYAML is required. Run 'pip install pyyaml'.", file=sys.stderr)
    sys.exit(1)

DEFAULT_GLOBAL_CFG = {
    "group-size": 5,
    "aspect_ratio": "1:1",
    "composition": None,
    "environment": None,
    "style": "",
    "style-preambula-weight": 0.0,
    "base-model": "flux.1-dev",
    "min_prompt_length": 77,
    "prefer_prompt_length": 120,
    "max_prompt_length": 300,
}


def load_yaml(file_path: Path) -> Dict[str, Any]:
    """Loads and returns YAML file contents as dict."""
    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"Invalid YAML structure in {file_path}. Expected top-level dict.")
    return data


def resolve_global_config(raw_cfg: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Merges raw global-cfg block with default global config values."""
    merged = DEFAULT_GLOBAL_CFG.copy()
    if raw_cfg and isinstance(raw_cfg, dict):
        for k, v in raw_cfg.items():
            if v is not None:
                merged[k] = v
    return merged


def slugify(text: str) -> str:
    """Converts a string title into a clean underscore-separated slug."""
    import re
    cleaned = re.sub(r"[^\w\s-]", "", str(text).lower())
    slug = re.sub(r"[-\s]+", "_", cleaned).strip("_")
    return slug or "theme"


def parse_and_resolve_themes(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Parses themes array from YAML data and resolves cascading parameters for each theme.
    Returns list of fully resolved theme dicts.
    """
    raw_global = data.get("global-cfg", {})
    global_cfg = resolve_global_config(raw_global)
    raw_themes = data.get("themes", [])

    if not isinstance(raw_themes, list):
        raise ValueError("'themes' top-level element must be a list.")

    resolved_themes: List[Dict[str, Any]] = []

    for index, raw_theme in enumerate(raw_themes):
        # Schema 1: Scalar String
        if isinstance(raw_theme, str):
            theme_obj = {
                "id": index + 1,
                "schema_type": 1,
                "name": slugify(raw_theme[:30]),
                "theme_title": raw_theme,
                "directive": None,
                "description": raw_theme,
                "group_size": global_cfg["group-size"],
                "aspect_ratio": global_cfg["aspect_ratio"],
                "composition": global_cfg["composition"],
                "environment": global_cfg["environment"],
                "style": global_cfg["style"],
                "variations": [],
                "global_cfg": global_cfg,
            }

        # Schema 2 or 3: Dict Object
        elif isinstance(raw_theme, dict):
            name_val = raw_theme.get("name")
            theme_title = raw_theme.get("theme") or (name_val if name_val != "_" else "theme")
            
            has_variations = "variations" in raw_theme and isinstance(raw_theme["variations"], list)
            schema_type = 3 if has_variations else 2

            group_size = raw_theme.get("group-size", global_cfg["group-size"])
            aspect_ratio = raw_theme.get("aspect_ratio", global_cfg["aspect_ratio"])
            composition = raw_theme.get("composition", global_cfg["composition"])
            environment = raw_theme.get("environment", global_cfg["environment"])
            style = raw_theme.get("style", global_cfg["style"])
            subject = raw_theme.get("subject")
            directive = raw_theme.get("directive")
            description = raw_theme.get("description", "")

            resolved_variations = []
            if has_variations:
                for var_idx, var in enumerate(raw_theme["variations"]):
                    if isinstance(var, dict):
                        resolved_var = {
                            "variation_id": var_idx + 1,
                            "subject": var.get("subject", subject),
                            "aspect_ratio": var.get("aspect_ratio", aspect_ratio),
                            "composition": var.get("composition", composition),
                            "environment": var.get("environment", environment),
                            "style": var.get("style", style),
                        }
                        resolved_variations.append(resolved_var)

            theme_obj = {
                "id": index + 1,
                "schema_type": schema_type,
                "name": "_" if name_val == "_" else (slugify(str(name_val)) if name_val else slugify(str(theme_title))),
                "theme_title": theme_title,
                "directive": directive,
                "description": description,
                "group_size": group_size,
                "aspect_ratio": aspect_ratio,
                "composition": composition,
                "environment": environment,
                "style": style,
                "subject": subject,
                "variations": resolved_variations,
                "global_cfg": global_cfg,
            }
        else:
            continue

        resolved_themes.append(theme_obj)

    return resolved_themes


def chunk_themes_by_prompt_budget(themes: List[Dict[str, Any]], max_prompts_per_chunk: int = 25) -> List[List[Dict[str, Any]]]:
    """
    Dynamically chunks themes based on total expected prompts (group-size).
    Guarantees that no chunk exceeds max_prompts_per_chunk (unless a single theme group-size is larger).
    """
    chunks: List[List[Dict[str, Any]]] = []
    current_chunk: List[Dict[str, Any]] = []
    current_prompt_count = 0

    for theme in themes:
        g_size = theme.get("group_size", 5)

        # If adding this theme exceeds budget and current chunk is non-empty, start a new chunk
        if current_prompt_count + g_size > max_prompts_per_chunk and current_chunk:
            chunks.append(current_chunk)
            current_chunk = [theme]
            current_prompt_count = g_size
        else:
            current_chunk.append(theme)
            current_prompt_count += g_size

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def main():
    parser = argparse.ArgumentParser(description="Deterministic Theme Parser & Resolver")
    parser.add_argument("input_yaml", type=Path, help="Path to input YAML file")
    parser.add_argument("--chunk-size", type=int, default=None, help="Fixed number of themes per chunk")
    parser.add_argument("--max-prompts-per-chunk", type=int, default=25, help="Max target generated prompts per chunk turn (default: 25)")
    parser.add_argument("--chunk-index", type=int, default=None, help="Return specific 0-based chunk index")
    parser.add_argument("--output-json", type=Path, default=None, help="Save output resolved themes to JSON")
    args = parser.parse_args()

    if not args.input_yaml.exists():
        print(f"Error: File {args.input_yaml} does not exist.", file=sys.stderr)
        sys.exit(1)

    yaml_data = load_yaml(args.input_yaml)
    resolved = parse_and_resolve_themes(yaml_data)

    if args.chunk_size:
        # Fixed theme count chunking
        chunks = [resolved[i : i + args.chunk_size] for i in range(0, len(resolved), args.chunk_size)]
    else:
        # Dynamic prompt-budget chunking based on group-size
        chunks = chunk_themes_by_prompt_budget(resolved, max_prompts_per_chunk=args.max_prompts_per_chunk)

    if args.chunk_index is not None:
        if 0 <= args.chunk_index < len(chunks):
            result = {"total_chunks": len(chunks), "chunk_index": args.chunk_index, "themes": chunks[args.chunk_index]}
        else:
            print(f"Error: chunk-index {args.chunk_index} out of range (total chunks: {len(chunks)}).", file=sys.stderr)
            sys.exit(1)
    else:
        result = {"total_themes": len(resolved), "total_chunks": len(chunks), "chunks": chunks}

    json_str = json.dumps(result, indent=2, ensure_ascii=False)

    if args.output_json:
        with open(args.output_json, "w", encoding="utf-8") as f:
            f.write(json_str)
        print(f"Resolved themes saved to {args.output_json}")
    else:
        print(json_str)


if __name__ == "__main__":
    main()

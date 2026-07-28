#!/usr/bin/env python3
"""
run_toolkit.py

Master CLI orchestrator for ai-prompt-toolkit.
Provides an end-to-end pipeline CLI command to inspect, parse, token-budget, format, merge, or convert prompts.

Usage Examples:
  1. Inspect & Parse YAML Theme File into Chunks:
     uv run python scripts/run_toolkit.py parse input_themes_example.yaml

  2. Calculate Token Budget & Chunking Plan:
     uv run python scripts/run_toolkit.py budget input_themes_example.yaml

  3. Format & Validate Output JSON Naming:
     uv run python scripts/run_toolkit.py fix-names output.json --owner arti --date 260728

  4. Convert FLUX JSON to SDXL / CLIP L:
     uv run python scripts/run_toolkit.py convert flux_output.json --output clipl_output.json

  5. Merge multiple chunk JSON files:
     uv run python scripts/run_toolkit.py merge chunk1.json chunk2.json --output merged.json --owner arti
"""

import sys
import json
import argparse
from pathlib import Path

# Add scripts directory to sys.path
SCRIPTS_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPTS_DIR))

from theme_parser import load_yaml, parse_and_resolve_themes, chunk_themes_by_prompt_budget
from token_calculator import calculate_chunk_token_budgets
from name_formatter import validate_and_fix_json_names
from json_merger import merge_json_chunks
from clipl_tagger import convert_structure


def command_parse(args):
    """Parses input YAML theme file and outputs resolved themes JSON."""
    data = load_yaml(args.input)
    resolved = parse_and_resolve_themes(data)
    chunks = chunk_themes_by_prompt_budget(resolved, max_prompts_per_chunk=args.max_prompts)
    
    result = {
        "total_themes": len(resolved),
        "total_chunks": len(chunks),
        "max_prompts_per_chunk": args.max_prompts,
        "chunks": chunks
    }
    out_str = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out_str)
        print(f"Parsed themes saved to {args.output}")
    else:
        print(out_str)


def command_budget(args):
    """Calculates token budget & optimal chunking plan for input file."""
    if args.input.suffix in [".yaml", ".yml"]:
        data = load_yaml(args.input)
        themes = parse_and_resolve_themes(data)
    else:
        with open(args.input, "r", encoding="utf-8") as f:
            raw = json.load(f)
        themes = raw.get("themes", raw if isinstance(raw, list) else [raw])

    chunks = calculate_chunk_token_budgets(
        themes,
        max_output_tokens=args.max_output_tokens,
        max_input_tokens=args.max_input_tokens
    )
    result = {
        "total_themes": len(themes),
        "total_chunks": len(chunks),
        "max_output_tokens": args.max_output_tokens,
        "max_input_tokens": args.max_input_tokens,
        "chunks": chunks
    }
    out_str = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out_str)
        print(f"Token budget plan saved to {args.output}")
    else:
        print(out_str)


def command_fix_names(args):
    """Validates and fixes naming in JSON output file according to owner and date."""
    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    fixed = validate_and_fix_json_names(data, owner_prefix=args.owner, date_str=args.date)
    out_str = json.dumps(fixed, indent=2, ensure_ascii=False)
    out_path = args.output or args.input
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_str)
    print(f"Fixed naming saved to {out_path}")


def command_convert(args):
    """Converts FLUX prompts in JSON file to SDXL / CLIP L format."""
    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    converted = convert_structure(data)
    out_str = json.dumps(converted, indent=2, ensure_ascii=False)
    out_path = args.output or args.input
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_str)
    print(f"CLIP L converted JSON saved to {out_path}")


def command_merge(args):
    """Merges multiple chunk JSON files into a single unified output JSON file."""
    merged = merge_json_chunks(args.chunk_files, owner_prefix=args.owner)
    out_str = json.dumps(merged, indent=2, ensure_ascii=False)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(out_str)
    print(f"Merged {len(args.chunk_files)} chunk files into {args.output}")


def main():
    parser = argparse.ArgumentParser(description="Master Orchestrator CLI for ai-prompt-toolkit")
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    # Subcommand: parse
    p_parse = subparsers.add_parser("parse", help="Parse & resolve YAML theme file")
    p_parse.add_argument("input", type=Path, help="Input YAML theme file")
    p_parse.add_argument("--max-prompts", type=int, default=25, help="Max prompts per chunk")
    p_parse.add_argument("--output", type=Path, default=None, help="Output destination JSON")
    p_parse.set_defaults(func=command_parse)

    # Subcommand: budget
    p_budget = subparsers.add_parser("budget", help="Calculate token budget & chunking plan")
    p_budget.add_argument("input", type=Path, help="Input YAML or JSON theme file")
    p_budget.add_argument("--max-output-tokens", type=int, default=3000, help="Max output tokens per turn")
    p_budget.add_argument("--max-input-tokens", type=int, default=4000, help="Max input tokens per chunk")
    p_budget.add_argument("--output", type=Path, default=None, help="Output destination JSON")
    p_budget.set_defaults(func=command_budget)

    # Subcommand: fix-names
    p_names = subparsers.add_parser("fix-names", help="Fix group & prompt naming format in JSON")
    p_names.add_argument("input", type=Path, help="Input JSON file")
    p_names.add_argument("--owner", type=str, default="gen", help="Owner prefix (e.g. arti, lilea)")
    p_names.add_argument("--date", type=str, default=None, help="Date in YYMMDD format")
    p_names.add_argument("--output", type=Path, default=None, help="Output destination JSON")
    p_names.set_defaults(func=command_fix_names)

    # Subcommand: convert
    p_conv = subparsers.add_parser("convert", help="Convert FLUX prompts to SDXL CLIP L format")
    p_conv.add_argument("input", type=Path, help="Input FLUX JSON file")
    p_conv.add_argument("--output", type=Path, default=None, help="Output destination JSON")
    p_conv.set_defaults(func=command_convert)

    # Subcommand: merge
    p_merge = subparsers.add_parser("merge", help="Merge multiple chunk JSON files")
    p_merge.add_argument("chunk_files", nargs="+", type=Path, help="Chunk JSON files")
    p_merge.add_argument("--owner", type=str, default="gen", help="Owner prefix")
    p_merge.add_argument("--output", type=Path, required=True, help="Destination output JSON file")
    p_merge.set_defaults(func=command_merge)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
json_merger.py

Deterministic JSON chunk merger and schema validator for ai-prompt-toolkit.
Merges multiple JSON files/chunks produced during batch execution into a single,
valid output JSON structure.
Auto-reindexes group numbers (0001, 0002, ...) continuously across chunks.
"""

import sys
import json
import argparse
from pathlib import Path
from typing import List, Dict, Any


def load_json(file_path: Path) -> Dict[str, Any]:
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def merge_json_chunks(chunk_paths: List[Path], owner_prefix: str = "gen") -> Dict[str, Any]:
    """Merges multiple chunk JSON files into a single unified JSON structure."""
    all_groups: List[Dict[str, Any]] = []

    for path in chunk_paths:
        data = load_json(path)

        if "groups" in data and isinstance(data["groups"], list):
            all_groups.extend(data["groups"])
        elif "group_name" in data and "prompts" in data:
            all_groups.append(data)
        elif "name" in data and "pos" in data:
            # Single prompt wrapped into a group
            single_group = {
                "group_name": data["name"],
                "prompts": [data]
            }
            all_groups.append(single_group)
        else:
            print(f"Warning: Unrecognized structure in {path}. Skipping.", file=sys.stderr)

    # Re-index groups continuously
    from name_formatter import validate_and_fix_json_names
    merged_structure = {"groups": all_groups}
    final_data = validate_and_fix_json_names(merged_structure, owner_prefix=owner_prefix)

    return final_data


def main():
    parser = argparse.ArgumentParser(description="Deterministic JSON Chunk Merger")
    parser.add_argument("chunk_files", nargs="+", type=Path, help="Paths to chunk JSON files to merge")
    parser.add_argument("--owner", type=str, default="gen", help="Owner prefix")
    parser.add_argument("--output-file", type=Path, required=True, help="Destination JSON file")
    args = parser.parse_args()

    for p in args.chunk_files:
        if not p.exists():
            print(f"Error: File {p} does not exist.", file=sys.stderr)
            sys.exit(1)

    merged = merge_json_chunks(args.chunk_files, owner_prefix=args.owner)
    
    with open(args.output_file, "w", encoding="utf-8") as f:
        json.dump(merged, f, indent=2, ensure_ascii=False)

    print(f"Successfully merged {len(args.chunk_files)} chunk files into {args.output_file}")


if __name__ == "__main__":
    main()

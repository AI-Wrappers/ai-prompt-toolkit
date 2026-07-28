#!/usr/bin/env python3
"""
name_formatter.py

Deterministic naming engine for ai-prompt-toolkit.
Formula:
  Group Name:  <yyyymmdd>_<ownerPrefix>_<group_number>_<slug>
  Prompt Name: <yyyymmdd>_<ownerPrefix>_<group_number>_<prompt_num>_<slug>

Where:
  - yyyymmdd: 6-digit date (e.g. 260728)
  - ownerPrefix: owner string (e.g. arti, lilea)
  - group_number: 4-digit zero-padded integer (e.g. 0001, 0042)
  - prompt_num: 2-digit zero-padded integer (e.g. 01, 05)
  - slug: clean lowercase underscore-separated string
"""

import sys
import re
import json
import argparse
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional


def get_default_date() -> str:
    """Returns current date in 6-digit YYMMDD format (e.g. 260728)."""
    return datetime.now().strftime("%y%m%d")


def clean_slug(text: str, max_words: int = 4) -> str:
    """Cleans text into a slug of max_words separated by underscores."""
    text = re.sub(r"[^\w\s-]", "", str(text).lower())
    words = re.split(r"[-\s_]+", text)
    filtered = [w for w in words if w]
    slug_words = filtered[:max_words] if max_words else filtered
    return "_".join(slug_words) or "prompt"


def format_group_name(
    date_str: Optional[str], owner_prefix: str, group_num: int, theme_name: str
) -> str:
    """Formats group name: <yyyymmdd>_<ownerPrefix>_<group_number>_<slug>"""
    date = date_str or get_default_date()
    prefix = clean_slug(owner_prefix, max_words=1) or "gen"
    group_str = f"{group_num:04d}"
    slug = clean_slug(theme_name, max_words=5)
    return f"{date}_{prefix}_{group_str}_{slug}"


def format_prompt_name(
    group_name: str, item_num: int, item_name: str
) -> str:
    """
    Formats prompt item name inside group:
    <yyyymmdd>_<ownerPrefix>_<group_number>_<prompt_num>_<item_slug>
    """
    parts = group_name.split("_")
    # Expected group_name: date_prefix_0001_slug...
    if len(parts) >= 3 and parts[2].isdigit():
        base = "_".join(parts[:3])
    else:
        base = f"{get_default_date()}_gen_0001"

    item_str = f"{item_num:02d}"
    slug = clean_slug(item_name, max_words=4)
    return f"{base}_{item_str}_{slug}"


def validate_and_fix_json_names(
    data: Dict[str, Any], owner_prefix: str = "gen", date_str: Optional[str] = None
) -> Dict[str, Any]:
    """Validates and fixes group and prompt item names in a JSON structure."""
    date = date_str or get_default_date()

    if "groups" in data and isinstance(data["groups"], list):
        for g_idx, group in enumerate(data["groups"], start=1):
            if isinstance(group, dict):
                raw_name = group.get("group_name", "group")
                # extract theme slug from end of raw_name if formatted
                parts = raw_name.split("_")
                if len(parts) >= 4 and parts[0].isdigit() and parts[2].isdigit():
                    slug = "_".join(parts[3:])
                else:
                    slug = clean_slug(raw_name)

                fixed_group_name = format_group_name(date, owner_prefix, g_idx, slug)
                group["group_name"] = fixed_group_name

                if "prompts" in group and isinstance(group["prompts"], list):
                    for p_idx, prompt in enumerate(group["prompts"], start=1):
                        if isinstance(prompt, dict):
                            raw_pname = prompt.get("name", "prompt")
                            p_parts = raw_pname.split("_")
                            if len(p_parts) >= 5 and p_parts[0].isdigit() and p_parts[3].isdigit():
                                p_slug = "_".join(p_parts[4:])
                            else:
                                p_slug = clean_slug(raw_pname)
                            prompt["name"] = format_prompt_name(fixed_group_name, p_idx, p_slug)

    elif "group_name" in data and "prompts" in data:
        raw_name = data.get("group_name", "group")
        parts = raw_name.split("_")
        slug = "_".join(parts[3:]) if len(parts) >= 4 and parts[2].isdigit() else clean_slug(raw_name)
        fixed_group_name = format_group_name(date, owner_prefix, 1, slug)
        data["group_name"] = fixed_group_name

        if isinstance(data["prompts"], list):
            for p_idx, prompt in enumerate(data["prompts"], start=1):
                if isinstance(prompt, dict):
                    raw_pname = prompt.get("name", "prompt")
                    p_parts = raw_pname.split("_")
                    p_slug = "_".join(p_parts[4:]) if len(p_parts) >= 5 and p_parts[3].isdigit() else clean_slug(raw_pname)
                    prompt["name"] = format_prompt_name(fixed_group_name, p_idx, p_slug)

    elif "name" in data:
        raw_pname = data["name"]
        p_slug = clean_slug(raw_pname)
        data["name"] = f"{date}_{owner_prefix}_0001_01_{p_slug}"

    return data


def main():
    parser = argparse.ArgumentParser(description="Deterministic Name Formatter & JSON Naming Validator")
    parser.add_argument("--owner", type=str, default="arti", help="Owner prefix (e.g. arti, lilea)")
    parser.add_argument("--date", type=str, default=None, help="Date in YYMMDD format (e.g. 260728)")
    parser.add_argument("--input-json", type=Path, default=None, help="JSON file to fix naming")
    parser.add_argument("--output-json", type=Path, default=None, help="Output path for fixed JSON")
    args = parser.parse_args()

    if args.input_json:
        if not args.input_json.exists():
            print(f"Error: {args.input_json} does not exist.", file=sys.stderr)
            sys.exit(1)
        with open(args.input_json, "r", encoding="utf-8") as f:
            data = json.load(f)

        fixed_data = validate_and_fix_json_names(data, owner_prefix=args.owner, date_str=args.date)
        out_str = json.dumps(fixed_data, indent=2, ensure_ascii=False)

        if args.output_json:
            with open(args.output_json, "w", encoding="utf-8") as f:
                f.write(out_str)
            print(f"Validated JSON saved to {args.output_json}")
        else:
            print(out_str)
    else:
        # Simple test demonstration
        sample_group = format_group_name(args.date, args.owner, 42, "cyberpunk street")
        sample_prompt = format_prompt_name(sample_group, 1, "noodle chef ramen")
        print(f"Sample Group Name:  {sample_group}")
        print(f"Sample Prompt Name: {sample_prompt}")


if __name__ == "__main__":
    main()

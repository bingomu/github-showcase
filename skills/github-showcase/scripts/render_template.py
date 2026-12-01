#!/usr/bin/env python3
"""Substitute reviewed Markdown facts; refuse missing values and overwrites."""
import argparse
import json
from pathlib import Path
import re
import sys

TOKEN = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")


def render(template, facts):
    if not isinstance(facts, dict) or any(not isinstance(v, str) for v in facts.values()):
        raise ValueError("Facts must be a JSON object of string values.")
    # Template comments are editing instructions, not public copy.
    template = re.sub(r"<!--.*?-->\s*", "", template, flags=re.S)
    missing = sorted(set(TOKEN.findall(template)) - facts.keys())
    if missing:
        raise ValueError("Missing facts: " + ", ".join(missing))
    result = TOKEN.sub(lambda match: facts[match.group(1)], template)
    if TOKEN.search(result):
        raise ValueError("A fact still contains unresolved template variables.")
    return re.sub(r"\n{3,}", "\n\n", result).strip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", type=Path)
    parser.add_argument("--facts", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = render(args.template.read_text(encoding="utf-8"),
                        json.loads(args.facts.read_text(encoding="utf-8")))
        # Exclusive create protects existing files and existing symlinks.
        with args.output.open("x", encoding="utf-8") as out:
            out.write(result)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Created {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

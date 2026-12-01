#!/usr/bin/env python3
"""Compose reviewed module facts into a draft; check declared coverage only.

No network, inferred facts, publishing, or existing-file replacement.
The assistant writes manifests; end users do not need to configure JSON.
"""
import argparse
import json
from pathlib import Path
import sys

from render_template import TOKEN, render

SKILL = Path(__file__).resolve().parents[1]


def load_library(skill=SKILL):
    return json.loads((Path(skill) / "assets/module-library.json").read_text(encoding="utf-8"))


def compose(manifest, skill=SKILL):
    skill = Path(skill).resolve()
    library = load_library(skill)
    modules, conditions = library["modules"], library["conditions"]
    if not isinstance(manifest, dict):
        raise ValueError("Manifest must be a JSON object")
    context = manifest.get("context", {})
    if not isinstance(context, dict):
        raise ValueError("context must be an object")
    if set(context) - set(conditions):
        raise ValueError("Unknown context conditions: " + ", ".join(sorted(set(context) - set(conditions))))
    for key, value in context.items():
        if value is not None and type(value) is not bool:
            raise ValueError(f"Condition {key} must be true, false or null")
    preset = manifest.get("preset")
    if preset is not None:
        presets = json.loads((skill / "assets/presets.json").read_text(encoding="utf-8"))
        if not isinstance(preset, str) or preset not in presets:
            raise ValueError("Unknown preset")
    sections = manifest.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("sections must be a non-empty array")
    ids, coverage, output, order = set(), set(), [], []
    for section in sections:
        if not isinstance(section, dict):
            raise ValueError("Each section must be an object")
        unknown = set(section) - {"id", "module", "variant", "facts", "covers"}
        if unknown:
            raise ValueError("Unknown section fields: " + ", ".join(sorted(unknown)))
        sid, mid = section.get("id"), section.get("module")
        if not isinstance(sid, str) or not sid.strip() or sid in ids:
            raise ValueError("Each section needs a unique, non-empty id")
        ids.add(sid)
        if not isinstance(mid, str) or mid not in modules:
            raise ValueError(f"Unknown module in section {sid}")
        variants = modules[mid]["variants"]
        variant = section.get("variant", next(iter(variants)))
        if not isinstance(variant, str) or variant not in variants:
            raise ValueError(f"Unknown variant for {mid}")
        path = (skill / variants[variant]).resolve()
        if not path.is_relative_to(skill / "assets"):
            raise ValueError("Module path escapes the bundled assets directory")
        template = path.read_text(encoding="utf-8")
        facts = section.get("facts")
        if not isinstance(facts, dict):
            raise ValueError(f"Section {sid} requires a facts object")
        for token in TOKEN.findall(template):
            value = facts.get(token)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Section {sid} needs non-empty fact: {token}")
        body = render(template, facts)
        covers = section.get("covers", [mid])
        if not isinstance(covers, list) or not covers or any(not isinstance(c, str) or c not in modules for c in covers):
            raise ValueError(f"Section {sid} contains invalid coverage declarations")
        if mid not in covers:
            raise ValueError(f"Section {sid} must include its own module in covers")
        coverage.update(covers)
        order.append(mid)
        output.append(body.strip())
    core = {mid for mid, m in modules.items() if m["requirement"] == "core"}
    conditional = {mid for mid, m in modules.items()
                   if m["requirement"] == "conditional" and context.get(m["when"]) is True}
    missing = sorted((core | conditional) - coverage)
    if missing:
        raise ValueError("Missing required information: " + ", ".join(missing))
    unresolved = sorted(key for key in conditions if context.get(key) is None)
    warnings = ["Unknown condition: " + key for key in unresolved]
    if order[0] != "identity":
        warnings.append("Review opening: project identity is not the first section")
    action_positions = [i for i, s in enumerate(sections) if "action" in s.get("covers", [s["module"]])]
    if action_positions:
        for i, mid in enumerate(order):
            if mid in {"ad-banner", "ad-text", "affiliate"} and i < min(action_positions):
                warnings.append("Review placement: commercial content precedes the start entry")
    report = {
        "section_count": len(sections),
        "declared_coverage": sorted(coverage),
        "required_by_conditions": sorted(conditional),
        "unresolved_conditions": unresolved,
        "warnings": warnings,
        "scope": "Declared coverage only; verify facts, novice usability and rendering separately.",
    }
    return "\n\n".join(output) + "\n", report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--describe", metavar="MODULE_ID")
    mode.add_argument("--manifest", type=Path)
    operation = parser.add_mutually_exclusive_group()
    operation.add_argument("--check", action="store_true")
    operation.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        library = load_library()
        if args.list:
            if args.check or args.output:
                parser.error("--check/--output require --manifest")
            for mid, module in library["modules"].items():
                print(f"{mid:20} {module['requirement']:12} {module['label']}")
            return 0
        if args.describe:
            if args.check or args.output:
                parser.error("--check/--output require --manifest")
            if args.describe not in library["modules"]:
                raise ValueError("Unknown module: " + args.describe)
            print(json.dumps(library["modules"][args.describe], ensure_ascii=False, indent=2))
            return 0
        if not args.check and not args.output:
            parser.error("Use --check or --output with --manifest")
        body, report = compose(json.loads(args.manifest.read_text(encoding="utf-8")))
        if args.output:
            with args.output.open("x", encoding="utf-8") as handle:
                handle.write(body)
            print(f"Created {args.output}")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 2 if args.check and report["warnings"] else 0
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

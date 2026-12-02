#!/usr/bin/env python3
"""Copy only the skill package; never merge into an existing installation."""
import argparse
import os
from pathlib import Path
import shutil
import sys

HOSTS = ("codex", "claude-code", "deepseek-harness", "antigravity", "zcode", "kimi-code", "agents")


def default_destination(host):
    home = Path.home()
    if host == "codex":
        base = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser() / "skills"
    elif host == "deepseek-harness":
        base = Path(os.environ.get("DSH_HOME") or home / ".dsh").expanduser() / "skills"
    elif host == "kimi-code":
        # Kimi scans only the first existing generic root. Do not create a
        # higher-priority root that would hide an existing shared collection.
        candidates = [home / ".config/agents/skills", home / ".agents/skills"]
        base = next((path for path in candidates if path.is_dir()), candidates[0])
    else:
        base = home / {
            "claude-code": ".claude/skills", "antigravity": ".gemini/config/skills",
            "zcode": ".zcode/skills", "agents": ".agents/skills",
        }[host]
    return base / "github-showcase"


def install(source, destination):
    destination = Path(destination).expanduser()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"Destination already exists; left unchanged: {destination}")
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=HOSTS, default="codex", help="Choose one host; default codex preserves earlier installer behavior")
    parser.add_argument("--dest", type=Path, help="Exact final skill directory; overrides the selected host's default")
    parser.add_argument("--dry-run", action="store_true", help="Show the destination without writing files")
    args = parser.parse_args(argv)
    destination = args.dest.expanduser() if args.dest else default_destination(args.host)
    if args.dry_run:
        print(f"Destination: {destination}\nExisting installations will not be overwritten.")
        return 0
    source = Path(__file__).resolve().parents[1] / "skills/github-showcase"
    try:
        destination = install(source, destination)
    except OSError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Installed {destination}\nAsk your assistant to use github-showcase; refresh its skill list or start a new session if needed.\nHost-specific instructions: {destination / 'references/hosts.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

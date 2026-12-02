#!/usr/bin/env python3
"""Copy only the skill package; never merge into an existing installation."""
import argparse
import os
from pathlib import Path
import shutil
import sys


def install(source, destination):
    destination = Path(destination).expanduser()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"Destination already exists; left unchanged: {destination}")
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    codex_directory = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    parser.add_argument("--dest", type=Path, default=codex_directory / "skills/github-showcase")
    args = parser.parse_args(argv)
    source = Path(__file__).resolve().parents[1] / "skills/github-showcase"
    try:
        destination = install(source, args.dest)
    except OSError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Installed {destination}\nUse $github-showcase on your next Codex turn; open a new session if it is not listed yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

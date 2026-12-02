#!/usr/bin/env python3
"""Check repository prose; templates are intentionally excluded."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/github-showcase/scripts'))
from check_readme import check


def main():
    paths = []
    for path in ROOT.rglob('*.md'):
        relative = path.relative_to(ROOT)
        if any(part in {'.git', '.local', '.venv', '__pycache__', 'assets'} for part in relative.parts):
            continue
        paths.append(path)
    failed = False
    for path in sorted(paths):
        report = check(path, ROOT)
        for item in report['issues']:
            failed = True
            print(str(path.relative_to(ROOT)) + ': ' + item['message'])
    print(str(len(paths)) + ' prose documents checked; remote links were not fetched.')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())

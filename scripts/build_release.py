#!/usr/bin/env python3
"""Create a deterministic standalone skill ZIP and SHA256 file. No network."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def build(source, output, version):
    source, output = Path(source).resolve(), Path(output)
    if not re.fullmatch(r'v?\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?', version):
        raise ValueError('Use a version such as v0.4.0')
    if not (source / 'SKILL.md').is_file() or not (source / 'LICENSE').is_file():
        raise ValueError('Skill entrypoint and license are required')
    files = []
    for path in sorted(source.rglob('*')):
        if any(part in {'__pycache__', '.git', '.DS_Store'} for part in path.relative_to(source).parts) or path.suffix == '.pyc':
            continue
        if path.is_symlink():
            raise ValueError('Release packages cannot contain symlinks')
        if path.is_file():
            files.append(path)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / ('github-showcase-' + version + '.zip')
    checksum = output / (archive.name + '.sha256')
    if archive.exists() or checksum.exists() or archive.is_symlink() or checksum.is_symlink():
        raise FileExistsError('Release output already exists')
    with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in files:
            info = zipfile.ZipInfo('github-showcase/' + path.relative_to(source).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            bundle.writestr(info, path.read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with checksum.open('x', encoding='utf-8') as handle:
        handle.write(digest + '  ' + archive.name + '\n')
    return archive, checksum


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True)
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        dirty = subprocess.run(['git', 'status', '--porcelain', '--', 'skills/github-showcase'], cwd=ROOT,
                               capture_output=True, text=True, check=True)
        if dirty.stdout:
            raise ValueError('Commit the skill source before creating a release package')
        for path in build(ROOT / 'skills/github-showcase', args.output_dir, args.version):
            print(path)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

#!/usr/bin/env python3
"""Refresh explicitly named SHA256 entries, checking all other entries first."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import tempfile


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def update(root, names):
    root = root.resolve()
    manifest = root / 'SHA256SUMS.txt'
    def checked(name):
        p = PurePosixPath(name)
        if (p.is_absolute() or p.as_posix() != name or '..' in p.parts
                or name == 'SHA256SUMS.txt' or not p.parts
                or p.parts[0] == '.git' or any(c in name for c in '\\\r\n')):
            raise ValueError(f'Invalid path: {name!r}')
        dest = root / name
        if not dest.resolve().is_relative_to(root) or not dest.is_file() or dest.is_symlink():
            raise ValueError(f'Not a regular repository file: {name!r}')
        return dest
    entries = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-fA-F]{64}) [ *](.+)', line)
        if not m or m[2] in entries:
            raise ValueError(f'Malformed or duplicate manifest entry: {line}')
        entries[m[2]] = m[1].lower()
    names = set(names)
    for name in sorted(entries.keys() | names):
        path = checked(name)
        h = digest(path)
        if name in names:
            entries[name] = h
        elif entries[name] != h:
            raise ValueError(f'Unexpected change outside requested paths: {name}')
    data = ''.join(f'{entries[name]}  {name}\n' for name in sorted(entries))
    if manifest.read_text(encoding='utf-8') != data:
        fd, tmp = tempfile.mkstemp(dir=root, prefix='.manifest-')
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(data)
            os.chmod(tmp, manifest.stat().st_mode & 0o777)
            os.replace(tmp, manifest)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    print(f'Manifest verified: {len(entries)} entries; {len(names)} explicit paths refreshed.')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', type=Path, default=Path.cwd())
    p.add_argument('paths', nargs='+')
    a = p.parse_args()
    try:
        update(a.repo, a.paths)
    except (OSError, ValueError) as e:
        p.exit(1, f'ERROR: {e}\n')

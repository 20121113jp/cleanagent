#!/usr/bin/env python3
"""CleanAgent prototype: detect duplicated files and large generated regions."""
import sys
from pathlib import Path
import hashlib

def hash_file(p: Path):
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()

def main():
    if len(sys.argv) < 2:
        print('usage: scan_repo.py /path/to/repo')
        sys.exit(2)
    root = Path(sys.argv[1])
    seen = {}
    duplicates = []
    for f in root.rglob('*'):
        if f.is_file() and f.stat().st_size > 0 and f.suffix in {'.py', '.go', '.js', '.ts'}:
            h = hash_file(f)
            if h in seen:
                duplicates.append((str(f.relative_to(root)), str(seen[h].relative_to(root))))
            else:
                seen[h] = f
    out = {'duplicates': duplicates}
    import json
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()

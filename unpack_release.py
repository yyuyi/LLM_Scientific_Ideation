#!/usr/bin/env python3
"""Unpack the eight study archive parts into this directory."""
from pathlib import Path, PurePosixPath
import argparse, stat, zipfile

ARCHIVES = [
    'study_code_protocol.zip',
    'study_records_food_insecurity.zip',
    'study_records_housing_instability.zip',
    'study_records_intimate_partner_violence.zip',
    'study_records_social_isolation_loneliness.zip',
    'study_records_caregiver_burden.zip',
    'study_shared_data.zip',
    'study_results.zip',
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--overwrite', action='store_true', help='Replace differing files from an earlier extraction')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    members, seen, total = [], set(), 0
    for name in ARCHIVES:
        archive = root / name
        if not archive.is_file():
            raise SystemExit(f'Missing archive: {name}; keep all eight study ZIP files together')
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                if entry.is_dir():
                    continue
                path = PurePosixPath(entry.filename)
                if path.is_absolute() or '..' in path.parts or '\\' in entry.filename or ':' in entry.filename:
                    raise SystemExit('Unsafe archive path')
                if stat.S_ISLNK(entry.external_attr >> 16):
                    raise SystemExit('Archive symlinks are not allowed')
                if entry.filename in seen:
                    raise SystemExit(f'Duplicate path across parts: {entry.filename}')
                seen.add(entry.filename)
                total += entry.file_size
                if total > 300_000_000:
                    raise SystemExit('Archive expansion exceeds the expected study size')
                dest = root.joinpath(*path.parts)
                if root not in dest.resolve().parents:
                    raise SystemExit('Archive target leaves this directory')
                content = z.read(entry)
                if dest.exists() and dest.read_bytes() != content and not args.overwrite:
                    raise SystemExit(f'Existing file differs: {entry.filename}; use --overwrite to replace an earlier extraction')
                members.append((dest, content))
    for dest, content in members:
        if dest.exists() and dest.read_bytes() == content:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
    print(f'Extracted {len(members)} study files. Read study_README.md, then run python scripts/verify_release.py.')

if __name__ == '__main__':
    main()

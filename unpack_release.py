#!/usr/bin/env python3
"""Verify and safely unpack all study archive parts into this directory."""
from pathlib import Path, PurePosixPath
import argparse, csv, hashlib, stat, zipfile

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--overwrite',action='store_true',help='Replace locally modified extracted files after hash verification')
    args=parser.parse_args();root=Path(__file__).resolve().parent
    checks=root/'SHA256SUMS'
    if not checks.exists():raise SystemExit('SHA256SUMS is missing; keep it with every study_*.zip part')
    archives=[]
    for line in checks.read_text().splitlines():
        expected,name=line.split(None,1);name=name.lstrip('*').strip()
        if '/' in name or '\\' in name or not name.startswith('study_') or not name.endswith('.zip'):
            raise SystemExit('Unexpected archive name in SHA256SUMS')
        p=root/name
        if not p.is_file():raise SystemExit(f'Missing archive: {name}')
        if hashlib.sha256(p.read_bytes()).hexdigest()!=expected:raise SystemExit(f'Archive hash mismatch: {name}')
        archives.append(p)
    members=[];seen=set();total=0
    for archive in archives:
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                path=PurePosixPath(entry.filename)
                if entry.is_dir():continue
                if path.is_absolute() or '..' in path.parts or '\\' in entry.filename or ':' in entry.filename:
                    raise SystemExit('Unsafe archive path')
                if stat.S_ISLNK(entry.external_attr>>16):raise SystemExit('Archive symlinks are not allowed')
                if entry.filename in seen:raise SystemExit(f'Duplicate path across parts: {entry.filename}')
                seen.add(entry.filename);total+=entry.file_size
                if total>300_000_000:raise SystemExit('Archive expansion exceeds the expected study size')
                dest=root.joinpath(*path.parts)
                if root not in dest.resolve().parents:raise SystemExit('Archive target leaves this directory')
                data=z.read(entry)
                if dest.exists() and dest.read_bytes()!=data and not args.overwrite:
                    raise SystemExit(f'Existing file differs: {entry.filename}; rerun with --overwrite only if replacement is intended')
                members.append((dest,data))
    for dest,data in members:
        if dest.exists() and dest.read_bytes()==data:continue
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
    manifest=root/'provenance/file_manifest.csv'
    with manifest.open(newline='') as f:
        for row in csv.DictReader(f):
            p=root/row['path']
            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:
                raise SystemExit(f'Extracted file hash mismatch: {row["path"]}')
    print(f'Verified {len(archives)} archives and extracted {len(members)} study files. Read study_README.md, then run python scripts/verify_release.py.')

if __name__=='__main__':main()

"""Fingerprint specified workshop files and check them against the recorded baseline."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import os
import re

from workshop import ROOT, location, utc, write_new

SCHEMA = "zgredek-file-baseline/v1"


def local_file(raw):
    path = Path(os.path.abspath(raw))
    if path.is_relative_to(ROOT):
        return location(ROOT, *path.relative_to(ROOT).parts)
    for ancestor in path.parents:
        if ancestor.resolve() == ROOT:
            return location(ROOT, *path.relative_to(ancestor).parts)
    raise ValueError(f"Path is outside the workshop: {path}")


def digest(path):
    if not path.is_file():
        raise ValueError(f"Expected a regular file: {path}")
    fingerprint = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            fingerprint.update(chunk)
    return fingerprint.hexdigest()


def snapshot(args):
    baseline = local_file(args.baseline)
    files = {}
    for value in args.files:
        path = local_file(value)
        if path == baseline:
            raise ValueError("A baseline cannot fingerprint itself.")
        files[path.relative_to(ROOT).as_posix()] = digest(path)
    baseline.parent.mkdir(parents=True, exist_ok=True)
    records = {"schema": SCHEMA, "recorded_at": utc(), "files": files}
    write_new(baseline, json.dumps(records, indent=2, sort_keys=True) + "\n")
    print(baseline.relative_to(ROOT))
    return 0


def check(args):
    baseline = local_file(args.baseline)
    record = json.loads(baseline.read_text(encoding="utf-8"))
    if not isinstance(record, dict) or record.get("schema") != SCHEMA:
        raise ValueError("Unknown baseline format.")
    files = record.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("The baseline has no file fingerprints.")
    result = {}
    for key, expected in files.items():
        relative = Path(key)
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise ValueError(f"Invalid path in baseline: {key}")
        if not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{64}", expected):
            raise ValueError(f"Invalid fingerprint: {key}")
        path = location(ROOT, *relative.parts)
        if not path.exists():
            result[key] = "missing"
        else:
            result[key] = "identical" if digest(path) == expected else "changed"
    print(json.dumps(result, indent=2))
    return 1 if any(state != "identical" for state in result.values()) else 0


def main():
    parser = ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    create = subparsers.add_parser("snapshot")
    create.add_argument("baseline")
    create.add_argument("files", nargs="+")
    create.set_defaults(action=snapshot)
    verify = subparsers.add_parser("check")
    verify.add_argument("baseline")
    verify.set_defaults(action=check)
    args = parser.parse_args()
    try:
        return args.action(args)
    except (OSError, ValueError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())

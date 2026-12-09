"""Compare selected Jira or Confluence fields from local JSON snapshots."""
from argparse import ArgumentParser
from pathlib import Path
from urllib.parse import urlsplit
import json

from compare_files import local_file

SCHEMA = "zgredek-atlassian-snapshot/v1"
IDENTITY_FIELDS = ("site", "product", "object_id")


def required_text(record, key):
    value = record.get(key)
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError(f"{key} must be a non-empty string without surrounding whitespace.")
    return value


def load_snapshot(filename):
    path = local_file(filename)
    if not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError("Expected a workshop snapshot file of at most 2 MB.")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError("Unsupported snapshot schema.")
    site = urlsplit(required_text(data, "site"))
    if (site.scheme != "https" or not site.hostname or site.netloc != site.hostname
            or site.path or site.query or site.fragment):
        raise ValueError("site must be a canonical HTTPS origin such as https://example.atlassian.net.")
    if required_text(data, "product") not in {"jira", "confluence"}:
        raise ValueError("product must be jira or confluence.")
    for key in ("object_id", "revision"):
        required_text(data, key)
    fields = data.get("fields")
    if not isinstance(fields, dict) or not fields or any(not key.strip() for key in fields):
        raise ValueError("fields must be a non-empty object with named fields.")
    return data


def identity(snapshot):
    return {key: snapshot[key] for key in IDENTITY_FIELDS}


def compatible(reference, *others):
    for snapshot in others:
        if identity(snapshot) != identity(reference):
            raise ValueError("Snapshots refer to different sites, products or objects.")
        if snapshot["fields"].keys() != reference["fields"].keys():
            raise ValueError("Snapshots must track the same field names.")


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False)


def classify(previous, intended, observed):
    before, local, remote = map(canonical, (previous, intended, observed))
    if local == remote:
        return "unchanged" if local == before else "converged"
    if local == before:
        return "incoming"
    if remote == before:
        return "outgoing"
    return "conflict"


def preview(args):
    baseline, candidate, latest = map(load_snapshot, (args.baseline, args.candidate, args.latest))
    compatible(baseline, candidate, latest)
    statuses = {
        key: classify(baseline["fields"][key], candidate["fields"][key], latest["fields"][key])
        for key in sorted(baseline["fields"])
    }
    active = {status for status in statuses.values() if status != "unchanged"}
    if "conflict" in active:
        state = "conflict"
    elif {"incoming", "outgoing"} <= active:
        state = "both-sides"
    else:
        state = next((name for name in ("incoming", "outgoing", "converged") if name in active), "unchanged")
    print(json.dumps({"object": identity(baseline), "baseline_revision": baseline["revision"],
                      "latest_revision": latest["revision"], "status": state, "fields": statuses}, indent=2))
    return 1 if state in {"conflict", "both-sides"} else 0


def compare(args):
    expected, observed = map(load_snapshot, (args.expected, args.observed))
    compatible(expected, observed)
    differences = [
        key for key in sorted(expected["fields"])
        if canonical(expected["fields"][key]) != canonical(observed["fields"][key])
    ]
    check_revision = args.command == "preflight"
    same_revision = expected["revision"] == observed["revision"]
    matched = not differences and (same_revision or not check_revision)
    print(json.dumps({"object": identity(expected), "status": "match" if matched else "mismatch",
                      "expected_revision": expected["revision"], "observed_revision": observed["revision"],
                      "revision_checked": check_revision, "different_fields": differences}, indent=2))
    return 0 if matched else 1


def main():
    parser = ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    view = subcommands.add_parser("preview")
    view.add_argument("baseline", type=Path)
    view.add_argument("candidate", type=Path)
    view.add_argument("latest", type=Path)
    view.set_defaults(action=preview)
    for name in ("preflight", "verify-fields"):
        command = subcommands.add_parser(name)
        command.add_argument("expected", type=Path)
        command.add_argument("observed", type=Path)
        command.set_defaults(action=compare)
    args = parser.parse_args()
    try:
        return args.action(args)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())

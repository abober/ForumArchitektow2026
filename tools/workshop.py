"""Portable workspace records. Requires Python 3.10+ and the standard library."""
from argparse import ArgumentParser
from datetime import date, datetime, timezone
from pathlib import Path
from uuid import uuid4
import json
import os
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MARKER = "workshop.json"
SCHEMA = "zgredek-workshop/v1"
KINDS = {
    "change": "Assess an architectural change from intake to implementation plan.",
    "scenario": "Trace a business or integration scenario through the current model.",
    "decision": "Compare credible options and prepare a decision record.",
    "review": "Review a design or release against evidence and explicit criteria.",
}
SESSION_ID = re.compile(r"session-[0-9]{8}T[0-9]{12}-[a-f0-9]{12}\Z")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def identifier(prefix):
    return prefix + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f") + "-" + uuid4().hex[:12]


def write_new(path, text):
    # Publish a complete record atomically and fail if its name already exists.
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".workshop-")
    scratch = Path(name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.link(scratch, path)
    finally:
        scratch.unlink(missing_ok=True)
    return path


def location(value, *parts):
    path = value.joinpath(*parts)
    if path.resolve() != path or not path.is_relative_to(ROOT):
        raise ValueError(f"Path leaves the workshop or traverses a symlink: {path}")
    return path


def make_folder(path):
    path.mkdir(parents=True, exist_ok=True)
    return path


def seed(path, text):
    try:
        write_new(path, text)
    except FileExistsError:
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a regular file: {path}") from None


def simple(value, label):
    if not value.strip() or any(char in value for char in "\r\n"):
        raise ValueError(f"{label} must be a non-empty single line.")
    return value.strip()


def slug(value):
    if len(value) > 64 or not SLUG.fullmatch(value):
        raise ValueError("Use lowercase letters, digits and hyphens, up to 64 characters.")
    if value in {"con", "prn", "aux", "nul"} or re.fullmatch(r"(com|lpt)[0-9]", value):
        raise ValueError("Reserved file name.")
    return value


def file_text(path):
    if not path.is_file() or path.stat().st_size > 512_000:
        raise ValueError("Expected a text file of at most 512 KB.")
    return path.read_text(encoding="utf-8")


class WorkshopNotInitialized(ValueError):
    """The local profile has not been created yet."""


def load_profile():
    try:
        data = json.loads(location(ROOT, MARKER).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise WorkshopNotInitialized(
            "Workshop not initialized. Read README.md for an overview or run "
            "'python3 tools/workshop.py init' when you want to set it up."
        ) from None
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError("Unknown workshop schema.")
    if data.get("setup") not in {"draft", "active"}:
        raise ValueError("Setup state must be draft or active.")
    for key in ("owner_role", "language", "data_boundary"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Missing profile field: {key}")
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        raise ValueError("Missing workshop name.")
    return data


def init(args):
    proposed = {
        "schema": SCHEMA, "name": args.name, "setup": "draft",
        "owner_role": "Unset", "language": "English",
        "data_boundary": "Synthetic or explicitly approved material only",
    }
    marker = location(ROOT, MARKER)
    if marker.exists():
        load_profile()
    else:
        seed(marker, json.dumps(proposed, indent=2, ensure_ascii=False) + "\n")

    for name in ("inbox", "contexts", "knowledge", "work-types", "sessions", "improvements",
                 "outputs", "evidence"):
        make_folder(location(ROOT, name))
    seed(location(ROOT, "contexts", "README.md"), "# Context map\n\nList context identifiers, owners and entry points here.\n")
    seed(location(ROOT, "knowledge", "sources.md"),
         "# Source register\n\nFor each source record authority, scope, location, revision, owner and access boundary.\n")
    seed(location(ROOT, "knowledge", "tools.md"),
         "# Tool register\n\nRecord tool, runtime, allowed target, operation, status, last check and evidence.\n")
    seed(location(ROOT, "knowledge", "agreements.md"),
         "# Working agreements\n\nRecord the agreed workflow, review gates, owners and any external write authority.\n")
    for kind, purpose in KINDS.items():
        seed(location(ROOT, "work-types", kind + ".md"),
             f"# {kind.title()}\n\n{purpose}\n\nUse the workflow in [the architecture skill](../.agents/skills/analyze-architecture/SKILL.md).\n"
             "Review: confirm authority and verify coverage against the brief.\n")
    print(f"Workshop ready at {ROOT}. Use 'status' to inspect the profile.")


def add_context(args):
    name = slug(args.context)
    folder = make_folder(location(ROOT, "contexts", name))
    make_folder(location(folder, "cases"))
    seed(location(folder, "context.md"),
         f"# {name}\n\n## Purpose and boundary\n\n## Owners and users\n\n"
         "## Systems and sources\n\n## Agreements and inherited decisions\n\n## Local access restrictions\n")
    print(folder.relative_to(ROOT))


def case_path(context, case):
    return location(ROOT, "contexts", slug(context), "cases", slug(case))


def existing_case(context, case):
    path = case_path(context, case)
    if not location(path, "brief.md").is_file():
        raise ValueError("Case does not exist. Use 'case' to create it.")
    return path


def new_case(args):
    work_type = slug(args.type)
    if not location(ROOT, "work-types", work_type + ".md").is_file():
        raise ValueError("Unknown work type. Create its profile in work-types first.")
    path = case_path(args.context, args.case)
    if not location(path.parent.parent, "context.md").is_file():
        raise ValueError("Context does not exist. Use 'context' first.")
    template = location(ROOT, "templates", "brief.md").read_text(encoding="utf-8")
    fields = {"TITLE": simple(args.title, "Title"), "TYPE": work_type, "ID": path.name}
    brief = re.sub(r"\{\{(TITLE|TYPE|ID)\}\}", lambda match: fields[match[1]], template)
    path.mkdir()
    try:
        write_new(path / "brief.md", brief)
        (path / "decisions").mkdir()
    except OSError:
        shutil.rmtree(path)
        raise
    print(path.relative_to(ROOT))


def inbox(args):
    material = file_text(args.file) if args.file else args.text
    if not material.strip():
        raise ValueError("Empty drop.")
    title = simple(args.title, "Title")
    source = simple(args.source, "Source")
    path = location(ROOT, "inbox", identifier("drop") + ".md")
    write_new(path, f"# {title}\n\nCaptured: {utc()}\nSource: {source}\nStatus: untriaged\n\n"
              f"## Supplied material\n\n{material.rstrip()}\n")
    print(path.relative_to(ROOT))


def open_session(args):
    case = existing_case(args.context, args.case)
    goal = simple(args.goal, "Goal")
    folder = location(ROOT, "sessions", identifier("session"))
    folder.mkdir()
    try:
        write_new(folder / "session.md",
                  f"# {folder.name}\n\nStarted: {utc()}\nCase: {case.relative_to(ROOT).as_posix()}\n"
                  f"Goal: {goal}\nStatus: open\n\n[Current brief](../../{case.relative_to(ROOT).as_posix()}/brief.md)\n")
        (folder / "checkpoints").mkdir()
    except OSError:
        shutil.rmtree(folder)
        raise
    print(folder.relative_to(ROOT))


def checkpoint(args):
    session = session_folder(args.session)
    material = file_text(args.file) if args.file else args.text
    if not material.strip():
        raise ValueError("Empty checkpoint.")
    if args.close and not args.next_step:
        raise ValueError("A closing checkpoint requires --next-step (or 'Complete').")
    next_step = simple(args.next_step, "Next step") if args.next_step else None
    status = "closed" if args.close else "checkpoint"
    target = location(session, "checkpoints", identifier("entry") + ".md")
    write_new(target, f"# Session checkpoint\n\nTime: {utc()}\nStatus: {status}\n\n"
              + (f"Next step: {next_step}\n\n" if next_step else "") + material.rstrip() + "\n")
    print(target.relative_to(ROOT))


def session_folder(value):
    if not SESSION_ID.fullmatch(value):
        raise ValueError("Invalid session identifier.")
    session = location(ROOT, "sessions", value)
    if not location(session, "session.md").is_file():
        raise ValueError("Session does not exist.")
    return session


def day_folder(value):
    local_date = date.fromisoformat(value) if value else date.today()
    return location(ROOT, "sessions", "days", local_date.isoformat())


def day_start(args):
    folder = make_folder(day_folder(args.date))
    make_folder(location(folder, "entries"))
    title = simple(args.focus, "Focus") if args.focus else "Choose today's focus"
    seed(location(folder, "day.md"),
         f"# Workday {folder.name}\n\nOpened: {utc()}\n\n"
         f"## Focus\n\n{title}\n\n## Open matters and inbox\n\n## Priorities and owners\n")
    day_status(args)


def day_status(args):
    folder = day_folder(args.date)
    opened = location(folder, "day.md")
    closed = location(folder, "closing.md")
    entries = location(folder, "entries")
    result = {
        "date": folder.name,
        "state": "closed" if closed.is_file() else "open" if opened.is_file() else "not-started",
        "day": opened.relative_to(ROOT).as_posix() if opened.is_file() else None,
        "entries": [p.relative_to(ROOT).as_posix() for p in sorted(entries.glob("entry-*.md"))],
        "closing": closed.relative_to(ROOT).as_posix() if closed.is_file() else None,
    }
    print(json.dumps(result, indent=2))


def day_record(args):
    folder = day_folder(args.date)
    if not location(folder, "day.md").is_file():
        raise ValueError("Day has not started. Use 'day-start' first.")
    closing = location(folder, "closing.md")
    if closing.exists():
        raise ValueError("Day is closed. Read its closing record or start another date.")
    material = file_text(args.file) if args.file else args.text
    if not material.strip():
        raise ValueError("Empty workday record.")
    linked_session = session_folder(args.session) if args.session else None
    cover = ""
    if linked_session:
        path = linked_session.relative_to(ROOT).as_posix()
        cover = f"Session: {path}\n\n"
    if args.command == "day-end":
        next_step = simple(args.next_step, "Next step")
        target = closing
        body = f"# Closing · {folder.name}\n\nClosed: {utc()}\n\nNext step: {next_step}\n\n"
    else:
        target = location(folder, "entries", identifier("entry") + ".md")
        body = f"# Workday entry\n\nRecorded: {utc()}\n\n"
    write_new(target, body + cover + material.rstrip() + "\n")
    print(target.relative_to(ROOT))


def note_paths(args):
    case = existing_case(args.context, args.case)
    if args.command == "evidence-dir":
        base = location(ROOT, "evidence", args.context, args.case)
        folder = make_folder(location(base, identifier("run")))
        print(folder.relative_to(ROOT))
        return
    wanted = "Case: " + case.relative_to(ROOT).as_posix()
    sessions = []
    for path in location(ROOT, "sessions").glob("session-*/session.md"):
        path = location(ROOT, *path.relative_to(ROOT).parts)
        if wanted in path.read_text(encoding="utf-8").splitlines():
            sessions.append(path.parent.relative_to(ROOT).as_posix())
    result = {
        "brief": (case / "brief.md").relative_to(ROOT).as_posix(),
        "decisions": sorted(str(p.relative_to(ROOT)) for p in (case / "decisions").glob("*.md")),
        "sessions": sorted(sessions, reverse=True),
    }
    print(json.dumps(result, indent=2))


def status(args):
    try:
        data = load_profile()
    except WorkshopNotInitialized as error:
        data = {
            "schema": SCHEMA,
            "name": None,
            "setup": "not-initialized",
            "next_step": str(error),
        }
    data["root"] = str(ROOT)
    data["work_types"] = sorted(p.stem for p in location(ROOT, "work-types").glob("*.md"))
    data["contexts"] = sorted(p.parent.name for p in location(ROOT, "contexts").glob("*/context.md"))
    data["python"] = sys.version.split()[0]
    data["available_commands"] = {name: shutil.which(name) for name in ("docker", "node", "npx", "git")}
    print(json.dumps(data, indent=2, ensure_ascii=False))


def add_case_args(parser):
    parser.add_argument("context")
    parser.add_argument("case")


def add_material(parser):
    content = parser.add_mutually_exclusive_group(required=True)
    content.add_argument("--text")
    content.add_argument("--file", type=Path)


def main():
    parser = ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("init")
    setup.add_argument("--name", default="My Architecture Workshop")
    setup.set_defaults(action=init)
    commands.add_parser("status").set_defaults(action=status)
    context = commands.add_parser("context")
    context.add_argument("context")
    context.set_defaults(action=add_context)
    case = commands.add_parser("case")
    add_case_args(case)
    case.add_argument("--type", default="change")
    case.add_argument("--title", required=True)
    case.set_defaults(action=new_case)
    drop = commands.add_parser("drop")
    drop.add_argument("--title", required=True)
    drop.add_argument("--source", default="User submission")
    add_material(drop)
    drop.set_defaults(action=inbox)
    session = commands.add_parser("session")
    add_case_args(session)
    session.add_argument("--goal", required=True)
    session.set_defaults(action=open_session)
    entry = commands.add_parser("checkpoint")
    entry.add_argument("session")
    entry.add_argument("--close", action="store_true")
    entry.add_argument("--next-step")
    add_material(entry)
    entry.set_defaults(action=checkpoint)
    for name in ("resume", "evidence-dir"):
        command = commands.add_parser(name)
        add_case_args(command)
        command.set_defaults(action=note_paths)
    for name, action in (("day-start", day_start), ("day-status", day_status),
                         ("day-log", day_record), ("day-end", day_record)):
        command = commands.add_parser(name)
        command.add_argument("--date", metavar="YYYY-MM-DD", help="Defaults to this host's local date")
        command.set_defaults(action=action)
        if name == "day-start":
            command.add_argument("--focus")
        if name in {"day-log", "day-end"}:
            add_material(command)
            command.add_argument("--session", metavar="SESSION-ID")
        if name == "day-end":
            command.add_argument("--next-step", required=True)
    args = parser.parse_args()
    try:
        if args.command not in {"init", "status"}:
            load_profile()
        args.action(args)
    except (OSError, ValueError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()

"""Validate, preview or export a local model with an installed Structurizr runtime."""
from argparse import ArgumentParser
from pathlib import Path
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("validate", "preview", "export"))
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--image", default="structurizr/structurizr")
    parser.add_argument("--format", choices=("mermaid", "plantuml", "static", "json"), default="mermaid")
    parser.add_argument("--expect-view", action="append", default=[])
    parser.add_argument("--war", type=Path, help="Local trusted Structurizr WAR for validation/export")
    parser.add_argument("--java", default="java")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    if not workspace.is_relative_to(ROOT) or not workspace.is_file() or workspace.suffix != ".dsl":
        parser.error("Expected a workshop-local DSL file.")
    if args.war:
        war = args.war.resolve()
        if args.action == "preview" or not war.is_file() or not shutil.which(args.java):
            parser.error("A Java executable and a local WAR are required for Java validation or export.")
    elif not shutil.which("docker"):
        parser.error("Docker is unavailable on this host. See docs/tools.md.")
    if args.expect_view and (args.action != "export" or args.format != "json"):
        parser.error("--expect-view requires export --format json.")
    if not 1024 <= args.port <= 65535:
        parser.error("Choose a port from 1024 to 65535.")
    # Use Docker mounts with fixed container paths and no caller-supplied flags.
    if not args.war and "," in str(workspace.parent):
        parser.error("Choose a path without commas for the Docker mount.")
    docker = ["docker", "run", "--rm", "--pull=never"]
    data_mount = f"type=bind,source={workspace.parent},target=/usr/local/structurizr"
    in_container = f"/usr/local/structurizr/{workspace.name}"
    if args.action == "preview":
        if workspace.name != "workspace.dsl":
            parser.error("Local preview expects a file named workspace.dsl.")
        docker += ["-p", f"127.0.0.1:{args.port}:8080", "--mount", data_mount]
        command = ["local"]
        print(f"Preview: http://127.0.0.1:{args.port} (keep this command running)", flush=True)
    else:
        docker += ["--network", "none", "--mount", data_mount + ",readonly"]
        command = [args.action, "-workspace", str(workspace) if args.war else in_container]
        if args.action == "export":
            if not args.output:
                parser.error("Export requires --output.")
            output = args.output.resolve()
            if not output.is_relative_to(ROOT) or output.exists() or (not args.war and "," in str(output)):
                parser.error("Export requires a fresh workshop-local output directory without commas.")
            output.mkdir(parents=True)
            docker += ["--mount", f"type=bind,source={output},target=/export"]
            command += ["-format", args.format, "-output", str(output) if args.war else "/export"]
    runtime = [args.java, "-jar", str(war)] if args.war else docker + [args.image]
    result = subprocess.run(runtime + command, check=False)
    if result.returncode or not args.expect_view:
        return result.returncode
    artifacts = list(output.glob("*.json"))
    if len(artifacts) != 1:
        parser.error("Expected one JSON workspace in the export.")
    report = json.loads(artifacts[0].read_text(encoding="utf-8"))
    views = {view["key"] for group in report["views"].values() if isinstance(group, list)
             for view in group if isinstance(view, dict) and "key" in view}
    missing = set(args.expect_view) - views
    if missing:
        parser.exit(1, "Missing view(s): " + ", ".join(sorted(missing)) + "\n")
    print("Verified views: " + ", ".join(sorted(args.expect_view)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

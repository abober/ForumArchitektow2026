"""Export a workshop Markdown presentation using an already installed Marp CLI."""
from argparse import ArgumentParser
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()
    if not source.is_relative_to(ROOT) or not source.is_file() or source.suffix != ".md":
        parser.error("Choose a workshop-local Markdown deck.")
    if not output.is_relative_to(ROOT) or output.exists() or output.suffix not in {".html", ".pdf", ".pptx"}:
        parser.error("Choose a fresh workshop-local .html, .pdf, or .pptx file.")
    marp = shutil.which("marp") or shutil.which(str(ROOT / "node_modules" / ".bin" / "marp"))
    if not marp:
        parser.error("Marp CLI is unavailable. See docs/tools.md for setup or a native presentation workflow.")
    output.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([marp, str(source), "-o", str(output)], check=False)
    if result.returncode == 0 and not output.is_file():
        parser.error("Marp finished without creating the requested file.")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())

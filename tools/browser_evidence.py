"""Capture a functional observation from a workshop HTML file using Playwright."""
from argparse import ArgumentParser
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, default=ROOT / "examples/smoke-page.html")
    parser.add_argument("--expect-title", required=True)
    parser.add_argument("--output", type=Path, required=True, help="Fresh folder under the workshop")
    args = parser.parse_args()
    page_file, output = args.html.resolve(), args.output.resolve()
    if not page_file.is_relative_to(ROOT) or not page_file.is_file() or page_file.suffix.lower() not in {".htm", ".html"}:
        parser.error("Choose an existing HTML file inside the workshop.")
    if not output.is_relative_to(ROOT) or output == ROOT or output.exists():
        parser.error("Choose a fresh output directory inside the workshop.")
    try:
        from playwright.sync_api import Error as PlaywrightError, sync_playwright
    except ImportError:
        parser.error("Install Playwright in the dedicated environment. See docs/tools.md.")
    output.mkdir(parents=True)
    result = {
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "input": page_file.relative_to(ROOT).as_posix(),
        "expected_title": args.expect_title,
        "playwright": version("playwright"),
    }
    try:
        with sync_playwright() as runtime:
            browser = runtime.chromium.launch()
            try:
                context = browser.new_context(java_script_enabled=False, offline=True)
                context.route("**/*", lambda route: route.abort())
                page = context.new_page()
                page.set_content(page_file.read_text(encoding="utf-8"), wait_until="load")
                actual = page.title()
                page.screenshot(path=output / "page.png", full_page=True)
                result.update(observed_title=actual, chromium=browser.version,
                              status="passed" if actual == args.expect_title else "failed")
            finally:
                browser.close()
    except (OSError, RuntimeError, PlaywrightError) as error:
        result.update(status="blocked", error_type=type(error).__name__)
        print("Browser check did not run to completion. Verify the approved Chromium "
              "runtime and host permissions.")
    (output / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(output.relative_to(ROOT))
    return {"passed": 0, "failed": 1, "blocked": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())

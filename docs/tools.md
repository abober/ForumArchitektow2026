# Operating tools

Start with the included synthetic examples. Confirm a tool's executable, runtime and observed result separately. Use an approved installation route for optional dependencies and record the actual version in `knowledge/tools.md`.

## Playwright

Use a dedicated Python environment and configure its browser cache. On macOS or Linux:

```sh
python3 -m venv .venv-playwright
.venv-playwright/bin/python -m pip install playwright
export PLAYWRIGHT_BROWSERS_PATH="$PWD/.cache/playwright"
.venv-playwright/bin/python -m playwright install chromium
.venv-playwright/bin/python tools/browser_evidence.py --expect-title "Workshop smoke test" --output evidence/browser-fixture
```

On Windows use `.venv-playwright\Scripts\python.exe` and set `$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD/.cache/playwright"` in PowerShell. Use a fresh output directory for each run. The fixture check returns nonzero on a title mismatch and saves the observed title, tool versions and screenshot. It loads a workshop-local HTML file in an offline context. For a real functional workflow, define the approved test environment and acceptance in the case. Write a separate test for that workflow using appropriate fixtures and avoid live submissions unless explicitly authorized.

[Playwright Python setup](https://playwright.dev/python/docs/intro)

## Structurizr

Install Docker or use an approved Java runtime for Structurizr. Pull the approved image explicitly. The wrapper uses the installed image and accepts `--image` for a pinned tag or digest. Use reviewed DSL from an isolated model directory. Local preview mounts the model directory writable for layout, so preview a working copy when preserving the source matters.

```sh
docker pull structurizr/structurizr
python3 tools/model.py validate examples/workspace.dsl
python3 tools/model.py export examples/workspace.dsl --format mermaid --output evidence/model-example
python3 tools/model.py preview examples/workspace.dsl --port 8080
```

If Docker is unavailable, add `--war /path/to/structurizr.war --java /path/to/java` to validate or export. Use a compatible Java executable and a trusted WAR. To check expected view keys automatically, run `export` with `--format json --expect-view RequestContext --expect-view RequestContainers` and a fresh output directory.

Open the loopback address printed by preview and keep the preview process running. Use **Stop** in the terminal or Ctrl+C to stop it. Inspect the `RequestContext` and `RequestContainers` views. Use the diagram viewer's export for a PNG or SVG when available. Model assets are separate from the record that says what problem the model answers. Verify arrow directions and names against the brief, and open the exported image to check readability.

[Structurizr local](https://docs.structurizr.com/local/quickstart) · [Validate](https://docs.structurizr.com/validate) · [Export](https://docs.structurizr.com/export)

### Render a checked view to PNG with Python

Keep the architecture in the Structurizr model. Store canvas, positions and arrow routes in a separate layout JSON. Python matches the selected view and all element and relationship IDs before drawing. It uses model names, descriptions and arrow directions. Layout controls positions, routes and label anchors. Use separate layouts named for the state and level when you need C1/C2 AS-IS and TO-BE.

Install Pillow 10.1 or later in a dedicated Python environment, then export and render the synthetic example:

```sh
python3 -m venv .venv-diagrams
.venv-diagrams/bin/python -m pip install 'Pillow>=10.1'
python3 tools/model.py export examples/workspace.dsl --format json --output evidence/diagram-model
.venv-diagrams/bin/python tools/render_architecture.py evidence/diagram-model/workspace.json examples/architecture-views/context.json evidence/request-context.png
.venv-diagrams/bin/python tools/render_architecture.py evidence/diagram-model/workspace.json examples/architecture-views/containers.json evidence/request-containers.png
```

If Docker is unavailable, the export command accepts the Java options documented above. If inserted text needs another font, pass `--font` with its local font path. The layouts reference the IDs of this specific example export. For another model or revision, read its actual view IDs. Each layout lists exactly the view's node IDs and relationship IDs. Use `via` for intermediate arrow waypoints and `label` for the label center. The renderer rejects missing IDs, clipped labels and overlapping labels or boxes. Inspect the final image for arrow legibility and verify any published copy in the destination.

## Presentations

Use a native presentation tool when editable slides or presenter notes are required and verify both in the delivered file. For a Markdown source and quick export, install the approved Marp CLI version with Node.js. Install a supported browser for PDF or PPTX export. Marp's default PPTX uses slide images, so choose the native workflow for editable slide objects.

```sh
npm install --no-save --package-lock=false @marp-team/marp-cli
python3 tools/deck.py examples/decision-deck.md outputs/decision-deck.html
python3 tools/deck.py examples/decision-deck.md outputs/decision-deck.pptx
```

Start with the browser preview or Markdown, then inspect the exported file. Check story flow, diagram text and any required notes in the actual output.

[Marp CLI commands and export requirements](https://github.com/marp-team/marp-cli#readme)

## Jira, documentation, models, code and cloud

Connect these through an approved connector, local export or existing tool. The kit uses source pointers and a small contract rather than assuming a vendor. For each connector record the allowed workspace, read or write operations, authentication owner, a known read-only smoke check, and observed account and target. Keep credentials in the host's secret store. For authorized changes, use the canonical source and read back the observable result. A recorded connector configuration and a verified operation have different status.

# Connect a host

Give the assistant access to the extracted workshop folder and any separately approved sources. Local file access and local-only model processing are different. Choose an approved account or runtime for sensitive work.

## ChatGPT Work or Codex on desktop

Open a project folder in Work, or choose a Local Codex environment, and select the extracted root. Grant only the file access the case needs. Start with the [setup prompt](../README.md#prompts-to-copy). If the host can run commands, verify `python3 tools/workshop.py status` after initialization. For remote tasks, verify that the same folder is still accessible or use a file-only session.

[OpenAI Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) · [Local projects and folders](https://learn.chatgpt.com/docs/projects)

## GitHub Copilot in VS Code

Open the workshop root as a folder in VS Code. Start a Copilot agent chat in that workspace and run the [setup prompt](../README.md#prompts-to-copy). To check discovery, ask Copilot to identify `AGENTS.md`, the workshop root and the project skill it would use for an architecture change. If your workspace configuration does not expose a skill automatically, use its file path from the router. Project instructions and skills stay in the shared workshop folder.

[VS Code instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) · [VS Code skill settings](https://code.visualstudio.com/docs/agents/reference/ai-settings)

## Claude Code

Start Claude Code in the workshop root. Use `/memory` to verify the instructions it loaded. Direct `AGENTS.md` discovery depends on the Claude Code version and configuration. If needed, create a root `CLAUDE.md` with this import, or add it to your existing `CLAUDE.md`:

```markdown
@AGENTS.md
```

Ask Claude Code to use the skill paths from the shared router. If you also want native skill discovery, on a filesystem that supports symlinks, expose the relevant skill directories under `.claude/skills/`. For example, from the workshop root:

```sh
mkdir -p .claude/skills
ln -s ../../.agents/skills/analyze-architecture .claude/skills/analyze-architecture
```

Leave existing entries in place. If symlinks are unavailable, continue with explicit skill paths. Use the same case files when moving from Copilot, and run the [handoff exercise](../README.md#check-a-handoff-from-copilot-to-claude-code) to verify discovery and rendering on your host.

[Claude Code project instructions](https://code.claude.com/docs/en/memory) · [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

## Claude Cowork

In Claude Desktop, open Cowork and add or select the extracted folder for the task. Grant access to that folder. Paste the setup prompt and ask Cowork to open `AGENTS.md` explicitly. The router points to the right skill files, so an installed plugin is optional. Check the reported directory and profile after setup. Ask Cowork to use the file-only procedure if its isolated runtime cannot use your host-installed Python, browser or Docker. Run those commands on the host where the approved runtime is installed and have the assistant read back their permitted artifacts. In web or mobile Cowork, follow the product's local-file connection requirements.

[Start a Cowork session](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) · [Cowork across surfaces](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)

## Other folder-based assistants

Open the same root in your editor and explicitly request `Read AGENTS.md` if it is not loaded by the host. Open the selected `SKILL.md` via the router. Keep one canonical set of files. Host-specific shortcuts may point to those files.

## File-only operation

Create the directories in the [file map](../README.md#map-and-memory), preserving any existing files. Create `workshop.json` with `schema: zgredek-workshop/v1` and string keys `name`, `setup` (draft or active), `owner_role`, `language`, `data_boundary`. Use valid JSON. Fill the three knowledge registers and a work-type profile. Use the supplied brief and ADR templates in the relevant case folder.

For each conversation, create a unique session directory with a `session.md` containing the case path, date and goal, plus a `checkpoints/` subdirectory. To interoperate with the CLI, use a name like `session-20261210T090000123456-a1b2c3d4e5f6`. In `session.md`, write the case pointer on its own line as `Case: contexts/<context>/cases/<case>`. Save dated checkpoints and one closing entry with the next step. Save the current state in the brief. If the host cannot write files, return the exact edits as a proposal and identify what could not be saved.

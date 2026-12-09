# Zgredek Architecture Workshop · Starter Kit

A small, file-based workshop for architects who want an assistant to help with recurring work and pick it up again across conversations. Start with one change request. Use the same records as you add scenarios, model reviews, decisions and presentation work.

This kit accompanies **Beyond vibe architecting** at Forum Architektów IT 2026. Its habits come from two working environments: the workshop uses MEGA's distinction between the current brief, execution history and durable decisions, and WORK's context profiles, evidence-led architecture analysis, operating tools and human review. The examples, names, data and tool configuration in this kit are generic.

## Start here

You can read or ask an assistant to explain this repository immediately after cloning. Start with this README and the examples. The local `workshop.json` is created during setup, and `python3 tools/workshop.py status` reports `not-initialized` on a fresh clone.

> Read README.md and AGENTS.md. Explain who this workshop is for, how it stores work, and what the first example does. Inspect the repository only.

Use the steps below when you want to set up your own workshop.


1. Use the **whole** starter folder as the workspace, including `.agents/`. Make a copy if you want to keep a clean template. Use one folder per access boundary. For a first run, leave connectors off and use the training case.
2. Open that folder in your assistant. Paste the setup prompt below. If you prefer the terminal, run `python3 tools/workshop.py init --name "My Architecture Workshop"`. This creates or completes the scaffold, preserves existing records and leaves a new setup in draft.
3. Answer the setup questions about your role, sources, one recurring task and data boundary. The assistant should record the profile and show the paths. Start the synthetic case from [the examples](examples/share-requests.md). Compare your result with the [worked first pass](examples/first-pass.md).
4. Open a fresh conversation in the same folder and use the resume prompt. Check the latest state against the brief and checkpoint on disk before adding real data.

The core CLI requires Python 3.10+ and a writable local filesystem. Use `py -3` on Windows if that is how Python is installed. No third-party package is needed for memory and scaffolding. [Choose an assistant](#use-the-workshop-with-your-assistant). A [file-only workflow](docs/hosts.md#file-only-operation) is available if the assistant has file editing and no terminal.

## Use the workshop with your assistant

Open the same workshop root, the folder containing this README and `AGENTS.md`, in each assistant. The shared instructions are in `AGENTS.md`, the skills are in `.agents/skills/`, and current work lives in the case brief and session files. Keep those files in the same folder when you switch assistants.

| Assistant | Setup and first check |
|---|---|
| **GitHub Copilot in VS Code** | Open the starter as the workspace folder and start a Copilot agent chat. The project already provides `AGENTS.md` and `.agents/skills/`. Use the setup prompt and ask Copilot to identify the workshop root and the analysis skill before working on the case. See [Copilot setup](docs/hosts.md#github-copilot-in-vs-code). |
| **Claude Code** | Start Claude Code from the workshop root. Use `/memory` to check loaded project instructions. If your session needs a `CLAUDE.md` entry point, import `AGENTS.md` with `@AGENTS.md`. Start through the shared router. For native skill discovery, expose the same skill folders under `.claude/skills/`. See [Claude Code setup](docs/hosts.md#claude-code). |
| **Claude Cowork** | In Claude Desktop, select the workshop folder in Cowork and paste the setup prompt. Ask Cowork to open `AGENTS.md` explicitly. The [file-only procedure](docs/hosts.md#file-only-operation) covers sessions without access to the local CLI. See [Cowork setup](docs/hosts.md#claude-cowork). |
| **ChatGPT Work or Codex** | Open the workshop as a local folder or project and use the same setup prompt. See [Work and Codex setup](docs/hosts.md#chatgpt-work-or-codex-on-desktop). |

### Check a handoff from Copilot to Claude Code

1. In Copilot, run the first prompt from the walkthrough below. Confirm the brief, case checkpoint and workday entry exist in the folder.
2. Open a fresh Claude Code session in that folder. Paste the second prompt below. Check that the summary cites the same brief and case checkpoint and finds the recorded next action.
3. In Claude Code, ask for a C2 PNG from the workshop's synthetic model. Follow the [Python rendering instructions](docs/tools.md#render-a-checked-view-to-png-with-python). Open the exported image and add its path and source view to the same case record.

> Resume service-portal/daily-totals from the files in this folder. Read AGENTS.md, cite the current brief and last case checkpoint, and tell me the recorded next action. Then render the RequestContainers C2 view of the synthetic model to PNG and link the image and source view from the same case.

The local commands and the C2 rendering have been checked. The full handoff in live Copilot and Claude Code sessions is a compatibility check for your installed versions.

## First walkthrough

Use the synthetic reporting request and follow it through two conversations. This exercises the day record, a case brief, handoff across conversations and a synchronization preview with no external account.

1. In the first conversation, run **Set up the workshop**. Then paste the prompt below. Expect a day plan, one inbox entry, a brief for `service-portal/daily-totals`, a linked case checkpoint and a dated workday entry.
2. Open a new conversation in the same folder. Paste the second prompt. Expect the same day and case brief, with the approval owner still open. The Jira fixture should show changes on both sides, and the Confluence fixture should show a conflict in the same field.
3. Use **Start or close a day** to close the day. Verify the closing note names the next action and links the work already recorded.

> Start my day with Request A from examples/share-requests.md as the only priority. Capture it in the inbox and open service-portal/daily-totals. Record a first pass in the case brief and link the case session to today's record. Keep the day open. Use the synthetic materials.

> Resume today's work from disk. Find daily-totals, tell me where we stopped and cite the brief and day entry. Preview the two synthetic Atlassian examples. Save the findings and suggested next steps in the day record.

### Features and verification

| Area | Included in the starter | Verification |
|---|---|---|
| Setup, memory and workday | Profile, inbox, case brief, decisions, separate case and daily logs, resume | Local commands exercised on clean copies |
| Architecture work and review | Analysis profiles, ADR, diagnosis, rollout and incoming-change workflows, Skill Canvas and Five-Day Challenge | Routing and local links checked |
| Jira and Confluence | Mapping, three-way field comparison, revision check and content readback | Exercised on scenarios with synthetic snapshots |
| Structurizr | Sample C1/C2 model, validation, check of selected view keys and export | Java validation and JSON/Mermaid exports verified |
| Playwright, Marp and assistant hosts | Fixture and wrappers, presentation example, Work/Codex/Cowork setup instructions | A local host blocked Chromium startup. Live Marp, Cowork and Atlassian connector runs remain unverified. |

## Prompts to copy

[Polskie prompty do skopiowania](PROMPTS.pl.md) cover the first walkthrough, daily work, architecture and Atlassian synchronization.

The [plain-language communication rule](.agents/rules/communication.md) applies from the start. Give the user the result first, explain evidence and open decisions, and ask only questions that affect the work.

**Set up the workshop**

> Read AGENTS.md in this folder and use setup-workshop. Identify this workspace from its marker, or initialize a draft if it is new. Interview me about my role, data boundary, approved sources and one repetitive architecture task. Save the answers, show the file map and propose one first work type. Start with synthetic material. Ask about consequential unknowns one at a time.

**Start or close a day**

> Rozpocznij dzień. Przejrzyj lokalny inbox i otwarte sprawy. Zapisz priorytety, kolejne kroki i dopisuj wyniki pracy do sesji dziennej.

> Zamknij dzień. Zapisz wyniki, otwarte decyzje i od czego jutro zacząć.

See [daily workflow](docs/workday.md) for resuming and command examples.

**Capture a drop**

> Capture this as an untriaged inbox item with the source and date. Link it to service-portal if the subject is clear. Leave analysis and tool actions for a separate request. [Paste text or an approved source reference.]

**Open and analyze a case**

> Read AGENTS.md. Create context service-portal and case daily-totals, type change. Use Request A from examples/share-requests.md. Start a session. Produce a first-pass brief with sourced facts, gaps, questions and the next responsible person or role. Record the outcome and close the session. Use the example data only.

**Resume without the old chat**

> Read AGENTS.md. Find service-portal/daily-totals on disk. Tell me where we stopped and cite the current brief and last relevant checkpoint. Then compare a controlled file transfer with a read interface, marking your proposal and open decisions. Continue the case and save the result.

**Prepare a design or review**

> Trace the current and proposed flows for daily totals, including a late export. Produce a C1 context view, C2 container view and a proposed ADR. Use source pointers and identify approval gaps. Verify the diagrams and note which checks you could run.

**Improve the workshop**

> Compare the checkpoints from Request A and Request B. Identify one recurring miss, cite the session evidence and draft the smallest fix to the work-type profile or skill. Use the Canvas. Test against both cases, record the result and leave adoption to me.

**Prepare a decision presentation**

> Prepare a short decision deck for the service owner. Use the case brief and proposed ADR. Open with one concrete workflow, state what the owner needs to decide and include presenter cues. Export using the available approved tool and check the output.

## Map and memory

```text
AGENTS.md                  Entry point and skill router
.agents/rules/              Authority, review, memory and handoff
.agents/skills/             Setup, memory, analysis, tool use and improvement
tools/                      Local scripts
templates/                  Brief, ADR, work type, improvement and Skill Canvas
examples/                   Training cases, C4 model, browser fixture and deck
workshop.json               Persistent identity and setup state
contexts/<context>/
  context.md                Local scope, owners, constraints and sources
  cases/<case>/
    brief.md                Current state and next step
    decisions/              Durable proposed and approved decisions
work-types/                 Your work profiles
knowledge/                  Sources, tool inventory and working agreements
inbox/                      Drops awaiting triage
sessions/<session>/         Goal and dated case checkpoints
sessions/days/<date>/       Daily priorities, entries and closing summary
improvements/               Proposals supported by observations and a retest
evidence/                   Run evidence
outputs/                    Deliverables
```

Entries starting at the identity marker are workspace material generated or maintained after setup. Back them up to a destination approved for your data. The included gitignore keeps personal workspace data out of a public source checkout by default. Keep the starter folder in the backup too so a new host has the same instructions. When multiple people work on one case, coordinate who updates the brief at a given time. Session checkpoints use independent files.

## Memory commands

Run these from the workshop root. Reuse the identifier printed by `session`.

```sh
python3 tools/workshop.py init --name "My Architecture Workshop"
python3 tools/workshop.py status
python3 tools/workshop.py context service-portal
python3 tools/workshop.py case service-portal daily-totals --type change --title "Daily service totals"
python3 tools/workshop.py drop --title "Reporting request" --source "User note" --text "Confirm who owns approval."
python3 tools/workshop.py session service-portal daily-totals --goal "First pass on the request"
python3 tools/workshop.py checkpoint SESSION-ID --text "The daily CSV is aggregate-only."
python3 tools/workshop.py checkpoint SESSION-ID --close --next-step "Confirm the approval owner" --text "First pass recorded in the brief."
python3 tools/workshop.py resume service-portal daily-totals
python3 tools/workshop.py evidence-dir service-portal daily-totals
```

For longer text, use `--file PATH` on a drop or checkpoint. Link durable records in the brief and update it at checkpoint or close. The CLI writes Markdown, and the assistant interprets it. Files persist across conversations. Automatic capture of conversations outside this workflow requires a host-specific hook or integration. The kit works without one.

## Build your own workshop

Start with `change`, `scenario`, `decision` or `review`. Add a profile from the [work-type template](templates/work-type.md) when a recurring job has its own trigger, inputs, output and review conditions. Use the [Architecture Skill Canvas](templates/skill-canvas.md) to turn your method into a skill when the assistant needs reusable judgment. Onboard other architects by running the [Five-Day Challenge](docs/five-day-challenge.md).

Register optional sources and tools only after verifying authority and availability. Keep canonical ownership explicit. Add the source pointer, scope, revision and permitted operations to `knowledge/sources.md` or `knowledge/tools.md`. [The tool guide](docs/tools.md) covers Playwright, Structurizr, presentation export and connector entry points.

## Jira and Confluence

1. **Map one case.** Use the [sync map](templates/atlassian-sync-map.md) to link the brief to exact issue and page IDs. Choose the authority per field. For example, take delivery status from Jira, decision rationale from Confluence, and the next architecture step from the brief.
2. **Verify access.** Read one known issue and one known page through an approved connector, or use approved exports. Verify site, project or space, and object ID. Store a dated snapshot of the fields and observed revision.
3. **Preview.** Compare the last verified baseline, local proposal and current remote read. Report incoming changes, outgoing proposals, changes on both sides and field conflicts with evidence and owners.
4. **Apply and verify.** For an authorized publication, reread the target and verify its version and tracked content. Use a conditional update where available. Read the result back, verify the agreed fields and any required page rendering, and advance the baseline only for verified results. Record Jira and Confluence results separately if only one succeeds.

Try the fictional cross-system exercise before using a live site. These previews intentionally flag a difference:

```sh
python3 tools/atlassian_sync.py preview examples/atlassian/jira-baseline.json examples/atlassian/jira-candidate.json examples/atlassian/jira-latest.json
python3 tools/atlassian_sync.py preview examples/atlassian/confluence-baseline.json examples/atlassian/confluence-candidate.json examples/atlassian/confluence-latest.json
```

For a real authorized write, run `python3 tools/atlassian_sync.py preflight REVIEWED.json FRESH.json` before applying and `python3 tools/atlassian_sync.py verify-fields EXPECTED_AFTER.json READBACK.json` afterwards. The script compares local snapshots. Use the approved connector for external reads and writes. The [operating guide](docs/atlassian-sync.md) explains snapshot fields, exit codes and partial writes.

**Prompt · Map my first case**

> Read AGENTS.md. Help me map this brief to Jira issue [link] and Confluence page [link]. Verify the site and object IDs with an approved read. Suggest the authority and synchronization direction for each field. Save the map and leave unresolved fields open.

**Prompt · Review changes at the start of the day**

> Rozpocznij dzień. Dla tej sprawy sprawdź wskazane dokumenty Jira i Confluence względem ostatnich zweryfikowanych wersji. Zapisz rozbieżności, ich znaczenie, źródła i kolejne działania w sesji dnia. Przygotuj podgląd zmian.

**Prompt · Prepare and verify a publication**

> Prepare an update to the approved decision section of this Confluence page and the linked Jira issue. Show the exact targets, current revisions and proposed fields. After I authorize the write, recheck both targets and verify each result by reading it back. Record successes, pending targets and conflicts separately.

## Go deeper

Use the [advanced workflows](docs/advanced-workflows.md) and [evidence worksheet](templates/evidence-review.md) when a decision needs more verification. The file comparison helper captures a baseline for named files with `python3 tools/compare_files.py snapshot evidence/baseline.json PATH` and compares it later with `python3 tools/compare_files.py check evidence/baseline.json`.

| Need | Prompt to copy |
|---|---|
| Diagnose a recurring failure | “Use the problem diagnosis workflow. Read the actual case evidence, name the competing explanations and run the smallest authorized check that can distinguish them. Record the result and update the brief.” |
| Decide after a release | “Use the rollout review workflow. Compare raw signals with the agreed cohort, outcome and guardrails. Include workarounds and missing evidence. Propose a next action and identify the person who decides.” |
| Check a substantial change before delivery | “Compare the actual candidate to the saved baseline. Check the agreed user workflow and affected references. Record what you verified, the rollback route and the next decision owner.” |
| Capture visual test evidence | “Use the local HTML fixture in examples. Run the Playwright title check and save the screenshot and result JSON. Tell me the observed outcome and host limitations.” |

## Full architecture change assessment

The [five-stage assessment map](docs/change-assessment.md) gives an equivalent for each of the 11 workflows shown on slide 19. It covers intake and submission repair, model reading and feasibility, data use cases, read-only production audit, architecture design and scenario analysis, architecture review, implementation planning and the handoff to coding. Use [the handoff template](templates/implementation-handoff.md) to link work packages to model elements, decisions and acceptance tests.

**Prompt · Run a complete change assessment**

> Assess [case] using the five-stage assessment map. Review or complete the submission, read the approved model, check data and production evidence where applicable, and prepare the current and proposed architecture. Record review findings, work packages, tests, migration and the next step before coding. Identify decisions that still need accountable approval.

**Prompt · Render diagrams from the checked model**

> Prepare separate C1 and C2 views for the observed AS-IS and proposed TO-BE. Validate the Structurizr model and export the selected views. Give each view a readable layout and render it as a PNG with the Python helper. Check labels, arrow directions and the final images before sharing.

See [Python PNG rendering](docs/tools.md#render-a-checked-view-to-png-with-python) for commands, sample layouts and verification.

## What came from the talk

| Slides | Included in the kit |
|---|---|
| 19 | Architecture assessment from intake through feasibility, design, review and implementation planning |
| 21–22 | Workspace identity, file map and case resume using brief, decisions and checkpoints |
| 23 | Entry point, skills, operational tools, authority rules and a feedback loop |
| 24 | Architecture Skill Canvas and a filled example |
| 25 | Five-Day Challenge with an observable result per day |
| 26 | Self-contained examples, setup instructions and work-conversation prompts |

---
name: run-workday
description: Start, resume, log or close a dated architecture workday spanning multiple case sessions. Use when the owner asks to begin the day, asks what happened today, or wants a daily work record.
---

# Run a workday

Read the workspace identity and the [memory rules](../../rules/memory-and-handoff.md). Use the user's local date. Pass `--date YYYY-MM-DD` if the host and user's date differ. Follow the [daily workflow](../../../docs/workday.md) for record paths and examples.

1. **Start.** On an explicit request, open or resume one dated record with `day-start`. Read the previous relevant close, then the approved inbox and briefs in scope. Identify the main thread, top priorities, hard deadlines, dependencies and next action from evidence. Show which inputs were unavailable or stale. Record agreed focus and source pointers in the day file. A new chat reuses the same day.
2. **During work.** For an open day in scope, log meaningful results, decisions, blockers, review outcomes or a changed priority. Link the case session where possible. Record what the user and agent actually did, who owns the next step, and whether work was observed, proposed or verified. Keep side tasks visible. Do not equate messages, checks or agent runtime with the user's elapsed work time. Save normal case checkpoints and brief updates as well.
3. **Resume.** Read the day file, entries and relevant case brief. Report the latest observed state and continue within authority. A read-only recap does not create a new entry by itself.
4. **Close.** On explicit request, reconcile the entries and affected briefs. Record outcomes, decisions still open, blockers and the next step for tomorrow. Close once, preserve earlier entries, and verify the result by reading it back. One person or agent coordinates entries and closure for the day.

Start and close are user commands. No independent scheduler, time tracking or new connection is required. Review only the sources already permitted for the chosen context.

---
name: keep-work-memory
description: Capture an inbox drop, open or resume a case from disk, or save checkpoints and a useful handoff across sessions and assistant hosts.
---

# Keep work memory

- For “capture this”, save input with source and date under inbox and return its path. Keep it untriaged until asked to act or an agreed triage rule applies. Save an approved reference for attachments that should stay at their source. When triaging, suggest one destination: case evidence, reusable knowledge, possible work or a record to archive. Preserve lineage.
- For a case, identify context, type and stable case ID from the request and disk. Make a case when needed, then save the outcome and acceptance from the request in its brief. Create a session and retain its ID.
- On resume use `resume CONTEXT CASE`. Read the brief, latest relevant checkpoint and decisions. Check current source state when the next action depends on it. If two cases match, offer the concrete choices. Open a new session for the new conversation and link prior evidence by path.
- At each material change use `checkpoint`. Keep detailed chronology there. When the current state changes, update the brief with the result, evidence link and next step.
- Close with `checkpoint --close --next-step ...` using the active ID. Read back the brief and closing entry. A draft, an unresolved decision and a verified output are distinct outcomes.

Use the [memory rules](../../rules/memory-and-handoff.md) and the [command examples](../../../README.md#memory-commands).

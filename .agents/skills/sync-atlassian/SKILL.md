---
name: sync-atlassian
description: Preview or apply an explicitly authorized change between workshop records and mapped Jira issues or Confluence pages. Use for discrepancy reviews, draft publication and post-write verification.
---

# Synchronize a mapped Atlassian record

1. Open the case brief, [map template](../../../templates/atlassian-sync-map.md) and [operating guide](../../../docs/atlassian-sync.md). Confirm connector account, exact site, Jira project or Confluence space and target ID through a scoped read. A site mismatch blocks that target.
2. Follow [incoming review](../review-incoming-changes/SKILL.md). Collect a fresh read of each mapped object. Record capture time, revision or update marker and the exact fields observed. Missing values and tool failures remain unverified. If a target is missing, verify it through its exact ID before considering repair.
3. Compare the last verified baseline, current local proposal and observed remote fields. Use the script for direction and conflicts. Review changes in meaning, scope, ownership and status. Deliver one discrepancy summary across both systems, with evidence and action owners. Reading, detecting or drafting changes does not authorize applying them.
4. For a requested write, prepare exact target, expected revision, fields, intended content, decision authority and data scope. Use the authorization granted for that operation. Reread immediately before writing and run preflight. If revision or captured fields differ, stop that write and prepare a new preview. Use an atomic version precondition if the connector supports it. If the operation requires atomic protection and the connector lacks it, keep that write pending.
5. Apply only the agreed narrow changes. Capture the mutation receipt and read the target again. Verify changed fields, expected preserved sections where relevant and hosted links or images that matter. Record result per target. If a write timed out, reread before any retry. If Jira succeeds and Confluence fails, report partial completion and preserve the successful receipt. Advance the baseline only for independently verified results.

File snapshots are limited to explicitly tracked fields. Review the actual published page for formatting, images, attachments and permissions when the task depends on them.

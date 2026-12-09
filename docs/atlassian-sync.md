# Jira and Confluence synchronization

Start with one Jira issue and one Confluence page. Open the [sync map](../templates/atlassian-sync-map.md) beside the case brief. Identify which source owns each concern. For example, Jira can own the delivery status and Confluence the approved decision rationale. The local brief can link to both and hold the next architecture step. Use labels such as observed, proposed, authorized and verified when recording outcomes.

## Connect or use exports

Use an approved Atlassian MCP connector in the assistant host or use exports you are allowed to process. Before working, read one known Jira issue and one known Confluence page. Confirm the returned account, site and permissions. If the intended site or page is unavailable, state the gap and proceed with approved snapshots where available. Record exact IDs, accessible fields, capture timestamp and source links. Keep credentials in the host's secret store.

[Atlassian connection verification](https://support.atlassian.com/atlassian-ai-gateway/docs/troubleshoot-and-verify-your-setup/)

## Preview with local snapshots

Each JSON snapshot contains a schema, a canonical HTTPS site origin, product, stable object ID, revision marker and fields. The revision is the value observed from the actual source: for example a Confluence page version or a Jira update marker exposed by your connector. Record the timestamp and source separately in the map. Choose stable field names and a consistent representation. When applying, include selected fields whose preservation matters. The candidate uses the same keys as the baseline and latest read. Preserve paragraph breaks, links and field types. A missing read must not be encoded as an empty replacement.

```sh
python3 tools/atlassian_sync.py preview examples/atlassian/jira-baseline.json examples/atlassian/jira-candidate.json examples/atlassian/jira-latest.json
python3 tools/atlassian_sync.py preview examples/atlassian/confluence-baseline.json examples/atlassian/confluence-candidate.json examples/atlassian/confluence-latest.json
```

The example Jira issue has changes in different fields on both sides. The Confluence example has competing updates to the same field. Both require review. The script prints field names and states. It compares values exactly after JSON serialization. An architect still reviews meaning and prepares an explicit action.

## Apply an agreed change

1. Inspect the preview and resolve discrepancies with the people who own the fields. Record the exact approved target, intended values and reviewed remote revision.
2. Collect another fresh remote read. Compare it to the reviewed remote snapshot with `python3 tools/atlassian_sync.py preflight REVIEWED.json FRESH.json`. This checks the selected values and revision. If it differs, review the new state. A read followed by a write can race. Prefer a conditional write using the observed version where the connector supports it.
3. Apply the authorized change through the approved connector. Read the object back from the same site. Run `python3 tools/atlassian_sync.py verify-fields EXPECTED_AFTER.json READBACK.json`. Confirm the write receipt, actual revision and any required rendering, attachments or links separately. This check compares only the selected final values.
4. Record the result per target and keep a copy of the verified read as the new baseline. In a partially completed batch, record what succeeded and resume only what is still pending. If a write result is unknown, reread before retrying.

Exit codes: 0 is a usable comparison or matching check. A code of 1 flags a conflict, changes on both sides, or a mismatch. A code of 2 flags invalid inputs. The helper is file-based and makes no service calls.

## Prompts to copy

> Review changes since the last verified baseline for the mapped Jira issue and Confluence page. Use only our approved site. Group discrepancies by problem, cite the affected revision and tell me what needs a decision. Prepare a preview.

> Prepare publication of the approved decision section only. Show the exact page and current revision, the proposed change and what you will verify. After I authorize that write, recheck the revision and read back the delivered page.

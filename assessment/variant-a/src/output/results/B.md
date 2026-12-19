# B | Can the weekly report use individual resolution times?

## Goal
The weekly reporting consumer needs a resolution timestamp for each request [B2]. Decide whether the supplied access and data support that report.

## Evidence
> [B1] The Request Portal owner approves reading aggregate metrics.

> [B2] Weekly reporting requires individual request resolution timestamps.

> [B3] The authoritative definition of “resolved” is unavailable.

> [B4] The daily CSV contains no request-level entries.

## Findings
- Access. Aggregate approval does not cover individual timestamps [B1] [B2]. Authorization for that use is unconfirmed.
- Data. The CSV cannot supply per-request timestamps [B2] [B4]. A different source would need verification even if access were granted.
- Meaning. There is no authoritative resolution event to use [B3]. For example, choosing first closure instead of final closure after reopening could change the week of attribution.

## Impact
The proposed report needs a metric definition, a verified source and a separate access decision [B1] [B2] [B3] [B4]. If individual data is retained, purpose, minimum fields and retention need review. No such retention is assumed.

## Options
- Ask whether a producer-calculated weekly aggregate would meet the underlying need [B1] [B2]. It reduces exposure but loses per-request detail. Confirm whether the revised scope and metric would be acceptable [B3].
- Require a separate scope decision and a verified event source for individual reporting [B1] [B2] [B4]. This preserves detail at a higher access and audit cost. Validate coverage on fictional records before designing ingestion.

## Verification
Request a row-level export under aggregate-only permission. Expect it to stay blocked [B1] [B2]. Try a request closed on Sunday, reopened and closed again on Monday. Expect no week assignment until the definition is agreed [B3]. A file containing only aggregate counts must never yield reconstructed individual timestamps [B4].

## Handoff
Keep individual extraction on hold [B1] [B4]. Ask the portal owner to identify the authority for detailed access and a candidate source [B1] [B4]. Without both, detailed ingestion remains blocked. Ask the reporting lead to nominate the metric owner and resolve the reopened case before calculation [B3]. The architect can compare synthetic reporting designs now. Final authority for detailed access is unknown [B1].

Decision: pending human review

Model changes: none

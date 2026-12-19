# C | When may an operator correct an invoice?

## Goal
An operator requests invoice correction even on the day after period close [C2]. Determine which part could proceed under the current rule [C1].

## Evidence
> [C1] Current approved business rule. An invoice may be corrected only before the billing period closes.

> [C2] Feature request. Let an operator correct an invoice, including on the day after the billing period closes.

> [C3] Training model. Billing owns invoices and period status. Its Invoice Register and Period Calendar are separate components. An invoice read interface supplies the monthly report.

> [C4] Control note. Each correction must record the operator, the reason and the original invoice reference. The list of roles allowed to correct an invoice has not been supplied.

## Findings
The post-close request conflicts with the approved rule [C1] [C2]. The request cannot override the rule. Even an open period is insufficient to establish operator authorization [C4]. A period may close between opening a screen and saving a correction, so the design should check the authoritative state at commit [C1] [C3].

## Impact
- Requirements and process. Separate the permitted time window from the requested exception. Propose checking access and period status before recording any correction [C1] [C2] [C4].
- Billing and data. Coordinate the Invoice Register and Period Calendar so that a stale period snapshot cannot authorize a write. Preserve the invoice reference [C3] [C4].
- Interface and reports. The monthly report consumes invoice data [C3]. Check whether corrections change the read contract or reporting totals. Neither effect is established.
- Audit and permissions. Propose a role check and a traceable audit entry containing the three required fields [C4]. The authorized role list remains unknown.

## Options
- Limit the design to pre-close corrections [C1]. This supports part of the need with a smaller control change. Validate the save-time check and obtain the role list [C3] [C4].
- Refer the post-close exception for a separate policy decision [C1] [C2]. This delays coverage but allows scrutiny of reporting and audit implications before changing the rule [C3] [C4]. Leave the exception disabled.

## Verification
With a confirmed role and open period, expect one correction and an audit entry with operator, reason and original invoice reference [C4]. Replay the same request and expect no duplicate. At closure, after closure or when period status is unavailable, expect no write [C1] [C3]. Repeat with a stale open screen after closure. An unverified role must also fail the check [C4]. Reconcile the proposed read output against the monthly report [C3].

## Handoff
Block the post-close path [C1] [C2]. Ask the proposed Billing policy owner to resolve the exception before scope expansion [C1] [C2]. Ask the controls lead to identify permitted roles before enabling any write [C4]. The architect can review a synthetic pre-close design with the reporting team now [C3]. Final approval authority is unknown.

Decision: pending human review

Model changes: none

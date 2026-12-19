# A | Daily category totals by 09:00

## Goal
Analytics wants daily totals by category in its reporting store by 09:00 [A2]. Decide what to investigate before automating delivery.

## Evidence
> [A1] The service team downloads totals manually from the Request Portal every morning.

> [A2] Analytics wants daily totals by category in its reporting store, visible by 09:00.

> [A3] The portal team confirms that the current daily CSV contains aggregate totals.

> [A4] Analytics owns the reporting store.

> [A5] The owner who can approve sharing the aggregates is unknown.

## Findings
Target ownership grants no demonstrated authority to release the source data [A4] [A5]. The confirmed aggregate file may lack the category breakdown requested by Analytics [A2] [A3]. The time zone and the reporting window for 09:00 are unspecified [A2].

## Impact
The manual step may move to a scheduled export and a monitored load [A1] [A2]. Reporting needs a way to distinguish a late delivery from a genuine zero count [A2]. These are proposed changes.

## Options
- Controlled file transfer could reuse the export if categories and timing fit [A2] [A3]. It adds retry and duplicate handling. Check a sample schema and export schedule first.
- An aggregate read interface could isolate consumers from file layout changes [A2] [A3]. It adds a service to operate. Check whether a supported endpoint exists and measure freshness on synthetic data before selecting it.

## Verification
For an agreed reporting date and time zone, load two categories with known counts. Check the visible totals by 09:00 [A2]. Replay the same export and expect unchanged counts. Withhold the file and expect an explicit late status rather than fresh zeroes. With no approval, expect no live transfer [A5].

## Handoff
Hold live sharing [A5]. Ask the portal team to identify the approver and confirm category coverage [A3] [A5]. Ask Analytics to define the reporting window, time zone and late-file behavior [A2]. Until then the architect can compare synthetic delivery paths, but cannot select a schedule or confirm the service target [A2].

Decision: pending human review

Model changes: none

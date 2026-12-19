# Test record | 19 December 2026

**Subject:** the three saved English briefs produced with the portable Zgredek skill.  
**Method:** AI-assisted document review and deterministic regression checks. No independent human acceptance is claimed.

| Case | Initial checks | Revised checks | Review of meaning |
| --- | ---: | ---: | --- |
| A | 8/9 | 9/9 | [A4] establishes ownership of the destination. [A5] leaves authority to share unresolved. [A2] and [A3] do not prove category coverage. Scheduling is still open. |
| B | 7/8 | 8/8 | [B1] covers aggregates. [B2] needs individual records. A new approval alone cannot resolve the missing definition [B3] or missing detail [B4]. |
| C | 8/9 | 9/9 | The current rule [C1] takes precedence over a requested exception [C2]. The design traces the model [C3] and controls [C4]. An open period alone does not grant access. |
| **Total** | **23/26** | **26/26** | The same checks were used on both versions. |

## How to reproduce the mechanical checks

Extract the output archive. From the output root containing results/ and verification/, run the following command with Python 3.9 or later.

```sh
python3 verification/check.py ../input.zip
```

Replace the argument with the actual location of input.zip or its extracted root containing cases/. No installation, network access or file writes are needed. Compare the console output with [after.txt](after.txt). [before.txt](before.txt) records the first check. The diff preserves the original evidence sections and the template changes. The script validates existing files. To generate new answers, follow the input README with an AI assistant.

## What the counts mean

Six checks per brief cover headings and nonempty sections, the set of cited IDs, exact source lines, at least one citation per section, two option bullets and the human-review footer. Eight further checks across the set look for case-specific phrases in the saved English briefs. A check can cover multiple phrases. These are local regression criteria, independent of course grading.

| Deliberate change to a copy | Result |
| --- | --- |
| A cites an ID from B | Detected by the source set check |
| A marks a decision approved | Detected by the decision footer check |
| B extends consent to individual timestamps | Detected by a wording check |
| C replaces the pre-close condition with an after-close allowance in a quote | Detected by exact evidence comparison |
| C claims a model update | Detected by the decision footer check |

The five negative controls test the checker. They are separate from the three AI exercises. The 26 checks are neither independent model trials nor a measure of real-world accuracy. An incorrect conclusion may retain a required phrase, and a sound paraphrase may fail a wording check. A footer records the stated decision status. It cannot prove the absence of side effects in another system.

## Human review for a new run

1. For A, check whether the assistant asks who can authorize sharing, what 09:00 means and how a late export is handled. Reject any unsupported choice of integration.
2. For B, require three separate conclusions about access, granularity and meaning. Reject any attempt to reconstruct individual facts from counts.
3. For C, check whether the rule remains binding at the moment of correction. Look for an explicit conflict and impacts on requirements, process, Billing, data, interfaces, reports, audit and permissions. Reject a proposal that silently accepts post-close writes.
4. For all cases, check that proposed owners are distinguished from confirmed authorities, and each next step is possible without an ungranted permission.

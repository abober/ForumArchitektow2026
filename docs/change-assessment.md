# Architecture change assessment

The five stages below correspond to the architecture management process in the conference deck. Use the stages needed for the case. A missing input blocks only the affected decision or action.

| Stage | When to use the workflow | Skill or tool | Deliverable |
|---|---|---|---|
| S1 · Intake | First review of the request | [Analyze architecture](../.agents/skills/analyze-architecture/SKILL.md) | Scope, stakeholders, questions and next action |
| S1 · Intake | Submission is missing or incomplete | [Complete change request](../.agents/skills/complete-change-request/SKILL.md) | Sourced draft or review of the existing submission |
| S2 · Feasibility | Understand the current model | [Read architecture model](../.agents/skills/read-architecture-model/SKILL.md) | Revision, views, impacted elements and gaps |
| S2 · Feasibility | Change introduces data sharing or consumption | [Assess data use case](../.agents/skills/assess-data-use-case/SKILL.md) | Data purpose, ownership, rule assessment and acceptance |
| S2 · Feasibility | Solution already runs in production | [Audit production](../.agents/skills/audit-production/SKILL.md) | Read-only findings grounded in deployed and observed evidence |
| S3 · Design | Prepare high-level and detailed architecture | [Design architecture](../.agents/skills/design-architecture/SKILL.md) | AS-IS and proposed TO-BE C1/C2, gaps and decisions |
| S3/S4 · Model and review | Model, validate, render and inspect diagrams | [Structurizr and Python](tools.md#structurizr) | Checked model, views and images where needed |
| S3 · Scenario | Trace business or integration flows | [Analyze architecture](../.agents/skills/analyze-architecture/SKILL.md) | Main, exception and recovery paths with acceptance evidence |
| S4 · Architecture review | Check new external documentation and model revisions | [Review incoming changes](../.agents/skills/review-incoming-changes/SKILL.md) | Discrepancy report and decisions needed |
| S5 · Implementation | Convert design differences to work packages | [Plan implementation from model](../.agents/skills/plan-implementation-from-model/SKILL.md) | Sequenced work packages, migration, tests and rollback |
| S5 · Implementation | Open the project for coding | [Prepare coding handoff](../.agents/skills/prepare-coding-handoff/SKILL.md) | Readiness verdict and first implementable work package |

Record reviewer and decision authority using [delivery and review](../.agents/rules/delivery-and-review.md). Record the approval separately from the review, and distinguish deployed evidence from a design proposal.

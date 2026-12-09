---
name: analyze-architecture
description: Assess an architecture change, business or integration scenario, design option or release review with scoped sources, C4 views, proposed decisions and validation.
---

# Analyze architecture

Read the brief, context and matching work-type profile. Capture the requested outcome, affected users, constraints, decision owner and acceptance. Open the sources with authority over each material point. Preserve uncertainties and partial results when sources are unavailable.

1. **Intake.** Establish need, scope, stakeholders, data owners and unknowns. Convert material unknowns into actionable questions with owners and impact.
2. **Feasibility.** Inspect the current behavior, contracts, responsibilities, dependencies and operational constraints. For scenarios, follow the normal, exception and recovery paths to a verifiable outcome. Consider duplicate, late or uncertain results when relevant.
3. **Design.** Compare viable options, including the smallest feasible change where appropriate. Describe AS-IS and proposed TO-BE at the scale the decision needs. Use separate C1 context and C2 container views when system boundaries, users or integration responsibilities matter. Link each material claim to evidence and record gaps, trade-offs and approval needs. Use the [ADR template](../../../templates/adr.md).
4. **Review.** Review traceability, quality attributes, operability, data ownership and failure cases. For release evidence, inspect raw signals before summaries. Check cohort, time, coverage, workarounds and the actual outcome against the agreed criteria. Tag your recommendation with status and a human owner.
5. **Implementation plan.** Link change packages to decisions and acceptance. Include migration, compatibility, validation, dependencies and rollback where material. Deliver the artifacts requested in the brief, update the current state and close the session.

Use the steps that fit the type. A first pass can end at scoped questions if specifically requested. Break a large analysis into a hypothesis, specific check and observable outcome. Keep unrelated work moving when a decision blocks one branch.

Use the [change assessment map](../../../docs/change-assessment.md) to route specialized steps and check coverage across intake, feasibility, design, review and delivery planning.

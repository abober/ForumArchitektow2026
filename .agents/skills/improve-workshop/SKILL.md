---
name: improve-workshop
description: Turn repeated architecture work or a documented failure into a skill, rule, tool or workflow change, then verify it on representative cases.
---

# Improve the workshop

1. Read two relevant case outcomes or begin with the observations available and label coverage. Cite the session and observed behavior. Look for repetition, missing context, incorrect tool choice, weak verification or rework.
2. Save an improvement proposal under `improvements/` with signal, impact, likely cause, proposed change, owner, verification and status. Distinguish a missing capability from a missed instruction or a bad source.
3. Choose the smallest durable change: add a source pointer, clarify a work-type profile, strengthen a rule, add a skill for judgment, or add a deterministic check/tool. Use the [Architecture Skill Canvas](../../../templates/skill-canvas.md) and the [Five-Day Challenge](../../../docs/five-day-challenge.md).
4. Place a new reusable skill in `.agents/skills/<name>/SKILL.md` with a discriminating description. Link it from the router. Keep details near the skill and keep runtime setup in the tool register. Test the original case and a contrasting case, ideally with a fresh conversation.
5. Record what worked, remaining limits and whether the owner adopted the change. Suggest improvements on closing substantive work when there is a concrete signal. Apply rule or authority changes only with the owner's explicit decision.

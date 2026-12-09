# Scale up when the work needs it

| Situation | Workflow |
|---|---|
| Attempts keep failing or evidence disagrees | [Diagnose the problem](../.agents/skills/diagnose-problem/SKILL.md). Run one check that separates the plausible explanations. |
| A trial is over and someone wants to expand it | [Review the rollout](../.agents/skills/review-rollout/SKILL.md). Verify the agreed outcome, cohort and guardrails against raw evidence. |
| Documents or models changed in another system | [Review incoming changes](../.agents/skills/review-incoming-changes/SKILL.md). Compare to the last accepted revision before synchronizing. |
| You are handing over a substantial change | [Review the deliverable](../.agents/rules/delivery-and-review.md). Compare actual results, check affected references and name the next decision owner. |

## File checks

The comparison helper records SHA-256 digests for an explicit list of workshop files. Capture the baseline before editing. Use a new snapshot file for each revision. Store these under the case evidence directory.

```sh
python3 tools/compare_files.py snapshot evidence/baseline.json examples/workspace.dsl
python3 tools/compare_files.py check evidence/baseline.json
```

The check reports identical, changed or missing for each recorded path. It returns 1 for changed or missing files and 2 for invalid inputs. List dependencies explicitly. A digest change proves that bytes changed. Check the actual model, workflow or rendered output to establish the effect. The baseline is a fingerprint, so use your versioned source to restore content.

## Example request

> Use the evidence worksheet on our daily reporting trial. Compare what the dashboard showed with the raw observations. Check whether a late source export still let the reporting team see valid data at the agreed time. Save a recommendation and note who decides whether the trial expands.

The workshop adapts practical patterns from WORK and MEGA: scoped delivery and review, verification of incoming changes, discriminating tests, before/after evidence and risk-based rollout decisions.

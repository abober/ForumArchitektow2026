# Zgredek | Architecture change assessment

**AI-First · Variant A · 19 December 2026**

A solution architect needs to know what can safely proceed when a request sounds specific but lacks evidence. The skill turns one short request into a decision brief. Each brief keeps source text, findings and proposed actions separate. A person retains approval authority.

## Start with Pupilia

[Can a shopper collect today?](results/D.md) · [14 decisions](results/decisions.md) · [Method, limitations and CLI test](verification/pupilia-report.md)

A carrier has closed a shipment, but the store has only one of two parcels. Zgredek recommends waiting for the store to confirm the entire agreed order. Even then, collection requires a separate entitlement check. Case D uses the same skill as A–C. Only the input and assessment materials have changed.

## Earlier examples and regression evidence

| Brief | Review question | Result of this exercise |
| --- | --- | --- |
| [A · Daily totals](results/A.md) | Can the proposed delivery meet the target? | Check category coverage, authority, time zone and late delivery. Compare file transfer with an aggregate interface on synthetic data. |
| [B · Resolution time](results/B.md) | Does aggregate access support a detailed report? | No evidence of detailed permission, individual records or an agreed resolution event. Hold extraction. |
| [C · Correction window](results/C.md) | Can a request extend an approved time window? | Preserve the pre-close rule. Refer the exception for a policy decision. Verify roles before enabling writes. |

For a second demonstration, compare A and B. Both mention reporting. An aggregate CSV may be a candidate in A. In B, a CSV with no individual entries cannot support the requested metric, even if detailed access were later approved. C tests a different risk. The phrase “only before” determines which change an architect may propose.

## How AI was used

1. **Context.** The public Forum Architektów IT 2026 workshop provided the analysis stages and two training cases. AI helped isolate one task, remove worked answers from the input, add source IDs and create a fictional third case based on the Architecture Lab invoice scenario. Only the numbered statements are admissible evidence.
2. **Generation.** The AI assistant in ChatGPT applied the portable skill as written instructions to each case in the same working conversation. The request is in the input README. No external model endpoint, live business system or full workshop installation was invoked. The assistant had seen the teaching material. These are known-case exercises with AI-assisted revision.
3. **Review and correction.** The initial briefs cited source IDs but paraphrased the evidence. A review introduced a stricter, project-specific check for exact source lines. All three initial evidence sections failed it. The brief template and review rule were revised. The assistant replaced paraphrases with verbatim numbered lines and clarified handoff evidence. See [the revision record](verification/revision-to-initial.diff), which shows the final files first and the earlier text second.
4. **Verification.** A separate offline Python program checked the saved texts against the numbered inputs. It also injected five isolated faults into in-memory copies. The [test report](verification/report.md) documents results, scope and limitations. A human reviewer should still compare each conclusion with the cited statements.

## What exists and what remains open

- **Implemented in this submission.** A standalone instruction-based skill, two local references, four case inputs, four example outputs and a repeatable text checker. The checker is optional and separate from the skill.
- **Experiment.** These exercises demonstrate first-review behavior on a small known set. The verification sections inside the briefs describe proposed business tests. No real file transfer, role enforcement, billing transaction or production test occurred.
- **Outside the tested scope.** Full Architecture Lab orchestration, live retrieval, persistent case history, independent approval and canonical model updates. C adapts selected goals of TEST-E2E-001. It does not certify the full twelve-stage workflow.

## Sources and adaptation

[Zgredek Architecture Workshop](https://github.com/abober/ForumArchitektow2026) · [original skill](https://github.com/abober/ForumArchitektow2026/blob/main/.agents/skills/analyze-architecture/SKILL.md) · [training requests](https://github.com/abober/ForumArchitektow2026/blob/main/examples/share-requests.md) · [worked first pass](https://github.com/abober/ForumArchitektow2026/blob/main/examples/first-pass.md)

The original workshop provided the method. The assessment edition bundles its own review rules and output format. Its first-review scope avoids external access, a local profile and installation of the full toolchain. The public worked answer is background material only. The three original outputs were produced for this exercise.

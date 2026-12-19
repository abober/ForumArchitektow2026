# Pupilia | When is a pickup promise safe?

**19 December 2026 · Case D · Review by the same AI assistant that prepared the exercise**

## Finding

Sending a customer to a store requires a different level of evidence from showing an offer. The current warehouse file, a till snapshot and a carrier update each say something useful. None establishes that the complete agreed order can be handed over. Require store confirmation of that fact. Verify the visitor separately at the counter.

The [brief](../results/D.md) compares a warehouse-to-store rehearsal with a dedicated store allocation. The [decision table](../results/decisions.md) records the supplementary probe outcomes.

| Boundary | Decision observed | Why this matters |
| --- | --- | --- |
| 60 vs 61 seconds | Only the first passes the age check. | Fresh data alone says nothing about staffing or capacity. |
| Checkout vs amendment | Refuse a partial hold. Allow an authorized, settled reduction agreed after payment. | Applying the same rule across both stages would block a legitimate exception. |
| Transport vs receipt | Hold back the notification if one parcel is missing. | The store must reconcile against the current agreed set. |
| Lookup vs handover | Refuse an order number as sole proof. Reconcile a lost acknowledgement. | A retry might issue goods twice or cause an unjustified refund. |
| Online vs phone | Leave telephone duration open. | A staff request does not establish a policy. |

## Method and evidence

The original portable skill was held constant. The assistant reviewed the case overview, relevant sections of four interviews and the ERP replenishment mock-up. It prepared twelve English summaries and the expected decisions before drafting the case D output. It applied the instructions in ChatGPT and produced the brief and a follow-up table in the same session. A formatting step copied the numbered evidence lines into the brief. The exact-copy check tests document integrity. The same assistant knew the answer key. Treat this as a worked test with explicit criteria, without independent or blinded evaluation.

- **14/14** saved verdicts matched the [local criteria](criteria.json) and included the required source identifiers. Reason text was checked for presence only.
- **6/6** brief checks passed for structure, source set, exact evidence, citations, options and decision footer.
- **3/3** deliberately damaged copies were detected. They changed a partial hold, replaced physical receipt evidence with the freshness rule and resolved an unknown handover without evidence.

Run from the extracted output directory with Python 3.9+ and adjust the input path as needed.

```sh
python3 verification/pupilia.py ../input.zip
python3 verification/check.py ../input.zip
```

The first command checks D against [the recorded run](pupilia-run.txt). The second rechecks the previous A–C outputs. Neither command calls AI. For a fresh model run use the input README in a new conversation and keep the output archive closed. Ask a separate reviewer to inspect whether the reasons actually justify the verdicts.

## Original workshop check

A clean local export of [upstream 3a740a1](https://github.com/abober/ForumArchitektow2026/commit/3a740a122c5181c12940a004620e56ca19f3c15a) ran the original Python CLI with Python 3.12.16 and no connectors. After initialization, a training context, pickup case and session were opened. The assistant wrote the brief, saved the analysis and recorded a closing checkpoint. A separate resume command located the case and session. The closing next step matched the brief. Both local outputs matched the submitted files byte for byte. See [the recorded readback](workshop-run.txt).

The CLI manages work records. ChatGPT performed the analysis. There was no live purchase, reservation, exchange of identifiers, second assistant session or test of the actual store system. Release approval, timekeeping authority and capacity thresholds remain open.

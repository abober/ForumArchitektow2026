# D | Pupilia · Can a customer collect today?

## Goal
Give a shopper a reliable pickup answer. A positive stock count alone cannot justify a trip to the store [D1] [D3] [D9]. The architect needs to separate what the site can offer, what checkout can hold and what staff can actually hand over [D5] [D6] [D11].

## Evidence
> [D1] Today a store may put an item aside after a call. A paper note and shift handover carry that information. The till can still show the unit as available.

> [D2] The current online shop has no direct view of shop-floor inventory. Its integration component exchanges files with ERP. The product owner recalls roughly four warehouse stock feeds per day. ERP relays orders to the warehouse system.

> [D3] In the demonstration replenishment screen, the displayed store quantity comes from a previous till sync. Staff are warned that a physical check may be necessary.

> [D4] Staff would like Aport to track telephone holds across shifts and flag missing stock. Sales prioritizes online orders for the first pickup release. The inclusion and duration of telephone holds remain undecided.

> [D5] Two proposed pickup routes exist. A store prepares a paid order from a dedicated online allocation, or a warehouse sends the order to the chosen store. The dedicated allocation is unavailable to walk-in sales.

> [D6] The target design allows a 15-minute reservation for the entire basket only. Availability older than 60 seconds cannot support a claim about current stock.

> [D7] Store space and staffing constrain the pickup slot. A manager may restrict new pickups. A missing item should be flagged for investigation.

> [D8] For a paid order with a shortage, customer service can agree a change with the buyer. An authorized person handles the amendment and financial adjustment. A reduced order is one possible outcome.

> [D9] The store confirms readiness when the full agreed set is physically available to hand over. A carrier can close a shipment while the store has received only part of it.

> [D10] Sales proposes three store opening days for collection. On expiry, staff must check the goods and address failed notification. Goods disposition and payment outcome need separate tracking.

> [D11] An order number can locate a case. Staff must verify entitlement separately. A connection can fail immediately after physical handover. The outcome must be established before another issue or a refund.

> [D12] Tropek may put items in the cart on request. It cannot reserve, order or pay. Aport supports staff through upstream systems. Neither assistant makes financial or contractual decisions. Customer data, order numbers and collection codes must stay out of the model.

## Findings
1. **Stock evidence.** A bag held by phone may still appear for sale [D1]. The existing warehouse feed and the replenishment screen do not prove current, pickup-eligible store stock [D2] [D3]. The indicated frequency is approximate. At 60 seconds the age check alone passes. At 61 seconds suppress a current-stock claim [D6]. Missing timestamps should fail safely.
2. **Different commitments.** A 15-minute whole-basket hold precedes purchase [D6]. A later shortage can lead to a smaller paid order only through an authorized, agreed change and settlement [D8]. Do not reuse the timer for telephone holds [D4] or for the proposed three store opening days [D10].
3. **Readiness.** The chosen route determines the evidence needed. For a local pick, check the dedicated allocation and actual preparation capacity [D5] [D7]. For a forwarded shipment, reconcile parcels with agreed lines at the store. A carrier completion event alone is insufficient [D9]. In either route, wait for the full agreed set.
4. **Release.** Locate the order, verify entitlement separately, then record handover [D11]. Keep identifiers in the transactional interface. Tropek may assist with the cart. Reservation belongs outside the assistant, and the model must never see a pickup code [D12].

## Impact
The existing integration through ERP carries warehouse information [D2]. A proposed checkout service needs a timestamped store allocation, a capacity decision and one all-or-nothing hold operation [D5] [D6] [D7]. The till must respect the allocation. Aport could show the store task while the responsible system records physical readiness [D9] [D12]. Support needs the latest agreed order revision and a separate view of payment and goods outcomes [D8] [D10]. System ownership, clock source and retry contracts remain open.

## Options
- **Pilot warehouse-to-store pickup first.** Retain the warehouse route and add a store receipt checklist against the agreed order. It avoids claiming shelf availability but adds transport time. Pilot only after validating checkout freshness, hold integrity, capacity and a store readiness signal [D2] [D5] [D6] [D7] [D9].
- **Enable local pickup from dedicated units.** A shorter lead time is possible. It costs shelf space, staff time and new coordination between checkout, allocation and the till. Prove that two buyers cannot take the last eligible unit and that a missing unit is quarantined pending a count [D1] [D5] [D7].

## Verification
- Test the 60/61-second boundary. When any line is unavailable, no partial hold should remain. Simulate expiry and a late payment callback. Escalate an unresolved payment rather than silently recreating a hold [D6] [D8].
- Deliver one of two parcels, then replay its receipt. Expect no ready message. Receive the missing parcel and confirm the complete agreed set. Expect one notification [D9]. Count only opening days and handle a failed notice before deciding what happens to funds and goods [D10].
- Disconnect immediately after physical release. Freeze repeat issue and refund until the record is reconciled. Retry the same proposed operation ID and check for a single outcome [D11]. Inspect model inputs for prohibited identifiers [D12].

## Handoff
Propose a warehouse-route rehearsal. Block a live promise until the store, checkout and support teams demonstrate completeness and safe recovery [D6] [D9] [D11]. Ask Sales to settle telephone scope and deadline rules [D4] [D10]. Ask Operations to define capacity thresholds and IT to nominate the allocation authority [D5] [D7]. If the rehearsal fails, disable new pickup offers and preserve open orders for reconciliation. Final release authority is unknown.

Decision: pending human review

Model changes: none

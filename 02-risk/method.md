# How MonsoonDesk evaluates risk

**R00 · Clauses 6.1, 6.3 and 8 · Security Lead · Fictional case · 18 December 2026**

Process owners review assets and data flows quarterly, after incidents and before significant changes in vendors, regions, staffing, products or law. For each credible event, record the weakness, affected assets, confidentiality (C), integrity (I) or availability (A) loss, business consequence, accountable owner and current safeguards. Include people, suppliers and physical events. A second scorer challenges each estimate. The Security Lead records disagreements and uses the more severe credible case until evidence resolves them.

## Two scales and three points in time

Use the next 12 months. Choose the highest applicable impact dimension. Probability bands are judgement aids for this exercise. Compare incidents, control tests and supplier reports with similar scenarios. Do not treat scores as monetary estimates.

| Rating | Likelihood of the event | Worst credible consequence |
|---|---|---|
| 1 | Rare, below 5% | Internal inconvenience, no customer effect |
| 2 | Unlikely, 5% to below 20% | Local rework or brief degradation under one hour |
| 3 | Possible, 20% to below 50% | Limited customer disruption of 1–4 hours or recoverable record error |
| 4 | Likely, 50% to below 80% | Single-tenant sensitive disclosure, missed binding deadline or outage over 4 hours |
| 5 | Very likely, at least 80% | Cross-tenant disclosure, irrecoverable material loss or outage over 24 hours |

Multiply likelihood by impact. **Inherent** assumes no safeguards. **Current** reflects measures operating at the snapshot date. **Target** is a forecast after planned work. A target equal to current means maintain the existing controls. Reducing likelihood requires prevention evidence. Reducing impact requires proof of containment or recovery. Ratings are ordinal, so compare bands and do not add scores across events.

| Current score | Decision rule | Action clock from identification or escalation |
|---|---|---|
| 1–4 Low | Owner may accept with rationale | Recheck quarterly |
| 5–9 Moderate | Owner and Security Lead may accept with evidence and review date | Confirm within 30 days, recheck quarterly |
| 10–15 High | CEO approves time-limited continued operation with interim safeguards. Treatment required. | Contain immediately and remediate in 30 days |
| 16–25 Critical | Suspend exposed activity and escalate immediately to CEO | Contain within 24 hours and reassess before restart |

A legal or contractual breach cannot be waived by scoring. Escalate to counsel and address it regardless of band. Prioritize binding deadlines, then higher current score, impact and exposure duration. Choose reduction, avoidance, sharing or informed retention. Compare selected measures with all Annex A references, document additional measures where necessary and obtain risk-owner approval before work starts. After testing, rescore, obtain required acceptance, update the SoA and schedule a review. Escalate missed dates to the CEO the same day.

## Decision record

On 1 July the owners and Security approved the baseline plan. At the 18 December review the named owners and Security reapproved all plan rows and accepted the current low and moderate exposures to 18 March 2027, subject to the tests in the [plan](treatments.csv). The only high exposure is R07. Its temporary authority expires 30 December, with no automatic renewal. No target score is accepted in advance.

**Worked example — R07.** The mail provider can change a downstream processor. The missing review made it plausible that a change affecting recipient addresses would go unnoticed. Inherent 4 × 4 = 16. Content minimisation and notice terms reduce likelihood to 3, giving 12. A recovered report alone does not prove timely monitoring. Two successful deadline tests and independent sign-off would support 2 × 4 = 8. Until then the current score remains 12.

**Opportunity OPP01.** Reuse the supplier expiry feed for insurance and contract renewal dates. Operations will pilot it on four suppliers by 31 March 2027 and measure manual reminders avoided against the December baseline of four. Stop the pilot if a test misses a deadline.

Inventory ratings use H for severe business impact, M for material but recoverable impact and L for limited impact. Classification follows the [handling policy](../04-policies/03-acceptable-use.md). The inventory is grouped by service or asset class. People maintains the serial-level device ledger separately.

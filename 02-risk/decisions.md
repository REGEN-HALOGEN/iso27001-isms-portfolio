# Risk register and treatment decisions

Fictional case · 18 December 2026 · [Scoring rules](method.md) · [Asset inventory](assets.csv) · [Controls](../03-controls/decisions.md)

## Current exposure

Rows show likelihood. Columns show impact. Each cell lists the risks at that score.

| L / I | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **5** | — | — | — | — | — |
| **4** | — | — | — | — | — |
| **3** | — | — | — | R07 | — |
| **2** | — | R12 | R06, R09, R16 | R03, R08, R11 | — |
| **1** | — | — | R14 | R04, R10, R15 | R01, R02, R05, R13 |

## Decisions in priority order

Scores run from inherent to current to target. Dates are deadlines for open work or the next review for accepted risks.

### R07 · High · Operations

An overdue mail supplier review conceals an unapproved processing change affecting addresses.

**16 → 12 → 8** · AS11 AS16 · C · [Record E03](../05-operations/evidence.md)

Minimal payloads and contractual notices limit exposure but monitoring failed.

- **T07 · Reduce** — Enforce named deputy and test escalation twice under CA02.
- **Pass condition** — Two reminders acknowledged and independent retest passed.
- **Open - temporary CEO authority** · 2026-12-30 · A.5.19 A.5.20 A.5.22 A.5.23

### R03 · Moderate · Operations

An exit ticket closes before a local account is disabled, allowing access after departure.

**16 → 8 → 8** · AS04 AS06 AS13 · CI · [Record E01](../05-operations/evidence.md)

Reconciliation and a closure gate passed three supervised tests.

- **T03 · Reduce** — Retain daily reconciliation and repeat on next real exit.
- **Pass condition** — All sessions and local accounts disabled within four hours.
- **Operating - accepted** · 2027-03-18 · A.5.18 A.6.5 A.8.2

### R08 · Moderate · Security

Missing logs or unreliable clocks delay reportable incident triage beyond the deadline.

**16 → 8 → 8** · AS10 AS15 · IA · [Record E06](../05-operations/evidence.md)

Clock alarms and daily source reconciliation catch gaps.

- **T08 · Reduce** — Rehearse contact escalation and reconcile every source.
- **Pass condition** — All sources present and simulated filing under six hours.
- **Operating - accepted** · 2027-03-18 · A.5.24 A.5.26 A.8.15 A.8.17

### R11 · Moderate · Support

An agent pastes a private attachment into an external message to the wrong tenant.

**16 → 8 → 8** · AS01 AS02 AS11 · C · [Record E09](../05-operations/evidence.md)

Recipient check and outbound restrictions block raw attachments.

- **T11 · Reduce** — Retest outbound rules using synthetic data.
- **Pass condition** — All five restricted transfers blocked.
- **Operating - accepted** · 2027-03-18 · A.5.14 A.8.11 A.8.12

### R06 · Moderate · Platform

A bad migration corrupts tickets and unrestorable copies prolong downtime.

**15 → 6 → 6** · AS01 AS02 AS09 · IA · [Record E04](../05-operations/evidence.md)

Isolated restore met both recovery objectives with matched records.

- **T06 · Reduce** — Include a region-loss drill and deletion replay.
- **Pass condition** — Restore within 240 minutes with at most 60 minutes lost.
- **Operating - accepted** · 2027-03-18 · A.8.13 A.5.30

### R09 · Moderate · CTO

Flooding interrupts local power and prevents Pune responders from reaching the office.

**12 → 6 → 6** · AS13 AS15 AS03 · A · [Record E04](../05-operations/evidence.md)

Distributed rota and remote recovery drill limit disruption.

- **T09 · Reduce** — Exercise remote-only shift before monsoon.
- **Pass condition** — Secondary lead takes duty within 30 minutes.
- **Operating - accepted** · 2027-03-18 · A.5.29 A.7.5 A.7.11 A.8.14

### R16 · Moderate · Security

A malicious attachment affects a support device and interrupts triage.

**16 → 6 → 6** · AS02 AS05 AS15 · CIA · [Record E09](../05-operations/evidence.md)

Attachment isolation and endpoint containment limit spread.

- **T16 · Reduce** — Exercise quarantine and escalation with a harmless fixture.
- **Pass condition** — Fixture blocked and duty lead paged within 15 minutes.
- **Operating - accepted** · 2027-03-18 · A.6.8 A.8.7 A.8.23

### R01 · Moderate · Engineering

Missing tenant checks in a new export expose another customer's tickets.

**20 → 5 → 5** · AS01 AS02 AS03 · CI · [Record E07](../05-operations/evidence.md)

Server-side tenant context and negative tests on each release.

- **T01 · Reduce** — Keep export tests as a release gate.
- **Pass condition** — Every tenant mismatch denied in next release.
- **Operating - accepted** · 2027-03-18 · A.5.8 A.8.3 A.8.26 A.8.29

### R02 · Moderate · Security

A deceptive login captures a privileged session and allows production changes.

**20 → 5 → 5** · AS04 AS08 · CIA · [Record E01](../05-operations/evidence.md)

Hardware keys and expiring privileged roles limit reuse.

- **T02 · Reduce** — Repeat privileged sign-in challenge.
- **Pass condition** — All eight administrators challenged and no permanent grants.
- **Operating - accepted** · 2027-03-18 · A.5.17 A.8.2 A.8.5

### R05 · Moderate · Engineering

A compromised dependency enters the build and changes a release for all customers.

**20 → 5 → 5** · AS06 AS07 AS03 · CI · [Record E07](../05-operations/evidence.md)

Locked dependencies and independent review stop unapproved versions.

- **T05 · Reduce** — Repeat quarantine test on the next build.
- **Pass condition** — Unapproved version blocked before deployment.
- **Operating - accepted** · 2027-03-18 · A.5.21 A.8.4 A.8.25 A.8.32

### R13 · Moderate · Platform

A service credential appears in diagnostic output and permits unauthorized reads.

**20 → 5 → 5** · AS08 AS03 · CI · [Record E08](../05-operations/evidence.md)

Masked diagnostics and short-lived workload credentials.

- **T13 · Reduce** — Repeat secret detection test and revoke drill.
- **Pass condition** — No sensitive test tokens in logs and revocation verified.
- **Operating - accepted** · 2027-03-18 · A.8.9 A.8.18 A.8.24

### R04 · Low · People

A lost home-working laptop exposes cached personnel documents.

**16 → 4 → 4** · AS05 AS12 · C · [Record E02](../05-operations/evidence.md)

Managed encryption and restrictions on offline HR files.

- **T04 · Reduce** — Check wipe readiness and cache restrictions.
- **Pass condition** — All 30 devices encrypted and HR download blocked.
- **Operating - accepted** · 2027-03-18 · A.6.7 A.7.9 A.8.1

### R10 · Low · Support

Expired ticket content returns after a restore and violates deletion terms.

**12 → 4 → 4** · AS01 AS09 AS14 · C · [Record E10](../05-operations/evidence.md)

Deletion markers replayed before reopening restored data.

- **T10 · Reduce** — Reconcile purge and restore samples.
- **Pass condition** — No expired records visible after replay.
- **Operating - accepted** · 2027-03-18 · A.5.31 A.5.34 A.8.10

### R15 · Low · People

A broad workspace group exposes employee or contract files and invalidates audit evidence.

**12 → 4 → 4** · AS12 AS14 AS16 · CI · [Record E10](../05-operations/evidence.md)

Restricted groups and version histories reviewed quarterly.

- **T15 · Reduce** — Compare group membership with approved job roles.
- **Pass condition** — Zero unexplained readers or overwritten approvals.
- **Operating - accepted** · 2027-03-18 · A.5.12 A.5.33 A.8.3

### R12 · Low · Platform

A customer traffic spike exhausts workers and stalls the shared queue.

**12 → 4 → 4** · AS03 AS07 · A · [Record E08](../05-operations/evidence.md)

Tenant quotas and queue alarms contain overload.

- **T12 · Retain** — Track saturation and review quotas monthly.
- **Pass condition** — No sustained queue saturation over 80 percent for 15 minutes.
- **Operating - accepted** · 2027-03-18 · A.8.6 A.8.16

### R14 · Low · Operations

An unescorted visitor accesses an unattended company laptop.

**9 → 3 → 3** · AS13 AS05 · CI · [Record E11](../05-operations/evidence.md)

Badge controls and five-minute screen lock reduce opportunity.

- **T14 · Retain** — Review visitor log and lock settings.
- **Pass condition** — Every sampled visit has escort and exit time.
- **Operating - accepted** · 2027-03-18 · A.7.2 A.7.4 A.7.7

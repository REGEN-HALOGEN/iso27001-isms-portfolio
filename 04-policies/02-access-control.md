# Access control policy

**P02 · Fictional policy · Owner Operations Lead · CEO approval 1 July 2026 · Revision approved 5 December 2026**  
Covers employees, service identities, customer administration and emergency sessions. [P01](01-information-security.md) governs review, exceptions and enforcement.

## Access boundaries

| Role | Permitted | Prohibited or conditional |
|---|---|---|
| Customer administrator | Manage agents and export own tenant records | Any other tenant or infrastructure |
| Support | Masked ticket view in an assigned tenant | Full view needs a reason, tenant authorization and a 30-minute grant. No direct SQL. |
| Engineer | Source, build and synthetic staging data | No standing production access or approval of own change |
| Platform on call | Approved administration for up to 60 minutes | No unrecorded sessions or routine customer-content access |
| People and Finance | Respective personnel or invoice workspace only | No broad cross-team groups |
| Auditor | Approved redacted read-only extracts | No live changes, credential access or unsupervised data copying |

## Workflow

1. The manager requests a named role, purpose and end date. The data owner approves. Operations verifies induction, provisions the minimum group and records a test. Never approve or provision your own request.
2. Use individual identities and multi-factor authentication for all personnel. Require hardware security keys for administrators. Store recovery secrets only in the approved vault. For recovery, Operations verifies identity by a registered callback and manager confirmation, revokes old factors and records the change.
3. For moves, remove incompatible roles before adding new ones. For exits, People records the effective time. Disable central access at that time, revoke tokens, local accounts, keys and badge access within **four hours**, and disable all access immediately for high-risk exits. Record asset returns. Missing equipment triggers P04.
4. Since 5 December, the ticket cannot close until every application owner confirms revocation and a second operator checks the export. Escalate incomplete tickets at two hours. Reconcile local rosters daily and all group grants quarterly. Remove unexplained access immediately.
5. Assign a technical owner and narrow scope to each workload identity. Use short-lived credentials, disable interactive sign-in, review quarterly and revoke on suspected exposure. Never share a human account.
6. The incident lead may authorize a recorded break-glass session during an outage. Require a second custodian, alert Security immediately, expire after 60 minutes, rotate any exposed secret and obtain independent review by the next business day.

Keep requests, approvals, role exports, denial tests and timestamps in the assurance workspace. Measure timely exits under O1 and inspect [E01](../05-operations/evidence.md).

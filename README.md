# MonsoonDesk · ISO/IEC 27001:2022 portfolio

**30 employees · Pune, India · Multi-tenant helpdesk SaaS · 18 December 2026**

> **Fictional case study.** The company, suppliers, approvals, evidence and audit results are simulated. This project demonstrates an information security management system (ISMS) through one operating cycle. It makes no claim of certification, legal compliance or work performed for a real client.

A support agent leaves at 10:00. Central access ends immediately, but a local login stays active until 16:20. How does a company discover the gap, decide what to fix and prove the fix worked? Follow **J43** through the [access policy](04-policies/02-access-control.md), [exit timestamps](05-operations/evidence.md), [audit finding NC01](06-assurance/audit-report.md) and [independent retest CA01](06-assurance/corrective-actions.csv).

## Review the portfolio

| Question | Start here | Working records |
|---|---|---|
| What is the business protecting? | [Scope, data flow, context and leadership](01-governance/scope-and-context.md) | [16 asset groups](02-risk/assets.csv) |
| Which risks matter most? | [Risk matrix and decisions](02-risk/decisions.md) · [Method](02-risk/method.md) | [Risk register](02-risk/register.csv) · [Treatment plan](02-risk/treatments.csv) |
| Why was each control selected? | [Statement of Applicability](03-controls/README.md) · [All 93 decisions](03-controls/decisions.md) | [Control register](03-controls/applicability.csv) |
| How does the company operate the ISMS? | [Objectives, resources and procedures](05-operations/operating-model.md) | [Suppliers](05-operations/suppliers.csv) · [12 evidence sets](05-operations/evidence.md) |
| Did the controls work? | [Internal audit report](06-assurance/audit-report.md) · [Management review](06-assurance/management-review.md) | [20 audit tests](06-assurance/checklist.csv) · [Action log](06-assurance/corrective-actions.csv) |

### Policy set

[01 Information security](04-policies/01-information-security.md) · [02 Access control](04-policies/02-access-control.md) · [03 Acceptable use](04-policies/03-acceptable-use.md) · [04 Incident response](04-policies/04-incident-response.md) · [05 Supplier security](04-policies/05-supplier-security.md)

## What management decided

| Measure | Result at review | Decision |
|---|---|---|
| Current risk | 1 high, 10 moderate, 5 low | Restrict expansion of the mail service until the overdue review process passes retesting. |
| Annex A | 91 implemented, 1 partial, 1 excluded | Keep A.5.22 partial. Reassess A.8.30 before commissioning external development. |
| Internal audit | 17 passes, 2 minor nonconformities, 1 improvement opportunity | Close CA01 after independent tests. Keep CA02 open and schedule the regional recovery exercise. |
| Recovery | 132 minutes to restore, 22 minutes of potential data loss | Both objectives met. Include the alternate region in the next exercise. |

### Why the high risk is still open

The mail provider submitted its review 13 days late. The report showed no change to processing. The team still needs to prove that a missed reminder reaches a deputy. The CEO allowed limited operation through 30 December with daily manual review. The score stays at 12 until verification supports a reduction to 8.

| Step | Trace |
|---|---|
| Business exposure | [AS11 and AS16](02-risk/assets.csv) → [R07 and T07](02-risk/decisions.md) |
| Control decision | [A.5.22](03-controls/README.md) → [P05](04-policies/05-supplier-security.md) |
| Test and follow-up | [V03](05-operations/suppliers.csv) → [E03](05-operations/evidence.md) → [NC02](06-assurance/audit-report.md) → [CA02](06-assurance/corrective-actions.csv) → [MR02](06-assurance/management-review.md) |

## Clause map

| Clauses | Coverage |
|---|---|
| 4–5 | Business context, interested parties, scope, governance, roles and P01 |
| 6 | Risk criteria, opportunities, control selection, owner acceptance, objectives and planned changes |
| 7–8 | Competence, communication, controlled information, operational checks, reassessment and treatment records |
| 9 | Monitoring, internal audit programme, completed tests, report and management review |
| 10 | Improvement proposal, corrections, cause analysis, corrective actions and verification |

## Reproduce the checks

The UTF-8 CSV files are the source registers. Open the Markdown views for reading or filter the CSVs by identifier. From the repository root, run Python 3.10 or later with no third-party packages.

```sh
python3 tools/verify.py
```

The checker recalculates scores and bands, checks control IDs, relationships, local links and summary counts, and compares the generated Markdown views with the registers. After changing the registers, update affected snapshot totals and run `python3 tools/verify.py --render` to refresh the views. Automated checks cannot establish control effectiveness.

## Reference basis

[ISO/IEC 27001:2022 requirements](https://www.iso.org/standard/27001) · [2024 climate amendment](https://www.iso.org/standard/88435.html) · [ISO/IEC 27002:2022 guidance](https://www.iso.org/standard/75652.html) · [Indian sources and scenario commitments](01-governance/scope-and-context.md)

Control topics and decisions are original case summaries. Consult the standards for authoritative wording. Company targets, risk thresholds and audit grading are local choices for this exercise.

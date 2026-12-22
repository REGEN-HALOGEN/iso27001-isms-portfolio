# Internal audit IA01

**Fictional internal audit · Issued 2 December 2026 · Fieldwork 1–2 December**  
Lead auditor A. Rao, independent contracted reviewer · Recipients CEO, CTO, Security and process owners · Evidence window 1 July–2 December 2026

## Opinion

The company has defined its security boundary, assigned owners and operated controls across the service. Two sampled processes missed their deadlines. One local account remained enabled after departure, and a critical provider review went overdue. Management should retain oversight of both until independent retesting. No major nonconformity was identified in this sample. This exercise makes no certification determination.

### Programme and criteria

The CEO commissioned a twice-yearly internal audit covering the defined ISMS. The annual programme includes Clauses 4–10, all functions and a rotation of selected controls across the four themes. This first cycle prioritised privileged access, provider assurance and recovery because of shared customer data and a small on-call team. There was no prior internal audit. The next audit on 1 June 2027 will revisit these findings and expand testing of physical protection, recruitment, component sourcing and privacy readiness. Material events trigger an extra review.

The auditor was independent of design, operation and approval of the sampled processes, reported directly to the CEO and used the July baseline, P01–P05, service commitments and ISO/IEC 27001:2022 with the 2024 amendment as criteria. Methods included interviews with four leads, inspection of redacted exports, recalculation and observation of test results. The auditor could stop testing through Security. No live system was accessed. The [completed checklist](checklist.csv) specifies each sample.

A major finding indicates a missing or ineffective system-wide process or serious doubt about intended results. A minor finding is a bounded failure of an established process. An improvement opportunity identifies no unmet requirement. Sampling cannot establish effectiveness of every control or rule out unseen events.

## NC01 · Minor · Access removal

**Criterion.** Clause 8.1, P02 exit rules and A.5.18 require removal of local access within four hours.

**Evidence.** In E01, J43 departed 17 November at 10:00 UTC. Central access ended on time. The local support account remained enabled until 16:20, exceeding the limit by 140 minutes. Three other exits complied. The account was disabled and logs showed no subsequent use.

**Effect and grading.** A former worker could still reach customer records. A functioning reconciliation caught this one exception. The missed deadline and incomplete exit checklist justify a minor finding. Operations must check every local application and demonstrate a closure gate. Track [CA01](corrective-actions.csv) against R03.

## NC02 · Minor · Supplier oversight

**Criterion.** Clause 8.1, P05 and A.5.22 require timely quarterly review and escalation on the due date.

**Evidence.** V03 was due 20 November. At fieldwork close on 2 December no review or timely escalation was recorded. Three other Tier 1 providers met their deadlines. Operations restricted new uses and escalated during fieldwork (E03).

**Effect and grading.** A processor change could escape notice. The reviewed contracts and three timely files show a functioning process with a specific coverage gap. The operational risk is high despite the minor audit grading. Assign a deputy and test escalation under CA02, R07.

## OFI01 · Alternate-region exercise

E04 met the recovery objectives. The drill report did not identify who would run the next region-loss exercise. Assign a lead and deputy and retain the deletion replay checkpoint. This is an improvement opportunity under 10.1. No requirement was missed in the timed restore.

## Distribution and follow-up

The CEO and owners accepted the findings at the closing meeting on 2 December. Security tracks actions weekly. The auditor verifies recurrence prevention independently, escalates overdue items to the CEO and reopens any failed test. Current dispositions are in the [action log](corrective-actions.csv) and [18 December minutes](management-review.md). Later evidence does not change this report.

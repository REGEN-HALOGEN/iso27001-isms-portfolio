# Running the ISMS

**OP01 · Clauses 6.2–6.3, 7, 8 and 9.1 · Security Lead · Simulated cycle ending 18 December 2026**

The CEO budgets two engineering days a month for security maintenance, half a day per team each quarter for recovery or incident exercises and an independent auditor for two days per half-year. The CTO covers urgent risk work outside that allocation. Team leads provide deputies and request resources when work would exceed a deadline.

## Objectives and measurement

Baseline approved 1 July. The Security Lead validates denominators against source lists and presents trends and exceptions to the CEO quarterly. Retain failures in their original reporting period. A period with no eligible cases is reported as no sample.

| Objective and target | Owner, method and frequency | Earlier → latest observation | Action and evaluation date |
|---|---|---|---|
| O1. 100% of leavers disabled across all systems within four hours | Operations, compare final disable time against effective departure for every exit monthly | September 2/2 → November 3/4, 75% (E01) | Miss. Fund closure gate, inspect next actual exit and report 31 January. |
| O2. 100% of scheduled Tier 1 reviews on time | Operations, compare sign-off and due date monthly for each review due | August 4/4 → November 3/4, 75% (E03) | Miss. CA02 retest by 30 December, then check February cycle. |
| O3. Recover in 240 minutes or less with at most 60 minutes of data loss | Platform, quarterly timed isolated restore against newest recovered commit | September 165/45 minutes → November 132/22 (E04) | Met. Add alternate-region exercise by 28 February. |
| O4. 100% of active staff trained with score at least 80% | People, match current roster to learning log monthly | October 30/30 → November 30/30 (E02) | Met. Block access pending training and retest failures within five working days. |
| O5. At least 99.9% availability per calendar month | Platform, subtract unavailable minutes from total, divide by total and multiply by 100. Include planned outages. | October 99.96% → November 99.95% (E08, rounded) | Met. Page on any outage, review error budget monthly and report 31 December. |

## Competence and communication

People verifies references, confidentiality terms and job-specific induction before access. Support must classify a sample disclosure correctly. Engineers must pass a tenant-isolation review. Responders must lead a supervised drill before solo duty. Security evaluates the exercises and requires a repeat after coaching. The CEO checks the independent auditor's training, prior audit experience and conflicts before appointment.

| Information | Sender and audience | Timing, channel and retained evidence |
|---|---|---|
| New policy or role change | People to affected staff | On issue via handbook and briefing, acknowledgement within five working days |
| Incident or service loss | Incident lead to duty team, counsel and CEO | Immediate page, case timeline and decision log under P04 |
| External notice | Designated contact to authorities and Support to customers | L01 and D01 deadlines via approved channels, retain submission receipt |
| Material supplier change | Sponsor to Security and affected customers | Before activation per contract, ticket and acceptance record |
| Risk and performance | Security to CEO and owners | Quarterly review and immediate high-risk escalation, signed minutes |

## Operating acceptance criteria

- **Daily.** Operations compares local and central access. Platform reconciles log sources and clock drift, checks backup and configuration alerts and investigates missing data that shift. Security triages urgent advisories immediately and reviews the remaining feed weekly. Contain critical exposure within 24 hours, fix critical issues in seven days and high issues in 30, then verify.
- **Every change.** Record purpose, data flows, dependencies, risk, accountable owner, capacity, test plan, rollback and approval. Use synthetic fixtures, peer review and isolated builds. Block failed tenant, secret, package or licence gates. A separate operator releases a signed build. Compare service health, logs and access tests after deployment. Roll back on unexpected access or degraded integrity. Retrospect emergency work next business day.
- **Recovery.** Store nightly copies and ship change records every 15 minutes to a separate vault. Keep originals protected. Restore into isolation, compare counts, replay erasures, check tenant denials, confirm log flow and obtain Platform and Security approval before switching traffic. Escalate any missed objective under P04.
- **Suppliers and changes to the ISMS.** Apply P05 to externally provided services. Before changing the ISMS, assess effects on scope, roles, obligations, resources and prior evidence. Obtain CEO approval, communicate the revision and test it. CH12 changed P02 after NC01. Operations preserved the old checklist, piloted the gate with test accounts and retained manual dual sign-off as rollback.

## Document control

The fictional controlled originals sit in a restricted assurance workspace. The public repository contains synthetic extracts. The file path or document ID identifies each item. Release 1.1 captures the position on 18 December. Preserve historical audit dates. Version 1.0 was approved 1 July, P02 changed 5 December and the CEO confirmed the consolidated release 18 December.

Authors submit revisions with reason, affected obligations and reviewer. Security checks consistency and the CEO approves policy, method, scope and SoA changes. Process owners approve dated records, the auditor signs reports independently and leadership signs review decisions. Publish read-only current copies, withdraw superseded links and archive prior versions. Security checks external source revisions quarterly, tests retrieval and restricts evidence access by role. Apply inventory retention and legal holds, then record secure disposal. Register owners review quarterly, policies annually and operating instructions after each material change.

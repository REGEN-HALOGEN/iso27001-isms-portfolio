# All Annex A decisions

Fictional case · 18 December 2026 · [Decision rules](README.md) · [CSV](applicability.csv) · [Evidence](../05-operations/evidence.md)

## Organizational (37)

| Control and topic | Decision and owner | Why it applies or is excluded | Risk and verification |
|---|---|---|---|
| **A.5.1** · Policy governance | Included · Implemented · Security | Teams handle HR and customer files in different tools. Five approved policies give them shared rules. | R15 · E12 · Signed issue and acknowledgements |
| **A.5.2** · Accountability | Included · Implemented · CEO | One on-call team serves several functions. A named incident lead and deputy prevent delays. | R08 · E05 · Duty assignments |
| **A.5.3** · Separation of incompatible duties | Included · Implemented · Engineering | A developer could approve a harmful release. A second engineer must authorize deployment. | R05 · E07 · Author and reviewer comparison |
| **A.5.4** · Manager oversight | Included · Implemented · People | Managers can grant remote access before training. They must verify readiness first. | R04 · E02 · Onboarding sign-off |
| **A.5.5** · Authority liaison | Included · Implemented · Security | The reporting window is short. Keep a registered contact and exercise the backup route. | R08 · E05 · Contact drill |
| **A.5.6** · Security community links | Included · Implemented · Security | A small team lacks specialist coverage. Use a software security forum to check emerging dependency issues. | R05 · E08 · Forum review note |
| **A.5.7** · Threat analysis | Included · Implemented · Security | Malicious ticket uploads change rapidly. Triage advisories against deployed file handlers. | R16 · E08 · Weekly triage decision |
| **A.5.8** · Security in projects | Included · Implemented · Engineering | New export features alter tenant boundaries. Require a security review during design. | R01 · E07 · Design gate |
| **A.5.9** · Asset ownership | Included · Implemented · Operations | Remote devices can go missing. Reconcile the asset ledger against enrolled endpoints. | R04 · E02 · Device reconciliation |
| **A.5.10** · Permitted use | Included · Implemented · People | Staff see customer files every day. Ban forwarding to personal tools and collect acknowledgements. | R11 · E12 · P03 acceptance |
| **A.5.11** · Asset return | Included · Implemented · Operations | Departures leave devices and badges outside custody. Track receipt and disable missing items. | R03 · E01 · Exit checklist |
| **A.5.12** · Sensitivity tiers | Included · Implemented · Security | Personnel data needs stronger restrictions than public help pages. Assign a class at creation. | R15 · E10 · Workspace classification |
| **A.5.13** · Sensitivity labels | Included · Implemented · Support | A ticket export can lose context. Apply a Restricted label on creation and download. | R11 · E09 · Export label sample |
| **A.5.14** · Transfer safeguards | Included · Implemented · Support | Agents send links across organizations. Verify recipients and restrict links to authenticated users. | R11 · E09 · Transfer tests |
| **A.5.15** · Access rules | Included · Implemented · Security | Multiple functions share cloud tools. Limit each group to documented job needs. | R02 · E01 · Role matrix check |
| **A.5.16** · Identity lifecycle | Included · Implemented · Operations | Local application accounts outlive central sessions. Reconcile the full directory daily. | R03 · E01 · Application comparison |
| **A.5.17** · Credential handling | Included · Implemented · Security | Weak recovery routes undermine strong sign-in. Require verified recovery and revoke lost keys. | R02 · E01 · Recovery exercise |
| **A.5.18** · Entitlement reviews | Included · Implemented · Operations | Former agents may retain local access. Check every exit and recertify all roles quarterly. | R03 · E01 · CA01 retest |
| **A.5.19** · Supplier risk oversight | Included · Implemented · Operations | The relay sees recipient data. Tier it before onboarding and assign an accountable sponsor. | R07 · E03 · Supplier ratings |
| **A.5.20** · Supplier contract terms | Included · Implemented · Operations | An unannounced transfer could violate promises. Require processing restrictions and change notice in writing. | R07 · E03 · Contract review |
| **A.5.21** · Technology supply chain | Included · Implemented · Engineering | Nested packages can change release integrity. Track provenance and check dependency changes. | R05 · E07 · Component manifest |
| **A.5.22** · Supplier performance and changes | Included · Partial · Operations | Mail processing terms can drift. A missed quarterly check was recovered but deputy escalation still needs testing. | R07 · E03 · CA02 pending retest |
| **A.5.23** · Cloud lifecycle | Included · Implemented · CTO | Hosting concentration complicates exit. Assign configuration duties and test export before renewal. | R07 · E03 · Exit rehearsal |
| **A.5.24** · Incident preparation | Included · Implemented · Security | The first responder may be offline. Keep a deputy, playbooks and a tested contact list. | R08 · E05 · Exercise roster |
| **A.5.25** · Event classification | Included · Implemented · Security | Suspicious uploads may be benign. Classify reach and customer impact before choosing containment. | R16 · E05 · Triage timeline |
| **A.5.26** · Response execution | Included · Implemented · Platform | An active incident can outpace escalation. Exercise isolation, reporting and safe restart. | R08 · E05 · Response timeline |
| **A.5.27** · Lessons from incidents | Included · Implemented · Security | Repeated quarantine alerts waste responder time. Convert drill findings into tracked changes. | R16 · E05 · After-action note |
| **A.5.28** · Evidence custody | Included · Implemented · Security | Incident decisions may be disputed. Preserve originals and log each evidence transfer. | R08 · E05 · Custody sample |
| **A.5.29** · Security during disruption | Included · Implemented · CTO | Flooding may force remote administration. Keep authentication and logging mandatory during failover. | R09 · E04 · Remote shift test |
| **A.5.30** · Recovery readiness | Included · Implemented · Platform | Corrupt migrations threaten the service commitment. Time restores and measure the recovery point. | R06 · E04 · Recovery exercise |
| **A.5.31** · Obligations tracking | Included · Implemented · Operations | Staged privacy rules and customer terms differ. Recheck applicability and deadlines with counsel. | R10 · E10 · Obligation review |
| **A.5.32** · Intellectual property | Included · Implemented · Engineering | Unapproved code licences could halt release. Review component permissions before merging. | R05 · E07 · Licence gate |
| **A.5.33** · Records safeguards | Included · Implemented · Security | Altering an approval undermines the audit trail. Retain protected versions and restrict deletion. | R15 · E10 · History test |
| **A.5.34** · Personal information | Included · Implemented · Operations | Tickets and staff files have different purposes. Separate request routing and deletion schedules. | R10 · E10 · Erasure test |
| **A.5.35** · Independent assurance | Included · Implemented · CEO | The Security Lead also operates controls. Assign independent testing directly to the CEO. | R15 · E12 · Auditor independence record |
| **A.5.36** · Internal compliance checks | Included · Implemented · Security | An approved policy alone cannot prevent delayed exits. Compare actual timestamps to P02. | R03 · E01 · Exit review |
| **A.5.37** · Written operating instructions | Included · Implemented · Platform | A substitute engineer must recover the service safely. Keep a versioned recovery procedure. | R06 · E04 · Runbook used in drill |

## People (8)

| Control and topic | Decision and owner | Why it applies or is excluded | Risk and verification |
|---|---|---|---|
| **A.6.1** · Pre-employment checks | Included · Implemented · People | Staff can see private records. Verify identity and relevant references with appropriate consent. | R15 · E02 · Screening sample |
| **A.6.2** · Employment obligations | Included · Implemented · People | Agents handle tenant content. Set confidentiality and reporting duties before access. | R11 · E02 · Signed terms |
| **A.6.3** · Training and awareness | Included · Implemented · People | Support is exposed to untrusted files. Test recognition and escalation at induction and annually. | R16 · E02 · Quiz results |
| **A.6.4** · Disciplinary procedure | Included · Implemented · People | Deliberate data forwarding needs consistent handling. Document investigation, reply and appeal rights. | R11 · E02 · Process walkthrough |
| **A.6.5** · Role changes and exit | Included · Implemented · People | Old duties can persist after a move. Remove prior groups and reiterate continuing confidentiality. | R03 · E01 · Mover and exit tests |
| **A.6.6** · Confidentiality commitments | Included · Implemented · People | Staff and reviewers see sensitive contracts. Obtain commitments before access and review annually. | R15 · E02 · Agreement review |
| **A.6.7** · Remote work | Included · Implemented · Operations | Home networks and shared rooms expose devices. Require private screens and managed sessions. | R04 · E02 · Remote work attestations |
| **A.6.8** · Event reporting by staff | Included · Implemented · Support | Agents see suspect uploads first. Give them a rapid reporting route and an offline fallback. | R16 · E05 · Page receipt |

## Physical (14)

| Control and topic | Decision and owner | Why it applies or is excluded | Risk and verification |
|---|---|---|---|
| **A.7.1** · Site boundaries | Included · Implemented · Operations | The office shares a building. A locked suite separates visitors from workstations. | R14 · E11 · Boundary inspection |
| **A.7.2** · Entry authorization | Included · Implemented · Operations | Lobby clearance does not authorize suite access. Require individual badges and escorted guests. | R14 · E11 · Visitor sample |
| **A.7.3** · Room protection | Included · Implemented · Operations | An unlocked device cupboard could expose returned laptops. Restrict key custody to Operations. | R14 · E11 · Key list |
| **A.7.4** · Site monitoring | Included · Implemented · Operations | After-hours entry can go unnoticed. Review door alarms and landlord access reports. | R14 · E11 · Alarm test |
| **A.7.5** · Environmental hazards | Included · Implemented · Operations | Floodwater and heat can disable office equipment. Elevate stored devices and move duty coverage early. | R09 · E11 · Seasonal inspection |
| **A.7.6** · Restricted-area work | Included · Implemented · Operations | Repair personnel enter the locked equipment room. Require escort and prohibit photography. | R14 · E11 · Maintenance visit |
| **A.7.7** · Desk and screen hygiene | Included · Implemented · People | Visitors can see tickets on idle screens. Lock displays in five minutes and clear desks. | R14 · E11 · Desk sweep |
| **A.7.8** · Equipment positioning | Included · Implemented · Operations | Street-facing desks expose screens. Turn monitors inward and secure unattended docks. | R14 · E11 · Floor walk |
| **A.7.9** · Off-site assets | Included · Implemented · Operations | Commuting raises theft risk. Assign each laptop to a custodian and prohibit unattended transit storage. | R04 · E02 · Custody ledger |
| **A.7.10** · Media lifecycle | Included · Implemented · Operations | Removable media can bypass cloud controls. Block USB storage and log custody of failed drives. | R04 · E11 · Port test and drive log |
| **A.7.11** · Power and utilities | Included · Implemented · Operations | Loss of mains power can interrupt response. Test UPS coverage and review provider resilience. | R09 · E11 · Power test |
| **A.7.12** · Cable routes | Included · Implemented · Operations | Shared cabling could be disturbed during repairs. Lock network cabinets and inspect protected runs. | R09 · E11 · Cabinet inspection |
| **A.7.13** · Equipment servicing | Included · Implemented · Operations | External repair can expose local files. Wipe before release or supervise authorized maintenance. | R04 · E11 · Repair ticket |
| **A.7.14** · Reuse and disposal | Included · Implemented · Operations | A reassigned laptop may retain private data. Verify sanitization before reassignment or destruction. | R04 · E11 · Wipe certificate |

## Technological (34)

| Control and topic | Decision and owner | Why it applies or is excluded | Risk and verification |
|---|---|---|---|
| **A.8.1** · Managed endpoints | Included · Implemented · Operations | Laptops hold active sessions. Block unmanaged devices and require encryption and endpoint monitoring. | R04 · E02 · Fleet posture |
| **A.8.2** · Privileged roles | Included · Implemented · Platform | Standing administrative rights magnify account misuse. Issue approved time-limited grants. | R02 R03 · E01 · Elevation sample |
| **A.8.3** · Data authorization | Included · Implemented · Engineering | Shared databases require tenant and workspace checks on each read and export. | R01 R15 · E07 · Isolation tests |
| **A.8.4** · Repository access | Included · Implemented · Engineering | Source writes affect every release. Restrict write roles and protect the default branch. | R05 · E07 · Repository settings |
| **A.8.5** · Authentication quality | Included · Implemented · Security | Staff administer internet-facing services. Require hardware-backed sign-in for administrators. | R02 · E01 · Key challenge |
| **A.8.6** · Throughput and capacity | Included · Implemented · Platform | One busy tenant can starve others. Track queue saturation and enforce per-tenant quotas. | R12 · E08 · Load rehearsal |
| **A.8.7** · Malware defences | Included · Implemented · Security | Uploads arrive from unknown senders. Isolate files until scanning completes. | R16 · E09 · Quarantine test |
| **A.8.8** · Vulnerability handling | Included · Implemented · Engineering | Third-party libraries age quickly. Assign patch deadlines by exposure and verify resolution. | R05 · E08 · Remediation sample |
| **A.8.9** · Configuration baselines | Included · Implemented · Platform | Debug changes can expose credentials. Compare deployed settings with reviewed templates daily. | R13 · E08 · Drift report |
| **A.8.10** · Data removal | Included · Implemented · Platform | Contract termination must cover restored copies. Replay deletion markers before enabling access. | R10 · E10 · Purge exercise |
| **A.8.11** · Masking sensitive fields | Included · Implemented · Support | Agents rarely need full contact details. Mask addresses until a justified reveal. | R11 · E09 · Masked view |
| **A.8.12** · Leakage prevention | Included · Implemented · Security | Staff may forward customer files. Block unauthorized uploads and external sharing of restricted material. | R11 · E09 · Outbound checks |
| **A.8.13** · Recovery copies | Included · Implemented · Platform | A bad migration can affect every live replica. Keep immutable copies with a separate administrator. | R06 · E04 · Vault restore |
| **A.8.14** · Service redundancy | Included · Implemented · Platform | A zone failure could stop intake. Maintain two active zones and a second-region recovery path. | R09 · E04 · Failover record |
| **A.8.15** · Event recording | Included · Implemented · Platform | Investigations need reliable attribution. Centralize identity, endpoint, supplier and runtime events in India. | R08 · E06 · Source inventory |
| **A.8.16** · Operational monitoring | Included · Implemented · Platform | A backlog can grow silently. Alert the on-call engineer on sustained saturation. | R12 · E08 · Alarm routing |
| **A.8.17** · Common time sources | Included · Implemented · Platform | Divergent clocks obscure the start of a reporting window. Use traceable synchronization and drift alarms. | R08 · E06 · Clock comparison |
| **A.8.18** · Administrative utilities | Included · Implemented · Platform | Diagnostic tools can reveal secrets. Permit only approved tools through recorded elevated sessions. | R13 · E08 · Utility allowlist |
| **A.8.19** · Production software installs | Included · Implemented · Platform | Ad hoc installations bypass release review. Limit deployment to signed pipeline outputs. | R05 · E07 · Install gate |
| **A.8.20** · Network protection | Included · Implemented · Platform | Public endpoints share hosting with private data. Deny direct inbound access to stores. | R01 · E08 · Network rule review |
| **A.8.21** · Network provider safeguards | Included · Implemented · Operations | Remote duty relies on managed connectivity. Specify service levels and authenticated network access. | R09 · E03 · Connectivity terms |
| **A.8.22** · Network separation | Included · Implemented · Platform | Developer systems should never reach tenant databases. Separate build, staging and production routes. | R01 · E08 · Route check |
| **A.8.23** · Web destination filtering | Included · Implemented · Security | Ticket links can point to harmful sites. Apply reputation filtering to managed browsers. | R16 · E09 · Safe filter test |
| **A.8.24** · Encryption and key custody | Included · Implemented · Platform | Backups and sessions contain restricted data. Enforce encryption and separate key administration from use. | R13 · E08 · Key role review |
| **A.8.25** · Development lifecycle | Included · Implemented · Engineering | Frequent releases require repeatable security gates from design through deployment. | R05 · E07 · Release checklist |
| **A.8.26** · Application safeguards | Included · Implemented · Engineering | An export endpoint could omit tenant context. Define denial and logging criteria before coding. | R01 · E07 · Acceptance criteria |
| **A.8.27** · Secure design principles | Included · Implemented · CTO | Shared services widen the effects of a fault. Review trust boundaries and default-deny service roles. | R01 · E07 · Architecture review |
| **A.8.28** · Coding practices | Included · Implemented · Engineering | Inconsistent data queries can skip authorization. Require the tenant-scoped data layer and peer review. | R01 · E07 · Review sample |
| **A.8.29** · Pre-release security tests | Included · Implemented · Engineering | A correct design can regress. Block releases when negative access tests fail. | R01 · E07 · Pipeline results |
| **A.8.30** · External software development | Excluded · N/A · CTO | Only employees design, code and test the product. No custom development is commissioned. Reassess before engaging a contractor. Purchased components remain under A.5.21. | - · - · Scope review at procurement |
| **A.8.31** · Environment separation | Included · Implemented · Platform | Test builds may be unstable. Use separate accounts, roles and datasets for each stage. | R05 · E07 · Account boundary check |
| **A.8.32** · Change authorization | Included · Implemented · Engineering | A rushed migration may break all tenants. Require review, rollback and post-change checks. | R05 · E07 · Change ticket |
| **A.8.33** · Test dataset handling | Included · Implemented · Engineering | Copied production tickets expose private messages. Generate synthetic test fixtures and check imports. | R11 · E07 · Fixture review |
| **A.8.34** · Safe assurance testing | Included · Implemented · Security | Audit queries could expose records or disrupt service. Use read-only extracts, scope limits and a stop contact. | R15 · E12 · Audit engagement |


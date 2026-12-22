# Incident response policy and playbook

**P04 · Fictional policy · Owner Security Lead · CEO approval 1 July 2026**  
Applies to staff and supplier events affecting MonsoonDesk. [P01](01-information-security.md) governs review and enforcement. All addresses and exercises here are simulated.

**First witness.** Page the security duty queue immediately and within 15 minutes. If unavailable, call the secondary responder on the offline duty card. Record when noticed, who reported, tenant or device ID, symptoms and safe evidence location. Avoid copying ticket content. Do not wait for confirmation, erase evidence or contact affected customers independently.

| Priority | Examples | Duty response from first notice |
|---|---|---|
| SEV1 | Possible cross-tenant access, suspected regulated incident, major outage | Acknowledge within 15 minutes. Page CEO, counsel and Platform. Update every 30 minutes. |
| SEV2 | Confined malware or a lost managed device | Acknowledge within 30 minutes. Contain and reassess hourly. |
| SEV3 | Blocked suspicious message with no impact | Triage by next business day. Escalate immediately if impact changes. |

Severity never overrides an earlier reporting obligation. Security is incident commander, CTO is deputy, Platform leads containment, Support coordinates customer communications and a recorder maintains the timeline in UTC.

## Decision and recovery sequence

1. Open a restricted case. Record first notice or notification, scope, severity, decisions, deadlines and owner. Escalate credible reporting questions to Security and counsel immediately.
2. Isolate the affected device, session or tenant operation. Preserve originals in restricted storage. Record evidence ID, source, collector, UTC time, integrity digest, each handover and reason. Work on copies.
3. The designated contact checks [L01 and D01](../01-governance/scope-and-context.md). Report applicable incidents to CERT-In within six hours from noticing or being informed. File available facts in time and supplement later. Do not wait for full investigation or executive clearance. Record the receipt or reason a report is unnecessary. Support sends affected customers a factual notice within the contractual 24 hours. Check other applicable duties separately.
4. Correct the cause, revoke exposed access and restore from a known good state. Verify tenant boundaries, deletion markers, event collection and service health before the commander authorizes restart. Monitor for recurrence for 24 hours.
5. Within five working days review causes, similar exposures, communication delays and residual risks. Assign corrective actions, evidence and retest dates. Close only after the commander records impact, recovery, notices and follow-up ownership.

Exercise twice a year and after major changes. See [E05](../05-operations/evidence.md) for a worked timeline. Never send rehearsal messages to live authorities or customers.

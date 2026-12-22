# Supplier security policy

**P05 · Fictional policy · Owner Operations Lead · CEO approval 1 July 2026**  
Covers purchased services, subprocessors and technology dependencies. [P01](01-information-security.md) governs review and exceptions.

## Before onboarding

The sponsor records service, owner, data classes, processing locations, subcontractors, access, outage effect and exit route. Operations treats providers with customer information, authentication or production dependency as Tier 1. All others are Tier 2 unless Security raises the tier. Security reviews independent assurance scope, current exceptions, recovery capability, data handling and access controls. Record gaps, compensating measures and approvals. No data flows before owner and Security approval.

Contracts must specify purpose, location, confidentiality, access restrictions, evidence rights, prior notice of processing changes, incident escalation within one hour of supplier awareness, cooperation, recovery targets, data return and deletion proof. Map hosted infrastructure duties explicitly. The provider protects facilities and managed infrastructure. MonsoonDesk controls accounts, configurations, tenant authorization, encryption permissions, logging and recovery verification.

## During service and exit

- Review Tier 1 every quarter by its recorded due date and Tier 2 annually. Reassess material changes, incidents, assurance expiry and renewals before acceptance. Review packages on every release through Engineering.
- Record evidence date, reviewer, risks, exceptions, decision and next due date. Escalate late reviews to Security and CEO on the due date. Freeze new data uses until cleared. Suspend affected transfers if assurance falls below contract or a binding duty is at risk.
- Under CA02, assign a deputy and test deadline routing seven days before a review and again on the due date. Failed delivery requires a manual check that day. Security verifies two independent tests before closure.
- At termination, freeze new data, export and reconcile records, rotate keys, revoke accounts and integrations, obtain deletion confirmation including backup expiry and retain a signed exit record. Test critical portability annually.

See the [supplier register](../05-operations/suppliers.csv) and the [late review](../06-assurance/audit-report.md). An overdue review remains in the performance history after a supplier submits its report.

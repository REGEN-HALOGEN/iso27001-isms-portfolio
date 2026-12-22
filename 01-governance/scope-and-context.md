# Where the ISMS applies

**G01 · Clauses 4 and 5 · MonsoonDesk Software Pvt Ltd · Fictional case**  
Owner Security Lead · CEO approval 1 July 2026 · Reconfirmed 18 December 2026 · Next review 1 July 2027 or on material change

> The information security management system (ISMS) covers the design, development, deployment, operation and customer support of MonsoonDesk's multi-tenant helpdesk, including workforce administration, purchasing, sales, billing administration, incident response and service recovery. It applies to all 30 employees, the leased Pune office, managed devices used remotely in India, cloud environments in Mumbai and Hyderabad, and the external services and information exchanges that support them.

## Boundary decisions

Customers administer their own agents and decide what to submit. We secure tenant boundaries, record administrative actions, enforce authorization on every request and support deletion. Customer-owned networks and devices are outside our operational control. Authentication interfaces and import/export endpoints remain in scope. We issue invoices by bank transfer and do not process payment cards. Employees develop all product code. We use open-source components and buy hosted infrastructure.

The building owner controls lobby access and utilities. Cloud vendors operate the data-centre floor. Contracts, assurance reviews, shared security duties, exit arrangements and our own configuration remain in scope. Home networks are untrusted. Company laptops, approved remote sessions and the handling of information at home are covered. No management-system requirement in Clauses 4–10 is carved out.

```mermaid
flowchart TD
  C["Customer agent"] -->|HTTPS| G["Tenant-aware API"]
  G --> D["Tickets in Mumbai"]
  G --> B["Private attachments"]
  G -->|Event IDs only| L["India log archive"]
  D --> R["Hyderabad recovery vault"]
  B --> R
  S["Support via managed laptop"] -->|Time-limited role| G
  I["Workforce identity service"] --> S
  G -->|Notice without content| M["Mail supplier"]
```

Engineering deploys reviewed releases through an isolated build service. Support cannot query the database directly. The mail supplier receives the recipient address and an opaque ticket link. Ticket content and attachments stay in the two approved India regions. Account and device records follow separate retention rules in the [inventory](../02-risk/assets.csv).

## Context and choices

| Issue | Effect on security | Response and review trigger |
|---|---|---|
| Small platform team shares on-call duties | A responder could also release an unreviewed fix | Separate release approval, log emergency access and review next day. Recheck on role changes (R05). |
| Enterprise customers use a shared service | A single export error can cross tenant boundaries | Test tenant isolation on every affected change. Revisit at each new API (R01). |
| Dependency on external identity and mail services | Revocation or delivery failures could escape notice | Reconcile sessions and review supplier changes. Reassess on vendor notice (R03, R07). |
| Monsoon flooding and extreme heat in Pune | Simultaneous building, power and travel disruption can delay response | Climate change is relevant. Maintain remote duty coverage outside Pune and test failover before monsoon. Revisit annually and after an outage (R09). |
| Short-lived staff and changing tools | A departed employee may retain access outside single sign-on | Daily reconciliation across every application and supervised access removal (R03). |

### Interested parties and requirements taken into the ISMS

| Party | Need and decision | Accountable role and record |
|---|---|---|
| Customers and their users | Accept contract commitments for isolation, availability, return and deletion, incident notice and disruption resilience. No separate carbon disclosure requested. | Support Lead, D01 and D02 below |
| Staff | Provide private handling of personnel records, clear reporting channels and safe remote work during severe weather. | People Lead, P03 and training record |
| Authorities and data principals | Assess current reporting and privacy duties, route rights requests to the appropriate decision maker. | Security Lead and counsel, L01–L02 |
| Providers and landlord | Respect service limits and site rules. Require change notices and access records. | Operations Lead, supplier register |
| Founders and insurer | Report material exposure and recovery capability quarterly. No insurance risk transfer assumed. | CEO, review minutes |

### Obligations register

Reviewed 18 December 2026. Security checks sources quarterly and on change with external counsel. Record the effective date, affected processes, control changes, owner and completion evidence before closing a change. These are scenario decisions, not a legal opinion or an exhaustive legal register.

| ID | Basis and boundary | Operational decision | Owner / evidence |
|---|---|---|---|
| L01 | [CERT-In directions, 28 April 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf), Indian body corporate | Designate and maintain a point of contact. Report covered incidents within six hours of noticing or being informed. Keep ICT logs securely in India for at least 180 rolling days and use clocks traceable to NIC or NPL. | Security Lead, E05 and E06 |
| L02 | [DPDP Act commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) and [2025 Rules](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) | Commencement is phased. Map each provision separately. Prepare for core processing duties before the 18-month phase. Distinguish processing customer tickets on instructions from our own staff and account decisions. Map notices, request routes, safeguards and erasure now. | Operations Lead, E10. Counsel checkpoint 15 January 2027. |
| D01 | Fictional enterprise service schedule | 99.9% monthly availability, four-hour recovery time and 60-minute recovery point. Notify affected customers within 24 hours of first awareness of suspected impact. | Platform and Support Leads, E04 and E05 |
| D02 | Fictional processing addendum | Keep ticket content in India. Purge live records within 30 days of verified termination, expire backup copies within the following 35 days, and replay deletion markers before restored data is released. Record approved holds. | Support Lead, E10 |
| D03 | Employment terms and software licences | Protect confidential material after departure and review dependency licences before release. | People and Engineering Leads, E02 and E07 |

## Leadership and process ownership

The 30 roles consist of the CEO, CTO, Security Lead, 12 engineers including the Platform and Engineering Leads, 6 support staff, 4 sales staff, 3 people/operations staff and 2 product staff. Leads are included in team counts. The CEO approves scope, resources, policies and elevated risks. The Security Lead can stop a release, maintains the register and reports performance directly to the CEO. The CTO acts as deputy unless reviewing their own work. The CEO assigns an independent reviewer where duties conflict.

Each quarter the Security Lead refreshes context with process owners, checks the inventory, scores risks and presents exceptions. Owners approve treatments and residual exposure. Engineering and Operations implement controls, preserve evidence and send measurements to Security. An independent auditor tests selected records. Leadership reviews results and funds improvements. The next assessment checks that changes worked. See [operating rules](../05-operations/operating-model.md) and [management decisions](../06-assurance/management-review.md).

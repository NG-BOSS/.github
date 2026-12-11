# Stage 1 research dossier: customer trust, communications security and revenue integrity

**Research cutoff:** 11 December 2026  
**Status:** Public documentary synthesis; candidate requirements remain under research  
**Evidence:** EVD-030–EVD-037

## Purpose and scope

This dossier investigates the integrity of customer identity and communications, security of customer information and records, fraud intelligence across providers, and the relationship between service events and revenue. It deliberately combines regulatory obligations, issuer disclosures, independent audit reporting and consumer complaint evidence.

The purpose is not to produce a compliance checklist for one jurisdiction. It is to identify the underlying operating capabilities that future BSS and OSS environments must support while retaining the jurisdiction, effective date and procedural status of each source.

## 1. The telephone number is a security-sensitive customer identity asset

The US Federal Communications Commission's November 2026 Federal Register notice sets 18 December 2026 as the compliance date for 47 CFR 52.37 for covered commercial mobile radio service providers. The controls include customer notification before a port-out is completed, advance notice of account protection measures, a no-cost account lock or freeze option, a fraud-reporting process and prompt documentation of fraudulent ports. The FCC describes how port-out fraud can transfer control of the customer's telephone number, calls and text messages to an attacker. [EVD-030]

This is a concrete regulatory milestone, not merely a forecast. The original order dates to 2023, but the final compliance date was announced in November 2026. The requirement is US-specific and applies to covered wireless providers.

**Research interpretation:** A telephone number is simultaneously a communications address, subscriber identifier, routing attribute and recovery channel used by other digital services. Changing its SIM association or porting it can therefore affect more than network access. It can alter who receives calls, messages, one-time codes and account-recovery communications.

The future operating environment should represent number and SIM changes as high-impact identity events. It should support risk-appropriate authentication, clear authority to request the change, notification through a channel not solely dependent on the number being transferred, customer-controlled protection, fraud reporting, rapid remediation and evidence of the decision and execution.

This does not mean every number change should be blocked or that a single authentication factor should be mandated by software design. The system must support risk-sensitive policy, legitimate customer journeys and jurisdiction-specific obligations.

## 2. Customer-data security is an event, evidence and notification lifecycle

The UK Information Commissioner's Office states that relevant public electronic communications service providers must report qualifying PECR personal data breaches within 72 hours of becoming aware of the essential facts, consider customer notification where privacy may be adversely affected, and maintain breach records describing facts, effects and remediation. The ICO guidance was updated in August 2025 to reflect the Data Use and Access Act change from 24 to 72 hours. [EVD-031]

In the United States, the current codified 2025 text of 47 CFR 64.2011 requires telecommunications carriers to notify federal law enforcement of a CPNI breach within seven business days after reasonable determination, followed by customer notification after the law-enforcement notification process. It requires breach and notification records to be retained for at least two years. The amendments published in February 2024 were delayed indefinitely, so the corpus records the currently codified text rather than treating the delayed amendments as operative. [EVD-033]

**Research interpretation:** Customer information security is not adequately represented by an access-control system or a security incident ticket alone. It requires a connected lifecycle:
- Identify the affected data categories, systems, customers and service relationships.
- Establish detection, discovery and reasonable-determination times.
- Assess impact and applicable jurisdictional duties.
- Record notification decisions, recipients, content, timing and any lawful delay.
- Coordinate customer protection, remediation and recovery.
- Preserve evidence and retention obligations.
- Reconcile the incident record with customer, service, identity and financial consequences.

The information model must distinguish customer profile data, subscriber identity, CPNI, traffic and location data, communications content, billing records, authentication credentials and operational metadata. These categories are not interchangeable, and their legal treatment varies.

## 3. Fraud prevention requires controlled information exchange across providers

Joint guidance from Comms Council UK, the Home Office and Ofcom, with ICO input, describes cross-provider and cross-sector data sharing as important to detecting and disrupting telecom-enabled fraud. It advises providers to establish a lawful basis, share the minimum necessary data, use established schemes, record what was shared, with whom and why, and correct records when suspicions prove unfounded. [EVD-032]

**Research interpretation:** Fraud is not contained within one operator's customer database. Number ranges, messaging routes, interconnect partners, resellers, aggregators, financial institutions and fraud-prevention organisations can each hold fragments of a pattern.

The future system should support governed intelligence exchange rather than unrestricted pooling. It needs to preserve the purpose, legal basis, provenance, confidence, recipient, retention, decision and outcome associated with a shared signal. It must also support correction and propagation of corrections when an initial suspicion is not substantiated.

This creates a difficult but important design tension: timely cross-ecosystem fraud detection versus data minimisation, privacy, false-positive correction and accountable decision-making.

## 4. Revenue accuracy is an end-to-end information and control problem

SK Telecom's 2025 annual business report, filed with the US Securities and Exchange Commission in April 2026, includes an independent auditor's key audit matter on the existence and accuracy of wireless service revenue. The auditor describes a complex chain spanning subscriber activation and cancellation, rate-plan changes, usage aggregation, rating, billing and related interfaces. The auditor's procedures included reviewing contract terms, assessing IT controls and comparing sampled cancellation bills against contract terms, rating data and cash collections. The financial statements received an unqualified audit opinion. [EVD-034]

The key audit matter does not mean the auditor found a misstatement or control failure. It does, however, provide direct evidence that revenue existence and accuracy depend on multiple interdependent systems and controls.

Ofcom's 2024 Complaints Handling Tracker, based on 6,321 interviews, records inaccurate bills, unexpected bill amounts, payment issues and charges customers said they should not have incurred among the reasons given by people who complained about billing and customer service. These figures describe a complainant population, not the prevalence of errors among all subscribers. [EVD-037]

The FCC's July 2025 Truth-in-Billing Notice of Proposed Rulemaking considers whether traditional billing and unauthorised carrier-change rules remain fit for the current market and proposes modernisation while preserving consumer protection against unauthorised charges. It is a proposal, not a final rule. [EVD-036]

**Research interpretation:** Revenue integrity is not just a billing engine function. It is the ability to prove that a recognised charge is consistent with:
- The correct customer, subscriber and account identity.
- The product, offer, contract and entitlement in force at the relevant time.
- The service state and lifecycle changes.
- The actual service and usage events.
- Aggregation, rating, pricing and applicable commercial rules.
- Invoices, credits, adjustments, refunds, collections and partner settlements.
- Financial recognition and audit evidence.

This chain becomes more complex with event-based services, API consumption, partner-mediated delivery, dynamic offers, machine consumers and agent-initiated transactions. The relationship between NGBOSS-REQ-025 and NGBOSS-REQ-028 should therefore be retained: one concerns the commercial lifecycle of network capability products; the other concerns the general integrity of service revenue and billing evidence.

## 5. Cybersecurity events can become customer and financial events

SK Telecom's filing states that wireless service revenue for 2025 was reduced by KRW 454,143 million through customer appreciation packages and early cancellation-fee waivers provided in response to a cybersecurity incident. [EVD-035]

This provides a concrete example of a security event propagating into customer treatment and financial outcomes. It does not establish the detailed cause of each credit or the precise data compromised.

**Research interpretation:** Security incident management, customer relationship management, contract and entitlement management, billing adjustments and financial reporting cannot operate as disconnected records. A future system should be able to trace an incident to affected services and customers, the remedies authorised, the credits and waivers applied, and the resulting financial treatment.

This is particularly relevant to automated operations. An agent that proposes a customer credit, suspends a service, changes an entitlement or initiates a cancellation must act within delegated authority and leave evidence that can be reconciled with the customer and financial record.

## 6. Cross-domain implications

| Operating concern | NG-BSS implications | NG-OSS implications | Shared foundation |
|---|---|---|---|
| Subscriber identity and number changes | Customer authentication, account protection, consent, service changes, remedies | SIM/eSIM association, numbering, porting execution, network activation | Identity, authority, event history, evidence |
| Customer information breach | Customer impact, notification, credits, complaints and regulatory reporting | Detection, affected assets and data flows, containment, restoration | Data classification, incident chronology, retention |
| Fraud intelligence | Customer risk, account controls, dispute and remediation | Traffic patterns, number misuse, interconnect and service blocking | Governed data sharing, provenance, correction |
| Revenue and billing | Product, contract, rating, invoices, credits, collections and financial reporting | Usage events, service state, network measurements and resource consumption | Event correlation, temporal state, auditability |
| Agent-mediated actions | Customer identity changes, credits, entitlements and commercial approvals | SIM changes, routing, service activation and operational intervention | Agent identity, delegated authority, approval and evidence |

## 7. Candidate requirements added to the baseline

- **NGBOSS-REQ-026:** Protected customer identity and high-impact account changes. The FCC compliance date is 18 December 2026 for covered US wireless providers. [EVD-030]
- **NGBOSS-REQ-027:** Governed customer-data breach and evidence lifecycle. UK PECR and US CPNI sources provide concrete, jurisdiction-specific notification and recordkeeping obligations. [EVD-031, EVD-033]
- **NGBOSS-REQ-028:** End-to-end service revenue and billing evidence integrity. An issuer filing and auditor key audit matter provide direct evidence of the multi-system nature of revenue integrity. [EVD-034]

All three remain under research. Their satisfaction status is not assessed. They are programme-level requirement hypotheses, not findings that operators are non-compliant or that their existing systems fail.

## 8. Research questions to deepen

1. How should a future system distinguish subscriber identity, customer identity, service identity, number ownership, SIM/eSIM identity and delegated account authority?
2. Which customer authentication journeys remain safe when the telephone number itself is compromised?
3. How should account locks, number-change freezes and fraud holds interact with emergency access, accessibility, legitimate roaming and service continuity?
4. How should breach records relate to data lineage, cryptographic inventory, service dependencies, customer notifications and retention policies?
5. How should fraud intelligence be shared across operators, aggregators, messaging providers, financial institutions and public bodies while supporting correction and contestability?
6. How should network usage records become defensible commercial evidence when multiple networks, providers, APIs and agents participate in delivery?
7. How should a system reconstruct the exact product, contract, price, entitlement and subscriber state that applied when an event occurred?
8. How should AI agents be authorised to execute customer-impacting and financially consequential actions, including refunds, credits, suspensions, port-outs and account recovery?
9. How do quantum-resistant cryptographic transitions affect long-lived customer records, communications, evidence archives, signatures, identity credentials and inter-provider trust?
10. Which regulatory obligations should be encoded as policy and workflow constraints, and which should remain external legal interpretation?

## Temporal and jurisdictional notes

- FCC SIM-swap and port-out controls: compliance date 18 December 2026 for covered US wireless providers. [EVD-030]
- UK PECR breach reporting: ICO guidance reflects a 72-hour reporting period following awareness of essential facts. [EVD-031]
- US CPNI breach records: current 2025 CFR text requires minimum two-year retention; the 2024 amendments to §64.2011 were delayed indefinitely. [EVD-033]
- FCC Truth-in-Billing: 2025 Notice of Proposed Rulemaking, not a final rule. [EVD-036]
- Ofcom complaint evidence: fieldwork November 2024 to January 2025, published as a survey of people who complained, not the full subscriber population. [EVD-037]
- SK Telecom revenue audit: 2025 financial year, filed April 2026. Key audit matter, not a finding of misstatement. [EVD-034, EVD-035]

## Sources

SRC-030 FCC SIM-swap and port-out fraud compliance-date announcement (18 November 2026); SRC-031 ICO PECR security breach guidance (updated 20 August 2025); SRC-032 Comms Council UK, Home Office and Ofcom telecom fraud data-sharing guidance (September 2026); SRC-033 47 CFR §64.2011, 2025 annual CFR edition; SRC-034 SK Telecom 2025 Annual Business Report, Form 6-K (April 2026); SRC-035 FCC 25-41 Truth-in-Billing Notice of Proposed Rulemaking (25 July 2025); SRC-036 Ofcom Complaints Handling Tracker 2024 (fieldwork November 2024 to January 2025).

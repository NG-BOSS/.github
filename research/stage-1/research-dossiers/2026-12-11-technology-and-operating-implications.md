# Stage 1 research dossier: technology transition and operating-system implications

**Research cutoff:** 11 December 2026  
**Status:** Initial public-evidence synthesis; candidate requirements remain under research  
**Evidence:** EVD-020–EVD-029

## Purpose

This dossier connects four developments that are often researched separately: post-quantum cryptographic transition, AI-native network operations, network inventory and digital-twin foundations, and network API monetisation. It distinguishes source observations, attributed positions, researcher interpretation and requirement hypotheses. The source and evidence registers remain canonical for provenance and limitations.

## 1. Cryptographic transition becomes an inventory and lifecycle problem

GSMA's PQ.07 describes post-quantum migration across satellite-to-ground, satellite-to-user and inter-satellite communications. It identifies long satellite lifecycles, constrained processing, latency, supply-chain complexity and multi-party coordination, and discusses cryptographic inventory, sensitive-data identification, hybrid approaches and PKI. [EVD-020]

ATIS's November 2026 5G PQC Migration Playbook announcement spans network functions, transport security, roaming, interconnect, management systems, OSS/BSS, cloud-native infrastructure, devices, software signing, PKI, hardware security modules and third-party services. It identifies cryptographic inventory and a Cryptographic Bill of Materials as migration concerns. [EVD-021]

**Synthesis:** PQC transition is not a one-time cryptographic library upgrade. It is an estate-wide discovery, dependency, prioritisation and controlled migration problem. The relevant unit of analysis includes where cryptography is used, what it protects, which identities and services depend on it, who controls the implementation, how long protected information remains sensitive, and when components can be changed.

Implications extend to network communications, roaming and interconnect; subscriber, customer, partner and machine identities; OSS/BSS interfaces; software signing, workload identity, PKI and HSMs; customer records, contracts and billing evidence; and supplier, cloud, satellite and device dependencies. Systems must represent mixed cryptographic states, hybrid operation, exceptions, vendor dependencies and migration evidence without assuming a single global cutover date.

**Candidate requirement NGBOSS-REQ-023:** The operating environment shall maintain an attributable inventory of cryptographic mechanisms and dependencies used by managed services, network functions, applications, identities, communications and records, and support risk-based assessment and controlled migration between approved cryptographic mechanisms.

This is a programme-level hypothesis. It does not prescribe a cryptographic algorithm, migration date or product boundary.

## 2. Agentic network operations require an operational actor and interaction model

The 9 December 2026 IETF Internet-Draft on AI-native network operations identifies emerging gaps in network management agent lifecycle, human-agent interaction and agent-to-agent task coordination. It is work in progress, not an approved standard. [EVD-022]

Protiviti's telecom-focused analysis highlights unique agent identity, graduated autonomy, task authority, containment and auditable action chains. It distinguishes an agent observing network conditions from changing live configurations and raises risks around agents authorising sensitive customer actions. [EVD-023]

**Synthesis:** An agent that can observe, reason, recommend, prepare or execute is not adequately represented as an undifferentiated automation job. It is an actor with purpose, owner, identity, capabilities, authority, context, lifecycle and potential to affect services, customers, resources and commercial outcomes.

Authority must be distinguished from technical access. An agent may be technically able to invoke an interface but not authorised to act for a particular principal, service, customer, resource or time window.

Candidate capabilities include agent registration and lifecycle; principal and delegation representation; task- and context-scoped authority; human approval and escalation; agent-to-agent task contracts; containment and revocation; and evidence correlation from intent to outcome.

**Candidate requirement NGBOSS-REQ-024:** The operating environment shall govern each network-operation agent through an attributable lifecycle and enforce context-, task- and impact-scoped authority for agent interactions and actions, including delegation, approval, escalation, containment, revocation and outcome evidence.

This extends, but does not replace, NGBOSS-REQ-020 on cross-domain agent identity and delegated authority.

## 3. Network inventory must become a reconciled model of changing reality

IQGeo's vendor-commissioned Ground Truth Survey, fielded by Vanson Bourne among 500 senior telecom decision-makers in the US, Canada and UK, reports widespread concerns about physical network record accuracy and delayed updates. Findings are self-reported and must not be generalised beyond the sample without qualification. [EVD-024]

ITU-T Y.3094 specifies digital-twin network model requirements including hardware assets, operational status, physical location and logical affiliation, software assets, network inventory and allocation states for devices, links, spectrum and virtual resource pools. [EVD-025]

TM Forum's September 2026 analysis identifies data quality, legacy systems, governance and compliance as barriers to scaling AI in network domains, and describes digital twins, unified data models and inventories as parts of operator strategies. This is comparative evidence, not an NG-BOSS architecture prescription. [EVD-026]

**Synthesis:** The central issue is divergence between infrastructure state and records used to plan, build, activate, assure, maintain, charge for and optimise services. Static asset registers are insufficient when resources are software-defined, virtualised, dynamically allocated, shared across providers and modified continuously by people, controllers and agents.

A useful inventory model must distinguish resource identity; physical, logical, virtual, software and service resources; ownership, administrative control, operational control and usage rights; planned, discovered, observed, configured, verified and authoritative states; allocated, reserved, available, consumed, idle and retired states; current from historical state; and source assertion from corroborated state.

Inventory becomes a shared operational knowledge base, but not necessarily one monolithic database. Reconciliation, semantic relationships, temporal state and provenance matter more than physical centralisation.

Candidate capabilities include resource identity and semantic modelling; event-driven state updates; multi-source reconciliation; confidence and provenance; dependency and impact analysis; allocation and reservation; digital-twin synchronisation; and cross-provider resource views.

The existing **NGBOSS-REQ-021** remains the programme-level requirement hypothesis for reconciled physical, virtual and cloud-native resource state. This tranche adds evidence of reported physical-record problems, model requirements and AI-readiness barriers. It does not establish that all operators lack an adequate inventory solution.

## 4. Network API commercialisation requires more than technical exposure

GSMA's April 2026 analysis says enterprise awareness and usage of network APIs do not automatically translate into material operator revenue. It describes tactical API embedding, diffuse value attribution and purchasing decisions that may sit with enterprises or system integrators. [EVD-027]

A September 2026 GSMA member contribution states certification does not establish buyer demand, developer onboarding, sales qualification, production deployments or recurring usage. [EVD-028]

Ericsson's vendor-published summary of Appledore Research presents legacy monetisation platform cost and architectural rigidity as constraints on new use cases and participation in emerging value chains. This supplier-associated claim requires independent corroboration. [EVD-029]

**Synthesis:** Network API monetisation is an end-to-end commercial operating problem. Technical availability is only one stage. A provider must discover and qualify demand, define a product and service promise, onboard a developer or enterprise, establish identity and entitlement, agree terms and price, measure consumption, attribute value and usage, charge correctly, reconcile partner shares, handle disputes and demonstrate recurring value.

The commercial chain may involve an operator, API aggregator, cloud provider, enterprise buyer, developer, application provider and end user. The party exposing an API may not be the party contracting with the enterprise or collecting payment.

Candidate capabilities include API product lifecycle; developer and enterprise onboarding; partner and channel management; contract and entitlement; pricing and rating; event correlation; invoice and settlement; dispute and adjustment; and commercial funnel and revenue analytics.

**Candidate requirement NGBOSS-REQ-025:** The business operating environment shall support network capability products from discovery and qualification through developer and enterprise onboarding, offer, contract, entitlement, consumption, charging, invoicing, partner settlement and dispute resolution, preserving traceability between commercial terms, invocation evidence and recognised revenue.

This is distinct from NGBOSS-REQ-022, which focuses on correlating machine identity, authority, capability invocation and charging evidence.

## 5. Cross-domain dependencies

| Concern | Cryptographic transition | Agentic operations | Inventory intelligence | API commercialisation |
|---|---|---|---|---|
| Identity | Trust anchors and certificates | Agent, principal and delegation | Resource and provider identity | Developer, consumer and service identity |
| Authority | Key use and cryptographic policy | Task-scoped permissions | Ownership, control and allocation rights | Entitlement, contract and usage rights |
| State and evidence | Algorithm, key and certificate state | Plan, action, approval and outcome | Observed, reconciled and allocated resource state | Invocation, usage, charge and settlement events |
| Lifecycle | Migration and crypto-agility | Agent registration, suspension and retirement | Resource discovery, change and retirement | Product, contract, API and partner lifecycle |
| Trust | Confidentiality, integrity and authenticity | Bounded autonomy and accountability | Provenance and confidence in resource state | Verifiable commercial evidence and dispute support |

A single workflow can cross all four domains. An authorised agent may discover available capacity, select a provider, invoke an API, trigger a service change and generate a charge. The system must establish agent authority, communication trust, resource state and rights, commercial entitlement and evidence for the transaction.

## 6. Findings and open research questions

Supported findings:
1. Telecom PQC migration is being framed as an estate-wide inventory, risk and coordination problem, including OSS/BSS and non-terrestrial dependencies. [EVD-020, EVD-021]
2. AI-native network operations are generating explicit questions about agent lifecycle, human-agent interaction and agent-to-agent coordination. [EVD-022, EVD-023]
3. Public industry evidence reports physical network data-quality and update-latency challenges, while technical model requirements span physical, logical, software and virtual resource information. [EVD-024, EVD-025, EVD-026]
4. API certification and technical exposure do not by themselves establish commercial adoption or recurring revenue. [EVD-027, EVD-028]
5. Legacy charging and billing rigidity is a vendor-associated concern requiring independent corroboration. [EVD-029]

Further public research should investigate:
- Operator filings, tenders and security programmes disclosing cryptographic inventories, migration budgets, milestones and supplier requirements.
- Publicly documented agent identity and authority controls, distinguishing production deployment from trials.
- Procurement specifications for authoritative inventory, reconciliation, field verification, digital twins and resource allocation.
- Operator disclosures on API monetisation, charging transformation and revenue assurance.
- Implications for customer communications, subscriber records, call detail records, usage records and billing evidence.
- Which requirements are common to NG-BSS and NG-OSS and which reflect distinct business or operational responsibilities.

## Requirement baseline treatment

The new requirement hypotheses are NGBOSS-REQ-023 (cryptographic dependency inventory), NGBOSS-REQ-024 (governed network-operation agents) and NGBOSS-REQ-025 (network API commercial lifecycle). New evidence is also linked to existing NGBOSS-REQ-020 and NGBOSS-REQ-021. Satisfaction remains not_assessed: these sources do not establish the implementation state of any named operator.

## Sources

SRC-020 GSMA PQ.07 (February 2026); SRC-021 ATIS 5G Telecommunication PQC Migration Playbook announcement (18 November 2026); SRC-022 IETF AI Native Network Operations Internet-Draft (9 December 2026); SRC-023 Protiviti telecom agent identity analysis (8 December 2026); SRC-024 IQGeo/Vanson Bourne Ground Truth Survey 2026 (8 October 2026); SRC-025 ITU-T Y.3094 (April 2026); SRC-026 TM Forum inventory and AI analysis (28 September 2026); SRC-027 GSMA Open Gateway monetisation analysis (22 April 2026); SRC-028 GSMA member contribution on API monetisation (8 September 2026); SRC-029 Ericsson/Appledore charging and billing analysis (30 September 2026).

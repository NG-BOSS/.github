# Distributed usage, charging and settlement evidence across provider ecosystems

**Research cutoff:** 11 December 2026  
**Status:** Public-documentary synthesis. Candidate requirements are not approved specifications.

## Research question

When a service spans multiple networks, infrastructure owners, cloud or edge platforms, APIs and AI agents, how can each party establish what was delivered, by whom, under whose authority, at what cost, and with what financial consequence?

## 1. Significant standards development: BCE in 3GPP Release 19

3GPP TS 32.240 V19.5.0, published October 2026, explicitly identifies TAP and GSMA Billing and Charging Evolution (BCE) as mechanisms for settling inter-PLMN roaming accounts. It describes the visited network collecting CDRs and routing them into BCE reporting and invoicing. The home network reconciles BCE reports and charging documents against its own records before subscriber billing. Its history records a September 2026 change request adding BCE for inter-PLMN settlement. [EVD-046]

This is significant: usage records, wholesale reports, charging documents, partner reconciliation and retail billing are linked in current charging architecture. It is a bounded roaming process, not a universal model for cloud, edge, network API, marketplace or AI services. The specification does not prove universal deployment.

## 2. What charging standards establish

3GPP TS 32.240 distinguishes offline, online and converged charging. Online charging can authorise resource use before or during consumption; offline charging processes usage after it occurs. Authorisation is not proof of consumption. A usage record is not proof of the amount owed. A charging document is a financial assertion derived from evidence and commercial rules. [SRC-045; EVD-046]

3GPP TS 32.255 describes CHF CDR generation and partial-record closure. A session may generate multiple related records as QoS, location, serving node, PLMN, radio access type, handover, UPF or access configuration changes. Sequence, opening time, duration and closure information support the record lifecycle. [EVD-047]

One session therefore need not equal one record. Downstream processing must distinguish session, charging request, partial record, final record, correction and commercial statement. The specification does not define a universal identifier spanning mobile usage, cloud workloads, API invocations and enterprise outcomes.

## 3. Inter-operator settlement and reconciliation

The GSMA public BCE overview identifies Usage Data Reports, Billing Statement Reports and Detailed Data Records, with reconciliation of usage and/or charges, reject and dispute reporting, and flexible settlement periods. Detailed BCE specifications are member-restricted and were not accessed. [EVD-048]

The core distinction is that usage evidence is not a financial statement; a statement is not automatically accepted; wholesale settlement and retail billing are linked but distinct; and contracts determine measurement definitions, currency, mark-ups, tolerances and dispute rules.

## 4. Protocol accounting: delivery is not truth

RADIUS accounting specifies session identifiers, start/stop correlation and acknowledgement when an accounting packet is successfully recorded. [EVD-049] This addresses delivery and correlation, not measurement correctness or financial acceptance. The research separates origin, intermediation, receipt, validation, commercial acceptance and financial treatment.

## 5. Long-term evidence integrity

ETSI TS 119 511 identifies private-key validity, certificate validity, revocation-information availability, hash-function resistance and public-key resistance as determinants of expected evidence duration. [EVD-050]

A record may need to remain useful after its originating platform is replaced, a supplier exits, a signing key expires or an algorithm is no longer trusted. Retaining the original file alone may not preserve later verifiability. Preserve provenance, validation material, trusted time context, access history and cryptographic migration history. Retention periods must be grounded in applicable law, contract, accounting and dispute requirements. No universal period is proposed.

## 6. Candidate evidence lifecycle

```mermaid
flowchart LR
 A["Resource or service use"] --> B["Source measurement / event"]
 B --> C["Record creation and sequencing"]
 C --> D["Transport, receipt and acknowledgement"]
 D --> E["Validation and correlation"]
 E --> F["Charging / rating"]
 F --> G["Statement or charging document"]
 G --> H["Partner reconciliation"]
 H --> I["Acceptance, rejection or dispute"]
 I --> J["Settlement, invoice or adjustment"]
 J --> K["Preservation and later reconstruction"]
```

This is an analytical lifecycle, not a claim that every provider follows one linear process.

## 7. Candidate requirements and scenarios

Four candidate requirements are added:
- **REQ-033:** Federated usage-event provenance and correlation.
- **REQ-034:** Usage, charging and settlement reconciliation lifecycle.
- **REQ-035:** Versioned charging policy and reproducible financial calculation.
- **REQ-036:** Long-term integrity and verifiability of usage evidence.

Four scenarios are proposed:
- **SCN-010:** Reconcile usage across a service that changes access and infrastructure provider.
- **SCN-011:** Rate and settle an agent-mediated network and edge service.
- **SCN-012:** Reconcile wholesale roaming charges before retail billing.
- **SCN-013:** Reconstruct a disputed charge using preserved source and calculation evidence.

SCN-012 is grounded in documented roaming processes. The other scenarios extend the research into multi-access, agent-mediated and long-lived evidence situations. They are research constructs, not claims of common current practice.

All four requirements remain under research, satisfaction not assessed. They do not prescribe blockchain, a central ledger, a universal event schema, one billing engine or a single source of truth.

## 8. BSS and OSS implications

The evidence does not support a simplistic split in which OSS records usage and BSS calculates bills. Source measurement may be created by network functions, cloud platforms, API gateways, edge infrastructure or applications. Its context depends on service composition, resource allocation, identity, policy and operational state. Commercial interpretation depends on contracts, entitlements, tariffs, partner allocations and dispute rules.

NG-OSS research should examine source measurement, record generation, sequencing, delivery, provenance, operational exceptions and evidence preservation. NG-BSS research should examine billable-unit definitions, rating policy, commercial agreements, reconciliation, partner settlement, invoice adjustment and financial close. This is an analytical responsibility distinction, not a requirement for separate products or systems.

## 9. Next documentary investigation

Reconstruct an end-to-end public billing or settlement dispute, including available contract, technical record path, charging rules, reconciliation outcome and adjustment. Compare 3GPP charging with cloud metering, API platform usage and GPU/edge consumption models.

No organisation or participant has been contacted. No interviews, recruitment or fieldwork are part of this tranche.

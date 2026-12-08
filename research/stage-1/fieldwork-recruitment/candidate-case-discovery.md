# Stage 1 candidate case discovery and preliminary screening

**Status:** Public-source candidate leads only. None is selected, confirmed accessible, consented or reconstructed.

## Purpose and method

This inventory converts publicly documented operating events into leads for PCR-001 (multi-provider enterprise service accountability), PCR-002 (provider substitution and continuity) and PCR-003 (usage measurement and wholesale settlement disputes).

Public case studies are discovery signals, not primary evidence. Most are authored by vendors or delivery partners and may omit failure, commercial disagreement, contractual detail and the perspectives of other parties. A public-source match does not establish participant availability or that the event meets the reconstruction protocol.

The fieldwork register holds candidate records, public source URLs, preliminary fit rationale, limitations and next actions. Candidate IDs are leads, not confirmed cases.

## Preliminary candidate leads

### PCR-001: Enterprise service composition and accountability

**CAND-001: Global telco cloud service broker and local operator/ISV integration**

UST describes a Europe-based global telecommunications group whose cloud service broker had difficulty onboarding local telecom operators and independent software vendors and harmonising invoices. The reported intervention introduced APIs and partner integrations.

- Public source: [UST case study](https://www.ust.com/en/insights/ust-helped-global-telco-resolve-integration-issues-with-csb-improved-on-time-billing-by-thirty-percent)
- Relevance: partner onboarding, service integration, invoice harmonisation and multi-party operating coordination.
- Limitation: client and participating providers are unnamed; the account is written by the delivery partner; enterprise end-to-end accountability is not established.
- Screening question: can the client, broker owner, local operator or ISV provide independent accounts of a bounded onboarding or billing event?

**CAND-002: PCCW Global Console Connect cloud connectivity provisioning**

Google Cloud's customer story describes PCCW Global using Console Connect to orchestrate connectivity to Google Cloud, with a transaction involving multiple network devices and systems and correlation across subsystems.

- Public source: [Google Cloud customer story: PCCW Global](https://cloud.google.com/customers/pccw-global)
- Relevance: API-triggered service composition, network/cloud hand-offs, multi-system orchestration and transaction traceability.
- Limitation: this may be a provider-controlled workflow rather than a multi-provider contractual service. The enterprise customer perspective and allocation of accountability are not shown.
- Screening question: can a specific enterprise provisioning or change event be reconstructed with customer, PCCW and cloud-provider perspectives?

### PCR-002: Provider substitution, migration and continuity

**CAND-003: Anonymised MNO switch and customer-base migration**

TELUS Digital describes supporting an anonymised pay-TV and retail wireless provider switching its mobile network operator and migrating its customer base, with data, API, compatibility and number-porting challenges.

- Public source: [TELUS Digital case study: network migration](https://www.telusdigital.com/insights/enterprise-it/resource/telecom-network-migration)
- Relevance: direct provider substitution, large-scale customer migration, number porting, data migration and continuity.
- Limitation: client and MNO identities are undisclosed; reported outcomes are vendor-authored; exit rights, liability, commercial settlement and rollback are not described.
- Screening question: can the client or either MNO be identified through a legitimate referral, and can independent perspectives be obtained?

**CAND-004: Virgin Media O2 workforce connection migration**

Virgin Media O2 Business describes migrating approximately 15,000 workforce connections onto the O2 network following the 2021 merger.

- Public source: [Virgin Media O2 Business workforce migration](https://www.virginmediao2business.co.uk/insights/case-studies/workforce-migration/)
- Relevance: a UK-based migration with operational scale, asset/account assignment questions and internal service transition.
- Limitation: this is an intra-group migration following merger, not clearly a switch between independent providers. It should be a comparator, not presumed to satisfy PCR-002.
- Screening question: did the event include an independent provider transition or is it only useful as an internal migration comparator?

### PCR-003: Usage measurement, charging and settlement dispute

**CAND-005: Wholesale CDR reconciliation and disputed carrier invoices**

Sagacity describes a large, anonymised telecommunications provider that could not validate invoices from another phone company or adequately substantiate its own outgoing wholesale billing. A CDR reconciliation process applied rating and charging rules and produced evidence for invoice assurance and disputes.

- Public source: [Sagacity: Assurance and Reporting for Wholesale Billing and Charging (PDF)](https://25663279.fs1.hubspotusercontent-eu1.net/hubfs/25663279/Case%20Studies/Assurance%20and%20Reporting%20for%20Wholesale%20Billing%20and%20Charging%20V1-2.pdf)
- Relevance: bilateral usage evidence, rating rules, invoice reconciliation, dispute claims and revenue assurance.
- Limitation: both counterparties are unnamed; the case is vendor-authored; reported monetary outcomes and dispute resolution are not independently verified.
- Screening question: can the customer and counterparty billing/revenue-assurance roles be reached, and can one actual disputed billing period be reconstructed?

## Preliminary assessment

| Candidate | PCR | Public fit | Access confidence | Current disposition |
|---|---|---|---|---|
| CAND-001 UST cloud service broker | PCR-001 | Moderate | Low | Screen access and enterprise accountability fit |
| CAND-002 PCCW Console Connect | PCR-001 | Moderate | Low | Screen customer and multi-provider boundary |
| CAND-003 TELUS MNO switch | PCR-002 | Strong event fit | Low | Priority access enquiry; anonymised |
| CAND-004 Virgin Media O2 migration | PCR-002 | Potentially strong event fit | Moderate public identifiability | Conditional candidate; confirm incumbent independence and contract exit |
| CAND-005 Sagacity wholesale CDR reconciliation | PCR-003 | Strong event fit | Low | Priority access enquiry; anonymised |

These are qualitative discovery judgements, not completed rubric scores. Do not assign selection scores until direct screening establishes participant independence, evidence access, consent feasibility and event boundaries. Public identifiability does not equal participant availability.

## Cross-case evidence gaps

The public material does not yet establish who held contractual accountability versus actual decision authority and operational control; how customer recourse, service credits, liability and commercial disputes were handled; whether source records and decision logs can be independently corroborated; the full event chronology, including failed hand-offs and negative outcomes; whether reported outcomes were measured independently; or whether a case reflects repeatable practice or a one-off delivery project.

## Recommended screening order

1. **CAND-003 and CAND-005:** closest public fit to the defining event for PCR-002 and PCR-003. Their anonymity is the primary access risk.
2. **CAND-001:** useful for testing partner integration and invoice harmonisation across a broker ecosystem, subject to establishing customer-side accountability.
3. **CAND-002:** useful for API-mediated network/cloud composition, subject to proving that more than one provider's service responsibility is genuinely in scope.
4. **CAND-004:** retain as a UK comparator for migration planning, but do not count as provider substitution unless screening changes the current interpretation.

In parallel, seek independently accessible cases through enterprise service owners, wholesale billing and revenue-assurance practitioners, network migration integrators and provider transition teams. Do not overfit the sample to the five public success stories.

## Screening and selection gates

For every lead: confirm a bounded real event and its period; establish participating organisations and roles; establish direct participant knowledge and potential conflicts; determine whether at least two materially different perspectives can be obtained; identify contemporaneous records or approved alternatives; assess consent, attribution, privacy and restricted-information handling; and apply the case-selection rubric with reasons for selection, deferral or rejection.

Only after these gates should a candidate move from pending to selected in the register and be linked to a primary case reconstruction record. Do not place private contact details or restricted artefacts in this public repository.

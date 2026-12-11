# Stage 1 documentary case reconstruction: PCR-001 to PCR-003

**Status:** Desk-based reconstruction of public sources only. No participant has been contacted, no primary interview has occurred, no private artefact has been obtained, and none of the three cases is selected for primary fieldwork.
**Research cut-off:** 8 December 2026

## Purpose and evidential discipline

This report turns three promising public cases into bounded documentary research dossiers. It does not populate the primary-case capture records with invented actors, interviews, decisions or findings.

Evidence classes used here:
- **Public primary record:** court judgment, filed pleading, regulatory document or provider case account.
- **Party allegation:** a claim made in litigation, not a judicial finding.
- **Provider-authored account:** an organisation's description of its own service or delivery.
- **Secondary docket report:** a third-party index of case events, requiring official-record corroboration.
- **Research inference:** an interpretation or question derived from the sources, not an established event fact.

## PCR-002: EE, Virgin Mobile Telecoms and Vodafone

### Bounded documentary question

How did a wholesale MVNO relationship, exclusivity terms and a 5G alternative-supply mechanism interact when Virgin Mobile began moving customers from EE to Vodafone, and what does the public record establish about migration rights, commercial accountability and the limits of legal recourse?

### Publicly documented chronology

| Sequence | Date / period | Event | Evidence class |
|---|---|---|---|
| 1 | 28 August 2013 | EE and Virgin Mobile entered a Telecommunications Supply Agreement (TSA). EE supplied access to its mobile network for Virgin Mobile's 2G, 3G and 4G services. | Court of Appeal judgment |
| 2 | Initially to 31 March 2018; later amended | The TSA contained an exclusivity period requiring Virgin Mobile to use EE's radio access network for the covered services, subject to later amendment. | Court of Appeal judgment |
| 3 | 9 December 2016 | An amendment introduced a route for Virgin Mobile to source 5G from another MNO if it could not agree 5G supply with EE; clause 5B.2 also allowed linked 2G-4G services for customers receiving alternative-sourced 5G. | Court of Appeal judgment |
| 4 | May 2019 | EE launched its 5G service. | Court of Appeal judgment |
| 5 | Around January 2021 | Virgin Mobile entered an agreement with Vodafone for 5G and began migrating customers from EE to Vodafone. | Court of Appeal judgment |
| 6 | Subsequent litigation | EE alleged that some migration went beyond clause 5B.2, including migration of customers receiving only 2G-4G services. Virgin Mobile disputed the claim. | Party positions summarised in judgment |
| 7 | 4 February 2025 | The Court of Appeal dismissed EE's appeal by a 2:1 majority. The issue before it concerned interpretation of the TSA's exclusion of liability for anticipated profits and the viability of EE's damages claim, not a full technical audit of migration execution. | Court of Appeal judgment |

**Principal source:** [EE Ltd v Virgin Mobile Telecoms Ltd [2025] EWCA Civ 70](https://www.bailii.org/ew/cases/EWCA/Civ/2025/70.html)

### What the judgment establishes

- The parties, their wholesale relationship and the relevant TSA structure are identified.
- The exclusivity obligation and the 2016 5G alternative-supply mechanism are described.
- The judgment records that Virgin Mobile contracted with Vodafone and began migrating customers around January 2021.
- EE's claim concerned alleged migration beyond the contractual permission and the resulting lost wholesale charges.
- The appeal was dismissed by a majority. The judges disagreed in their reasoning, with Phillips LJ dissenting.

### What it does not establish

- It does not provide a complete migration runbook, migration-wave chronology or customer-level outcome record.
- It does not establish continuity rates, failed ports, rollback, customer complaints or service degradation.
- It does not independently verify the number or categories of customers migrated.
- The appeal decision should not be represented as a technical finding that every migration was contractually permitted or prohibited. The appeal issue was the exclusion clause and the claim for anticipated profits.
- The public judgment does not provide Vodafone's independent operational account.

### Reconstruction plan

1. Separate the contractually permitted cohort (customers receiving 5G from an alternative MNO and associated 2G-4G services under clause 5B.2) from the migration activity EE alleged was outside that permission.
2. Reconstruct the migration lifecycle: cohort identification, eligibility decision, Vodafone service activation, SIM/profile or provisioning changes, customer communications, porting, service acceptance and post-migration assurance.
3. Identify who owned each decision: Virgin Mobile commercial/product, EE wholesale, Vodafone wholesale/operations, and any migration delivery partner.
4. Request sanitised evidence only if permissioned: contract clause extracts, migration governance records, cohort-level counts, exception reports, service assurance measures and dispute correspondence.
5. Treat litigation submissions as claims by the submitting party; seek independent operational accounts from both sides and Vodafone.

**Decision:** Priority documentary PCR-002 lead. Primary fieldwork selection remains conditional on access to at least two materially independent operational perspectives and evidence beyond the judgment.

## PCR-001: SGN and Arqiva managed operational connectivity

### Bounded documentary question

How does a managed connectivity provider coordinate multiple terrestrial mobile networks and satellite paths for a safety-critical enterprise customer, and how are service accountability, resilience, assurance and underlying-provider dependencies governed?

### Publicly documented operating model

Arqiva's detailed case account states that:
- SGN began working with Arqiva in 2011.
- The earlier connectivity estate used VSAT satellite links and later expanded to LTE mobile connectivity and BGAN satellite services.
- In 2024, SGN selected Arqiva Managed Connectivity across 383 sites in England and Scotland.
- The service uses diverse primary and secondary paths, combining cellular and satellite technologies with automatic rerouting.
- Arqiva works across multiple UK mobile network operators and uses UK-issued, UK-only roaming SIMs.
- Arqiva provides 24/7 monitoring and describes quarterly performance reviews and innovation sessions.
- The case account states a contractual 99.9% network availability guarantee.

Sources:
- [Arqiva detailed SGN case study](https://www.arqiva.com/resources/case-studies/utilities/building-resilience-in-an-era-of-compounding-threats)
- [Arqiva's 22 July 2024 announcement](https://www.arqiva.com/news/arqiva-sgn)

### Important correction to the earlier screening

The earlier public-source assessment stated that underlying network-provider plurality was not established. Arqiva's detailed case account now explicitly says that it works across multiple UK MNOs and describes this as carrier diversity. CAND-006 therefore has stronger support for a multi-provider technical dependency than previously recorded.

However:
- The MNOs and satellite service providers are not individually named.
- The source is authored by Arqiva, the prime managed-service provider.
- A multi-provider technical service does not by itself prove that SGN contracts with each underlying provider directly.
- The 99.9% figure is a contractual guarantee described by Arqiva, not an independently measured achieved availability result.
- No specific outage, rerouting event or service-level dispute is reconstructed.

### Reconstruction plan

1. Establish whether the 383-site scope is the complete 2024 managed-service scope and reconcile it with the 230-site July 2024 announcement.
2. Map the contractual chain: SGN-Arqiva, Arqiva-MNO, Arqiva-satellite provider and any other operational suppliers.
3. Identify the prime accountability boundary and the responsibilities retained by underlying carriers.
4. Select one bounded event: carrier outage, satellite failover, multi-MNO rerouting, service change or assurance review.
5. Seek separate SGN and Arqiva accounts plus sanitised availability, incident, escalation and service-review artefacts.

**Decision:** Strong conditional PCR-001 candidate. Advance if SGN can corroborate the service account and a bounded event can be accessed. Retain the distinction between multi-provider technical dependencies and direct customer contractual relationships.

## PCR-003: T-Mobile USA and Lycamobile USA wholesale usage-data dispute

### Bounded documentary question

How did an error in subscriber identity allocation propagate into usage records and wholesale billing, how did the parties detect and contest the resulting invoice position, and how was the dispute resolved?

### Publicly documented chronology

| Sequence | Date / period | Event | Evidence class |
|---|---|---|---|
| 1 | 8 February 2012 | T-Mobile and Lycamobile entered a Wholesale Supply Agreement, subsequently amended. | Court-filed pleadings |
| 2 | 21 April 2022 | The Eighth Amendment took effect, including a revised pricing and minimum-payment schedule. | T-Mobile complaint and Lycamobile answer/counterclaim |
| 3 | Around 1 July 2021 | T-Mobile's complaint alleges that an IMSI allocation error meant some Lycamobile subscriber identities were not allocated to the third-party billing service used for Lycamobile processing, causing usage to be omitted from T-Mobile billing records. Lycamobile's counterclaim separately alleges T-Mobile acknowledged a human error on this date. | Opposing party pleadings; allegations, not findings |
| 4 | 11 July 2022 | Lycamobile's counterclaim says it notified T-Mobile of CDR inaccuracies and repeatedly followed up. | Lycamobile allegation |
| 5 | 2 August 2022 | Lycamobile's counterclaim says T-Mobile responded and identified lines with missing data in T-Mobile invoices. | Lycamobile allegation |
| 6 | July-August 2022 | T-Mobile's complaint says it investigated the discrepancy and corrected IMSI allocation by 31 August 2022. | T-Mobile allegation |
| 7 | September-November 2022 | The parties disputed invoices and payment obligations. T-Mobile alleged Lycamobile withheld amounts due; Lycamobile challenged confidence in usage data and alleged that inaccurate information had affected its commercial arrangements. | Opposing party pleadings |
| 8 | 16 December 2022 | T-Mobile filed its complaint in King County Superior Court. | Filed complaint |
| 9 | 2023 | Lycamobile filed an answer and counterclaim, alleging CDR inaccuracies, missing usage data, inadequate explanation and failures to resolve the dispute in good faith. | Filed answer/counterclaim |
| 10 | 11 September 2024 | A commercial docket index records a notice of settlement and authorisation to strike the trial date. | Secondary docket index; verify officially |
| 11 | 19 September 2024 | The same docket index records an order of dismissal with prejudice. | Secondary docket index; verify officially |

Public documents:
- [T-Mobile complaint, filed 16 December 2022](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/blt47a6555fe800fff8/6626a1f8aabe2603ae62f24e/13.pdf)
- [Lycamobile answer and counterclaim](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/blt88bca82c7fe88dfa/6626a22625f1eb17ad377729/30.pdf)
- [FCC DA 24-387, describing the commercial dispute as being litigated in state court](https://www.govinfo.gov/content/pkg/GPO-FCC-Rcd-V39No5/pdf/GPO-FCC-Rcd-V39No5.pdf)
- [Trellis docket index](https://trellis.law/case/53033/22-2-20756-6-sea/t-mobile-usa-inc-vs-lycamobile-usa-inc)

### Competing accounts and evidence boundaries

**T-Mobile's complaint alleges:**
- T-Mobile provided CDRs at 15-minute intervals and monthly, alongside usage and invoice reports.
- Some Lycamobile IMSIs were not allocated to the third-party billing service.
- The resulting omission caused under-reporting of Lycamobile usage charges.
- T-Mobile corrected the allocation and subsequent invoices reflected usage.
- Lycamobile disputed invoices and failed to pay amounts T-Mobile considered due.

**Lycamobile's answer and counterclaim alleges:**
- It identified CDR inaccuracies and raised them with T-Mobile in July 2022.
- T-Mobile acknowledged missing data and an IMSI allocation error.
- The inaccurate data persisted through part of the period relevant to the Eighth Amendment and affected Lycamobile's commercial planning.
- T-Mobile did not adequately explain or resolve the issue and failed to engage in good-faith dispute resolution.

These positions are not reconciled by the pleadings. The public docket index records a negotiated settlement and dismissal with prejudice, but the settlement terms and any admissions or financial adjustments are not established by the sources reviewed. Do not state that either party's allegations were judicially proven.

### Reconstruction plan

1. Build an evidence lineage: subscriber identity allocation → network usage event → CDR generation → mediation/billing processing → invoice summary → wholesale charge.
2. Distinguish record completeness, usage measurement, subscriber identity mapping, rating, invoice aggregation and payment commitment.
3. Reconstruct the competing invoice positions and contractual dispute windows, including the parties' responsibilities to provide and challenge usage data.
4. Establish what was known by each party at each point, when the discrepancy was detected, what was corrected and how the correction was verified.
5. Corroborate settlement and dismissal dates using official court records if accessible.
6. Seek a permissioned, sanitised evidence walkthrough from both parties. The third-party billing provider should be included only if it can be identified through legitimate public evidence or permissioned referral.

**Decision:** Leading PCR-003 documentary case. Strongest of the current candidates for bilateral dispute reconstruction, but primary selection requires independent party access and a non-confidential evidence walkthrough.

## Cross-case implications for further research

These cases expose different responsibility structures without yet justifying a target capability or architecture model:

- **Prime accountability over federated dependencies:** SGN-Arqiva provides a case of a managed-service provider coordinating multiple MNOs and satellite paths. Research must establish whether operational accountability is centralised while technical execution remains distributed.
- **Contractual portability versus practical migration:** EE-Virgin Mobile-Vodafone shows that the right to substitute a provider can be conditional on service cohort, contract wording and the scope of associated services. The public judgment does not reveal the full operational cost of switching.
- **Usage evidence as a commercial control:** T-Mobile-Lycamobile shows how identity allocation and data processing can affect wholesale usage evidence, invoice confidence, payment and commercial disputes. It also shows why a complete evidence chain and independent dispute resolution matter.

These are case-specific research propositions, not findings about prevalence across the telecommunications industry.

## Immediate research decisions

1. PCR-002: complete a clause-by-clause documentary chronology and seek permissioned operational perspectives from EE, Virgin Mobile and Vodafone.
2. PCR-001: request an independent SGN account and identify one bounded service event, with Arqiva's multi-MNO dependency and SLA claims as the screening focus.
3. PCR-003: verify the T-Mobile/Lycamobile settlement and dismissal against official records, then assess whether both parties can participate in a sanitised evidence walkthrough.
4. Keep all primary case records in planned status until consent, access and evidence conditions are satisfied.


## Supplemental documentary research: wholesale disputes, cloud input economics and procurement

**Research cut-off:** 11 December 2026. Public documentary research only. No organisation or participant has been contacted. This supplement does not change PCR-003's primary-case status or imply private evidence access.

### PCR-003: deeper reconstruction

T-Mobile's complaint describes a Wholesale Supply Agreement dating from 2012, amended several times, with monthly billing for voice, data and SMS; recurring charges linked to subscriber counts; usage charges; minimum purchase guarantees; advance service payments; and a security deposit. It describes a 15-day invoice dispute period and says T-Mobile supplied CDRs at 15-minute intervals and monthly, plus usage and invoice reports. These details are allegations in a party pleading, not judicial findings.

T-Mobile alleged that a block of IMSIs assigned to Lycamobile was not allocated to the third-party billing service processing Lycamobile usage. It said that some usage was omitted from billing records and the allocation was corrected by 31 August 2022. Lycamobile's answer and counterclaim alleged that usage information had been inaccurate for approximately 16 months, that it notified T-Mobile of CDR inaccuracies in July 2022, and that it lacked sufficient detail to audit increased charges. It also challenged the application of disputed sums against its security deposit. Those assertions are also allegations, not findings.

The dispute exposes four distinct control questions: **completeness**, whether all relevant subscriber identities entered the processing chain; **reproducibility**, whether the wholesale customer could reproduce the charge from source records, definitions and rating rules; **responsibility**, who owned identity allocation, usage capture, mediation, invoice calculation and explanation; and **dispute liquidity**, how disputed and undisputed amounts were treated under payment commitments, deposits and dispute windows.

A robust evidence chain must connect identity assignment and provisioning, source measurement, record generation, mediation inclusion, rating, invoice aggregation, minimum commitments, payment, deposit movement, dispute notices, corrections and closure. CDR availability alone does not establish completeness or invoice auditability.

A secondary docket index reports a settlement notice on 11 September 2024 and dismissal with prejudice on 19 September 2024. The official signed dismissal order and settlement terms were not obtained. No settlement amount, credit, admission, adjustment or continuation of the commercial relationship is inferred.

### Comparative case: cloud software input pricing

Reuters reports that the UK Competition Appeal Tribunal certified a collective claim concerning allegations that Microsoft charged higher wholesale Windows Server licensing prices when used on rival cloud platforms than on Azure. Microsoft disputes the allegations. Certification was an early procedural step, not a finding of infringement or loss.

This is not a telecom billing precedent. Its structural relevance is that a provider may depend on software, compute, cloud or data inputs supplied by an organisation that also competes downstream. Such dependencies can affect portability, customer total cost and the economics of competing providers. A proposed ecosystem moat is fragile if a critical input is controlled by a party able to change its commercial terms.

### Public procurement evidence

**Crown Commercial Service Mobile Voice and Data Services 2.** The September 2026 framework separates mobile catalogue and optional services, mobile solutions, and telecoms audit/advisory services. Multiple operators, resellers and specialist suppliers were appointed; evaluation weightings vary by lot; and call-offs may be made with or without further competition. Published framework values are £1.1bn, £300m and £100m excluding VAT. These are framework values, not actual spend or guaranteed supplier revenue.

**Essex County Council Managed Network Services.** The public contract record describes a unified managed service across approximately 175 sites and around 9,000 users, replacing Wi-Fi, LAN and WAN components. The scope includes proactive support, reporting, flexible commercial arrangements, cost and carbon insight, cloud use and continuity. The reported award to MLL Telecom is £24.208m excluding VAT for a seven-year term. Detailed unit prices, subcontracts, service-credit calculations and achieved savings are not disclosed.

### Cross-case implications

- Identity and usage evidence are commercially coupled: a configuration defect upstream of mediation can change the completeness of wholesale charges.
- Data access is not equivalent to auditability: counterparties need lineage, definitions and reproducible calculations.
- Dispute resolution is part of the service lifecycle: payment, deposits, corrections and closure must remain linked to evidence and contract versions.
- Prime-provider accountability does not remove supplier dependency.
- Framework ceilings and award values do not reveal actual spend, cost-to-serve, margin or achieved outcomes.
- Software and cloud input dependency is a strategic factor in composed services and portability.

New documentary cases CASE-007–010, evidence EVD-056–061 and research questions NGBOSS-RQ-021–023 are recorded in the corresponding registers. Scenario SCN-008 is upgraded from not tested to partially supports based on the public pleadings, while retaining the limitations above. SCN-016 tests managed-service contract, site and supplier changes.

### Next documentary priorities

1. Obtain official court disposition documents if publicly accessible without contacting the parties; otherwise retain settlement status as secondary-source only.
2. Search public procurement notices and schedules for call-off pricing, service credits, subcontractor responsibilities and change-control mechanisms.
3. Find cases disclosing actual performance, savings, carbon outcomes or contract adjustments, not only buyer objectives.
4. Compare telecom wholesale usage disputes with cloud metering, software licensing and API consumption while preserving differences in contract and measurement models.
5. Reconstruct one procurement from pipeline notice through tender, award, signed contract, changes and performance reporting.

No interview, recruitment, referral or organisational outreach is part of this tranche.

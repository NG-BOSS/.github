# Public evidence and industry-needs research method

**Status:** Programme research method  
**Baseline date:** 11 December 2026  
**Applies to:** Shared Stage 1 research and subsequent NG-BSS / NG-OSS domain research

## 1. Purpose

Build a durable, traceable research corpus from publicly available evidence about technological change, telecommunications operating environments, and the needs, challenges, ambitions, obligations and outcomes expressed or demonstrated by organisations.

Publicly accessible documentary research is a primary research route. Organisational permission, interviews and private access are not prerequisites. The programme does not represent public statements as private validation or imply that an organisation has endorsed NG-BOSS.

## 2. Public source coverage

Research may use, among other material:

- Corporate annual reports, statutory filings, investor presentations, earnings calls and strategy disclosures.
- Regulatory filings, consultation responses, enforcement decisions, licence conditions and official guidance.
- Court judgments, pleadings, competition proceedings and published dispute records.
- Public procurement notices, tenders, requests for information and supplier specifications.
- Public incident reports, outage disclosures, security advisories and post-incident reviews.
- Standards, technical specifications, research papers, patents and government publications.
- Industry surveys, analyst research, market reports and association publications.
- Product documentation, public deployment descriptions, case studies and supplier announcements.

The source register is the canonical index. Do not create a duplicate public-disclosure register when a source can be represented in the existing source register.

## 3. Separate the source, claim and interpretation

Every material finding must preserve three distinct layers:

1. **Source:** the identifiable public document, publication, filing, dataset or event record.
2. **Evidence claim:** the bounded statement that the source directly supports, including its date, scope and attribution.
3. **Research interpretation:** the explanation of what the claim may mean for telecommunications operating models and future systems.

A source may support several evidence claims. An evidence claim may cite several sources. Do not cite a whole report as if every statement in it were equally supported.

Each source receives an SRC identifier. Each atomic evidence claim receives an EVD identifier. Research dossiers and requirement records cite those identifiers directly. A claim without a source reference is a hypothesis, not sourced evidence.

## 4. Source and claim discipline

For every source, record the title, publisher, URL, publication date, access date, source type, perspective and limitations. Where relevant, also record jurisdiction, event date, effective date, version, organisation and whether the document has been superseded or withdrawn.

For every evidence claim, record the observation separately from interpretation. Preserve:
- The organisation or population making the statement.
- Whether the statement is a declared ambition, reported expectation, formal requirement, legal allegation, adjudicated finding, measured result or researcher inference.
- The date and period to which the claim applies.
- The relevant geography, market, customer segment or operational context.
- The denominator and methodology for quantitative claims.
- Source sponsorship, selection bias, conflicts of interest and access limitations.
- Corroborating, qualifying and contradictory evidence.

Use exact passages, page numbers, paragraph numbers, filing sections or stable URLs in the research working record where available. Public repository summaries should be concise and attributable. Do not reproduce substantial copyrighted source material.

## 5. Legal, regulatory and corporate evidence

Treat legal materials according to their procedural status:
- A judgment supports what the court decided and the facts it expressly found.
- A pleading supports that a party made an allegation or assertion, not that the allegation is true.
- A settlement or dismissal does not establish liability, admission or settlement terms unless the public record expressly says so.
- A regulatory consultation response establishes the respondent's stated position, not the regulator's conclusion.
- An enforcement decision supports the regulator's findings within the decision's scope and appeal status.
- A statutory filing supports what the reporting entity disclosed under the relevant reporting regime; it does not independently verify every forward-looking statement.

Corporate strategy and investor statements are evidence of declared priorities and expectations. They are not, without further evidence, proof of delivered capability, customer demand or realised performance.

## 6. Evidence quality and corroboration

Assess evidence quality independently from importance. Consider:
- Authority and proximity to the event or claim.
- Primary versus secondary source status.
- Specificity, completeness and reproducibility.
- Recency and continuing applicability.
- Independence from other cited sources.
- Methodological transparency and sample quality.
- Commercial, institutional or advocacy perspective.
- Availability of counter-evidence.

Multiple publications repeating one press release are not independent corroboration. Record source lineage where material. Retain contradictions; do not average incompatible claims or silently choose the preferred account.

## 7. Temporal baseline

Maintain separate dates for:
- Source publication and retrieval.
- Underlying event or observation.
- Legal or contractual effective date, where applicable.
- First observation of the need or requirement in the corpus.
- Requirement applicability start and end, where known.
- Most recent revalidation.
- Baseline assessment date.

A date of publication is not automatically the date a requirement became applicable. A source can be current while describing a historical event. Preserve both dates.

## 8. Requirement lifecycle and assessment

Do not overload the requirement lifecycle status. The existing lifecycle (proposed, under_research, reviewed, accepted, rejected, superseded) describes the maturity of the requirement as a programme artefact.

Separately assess:
- **Currency:** emerging, current, historical, unknown, not applicable.
- **Satisfaction:** not assessed, unmet, partially met, met, contested, not applicable.
- **Future significance:** increasing, stable, transforming, declining, uncertain.
- **Confidence:** low, medium, high, to be assessed.

An industry statement can establish that a need was expressed. It does not establish that the need remains current or that systems fail to meet it. An unmet or satisfied assessment requires evidence about the relevant system, organisation, scope and time period. In the absence of that evidence, use not_assessed.

Every assessment has an as_of_date, rationale, evidence references and scope limitations. Preserve material changes in the append-only requirement history. Do not overwrite historical baselines.

## 9. Research-to-requirements chain

Use the following chain:

public or technical source → evidence claim → expressed need or change driver → operating implication → scenario → capability and responsibility hypothesis → candidate requirement → dated assessment

A technology trend alone does not justify a normative requirement. An expressed organisational need does not automatically define the software solution. Compare alternative explanations and possible non-software responses before accepting a requirement.

## 10. Research boundaries

- Public research may be conducted without organisational permission, subject to applicable law and source terms.
- Do not attempt to obtain restricted, confidential or personal information through inference or circumvention.
- Do not place personal data, credentials, customer identifiers, private network topology, vulnerabilities or non-public operational records in public repositories.
- Do not imply that a public case study is representative of the market.
- Do not infer an organisation's internal system state from a stated ambition or public product announcement.
- Keep BSS and OSS implications distinct where useful, while preserving cross-domain dependencies.
- Existing architectures and industry frameworks are comparative material, not predetermined conceptual foundations.

## 11. Review and maintenance

Revalidate time-sensitive sources and requirements on a defined research cadence, and sooner when a material event occurs. Record the new assessment as a history event. Mark sources as superseded or withdrawn without deleting the original record. Maintain dated snapshots so that the programme can explain what was known, believed and required at earlier points in time.

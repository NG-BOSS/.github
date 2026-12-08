# Stakeholder evidence collection protocol

**Status:** Proposed research protocol  
**Applies to:** Stage 1, WP-1A to WP-1F  
**Purpose:** Produce comparable, traceable evidence about how telecommunications services and ecosystems are bought, designed, commercialised, delivered, operated, governed and changed.

## 1. Research objectives

The protocol converts the Stage 1 research agenda into a disciplined primary-research process. It is intended to:

- Test stakeholder ambition hypotheses against observed decisions, constraints and outcomes.
- Reconstruct actual operating journeys across organisational and technical boundaries.
- Identify who holds decision rights, contractual obligations, operational control, information and liability.
- Understand where value is created, transferred, retained or lost across providers.
- Surface exceptions, workarounds, disputes, failure modes and recovery practices.
- Distinguish current practice from funded change, controlled pilots, aspirations and longer-horizon possibilities.

The research is exploratory. It must not be used to imply market-wide prevalence from a small or convenience sample.

## 2. Evidence classes

Every material statement must be classified as one of the following:

| Class | Meaning | Minimum record |
|---|---|---|
| Direct observation | Researcher observed a workflow, system, decision or operational event | Date, context, observer, scope and limitations |
| Stakeholder account | A participant described an experience, decision, practice or expectation | Role, organisation type, context, account type and consent basis |
| Documentary evidence | Contract, service description, process, policy, architecture, KPI or operating artefact | Document owner, date/version, scope and access restrictions |
| Operational measurement | Measured performance, cost, usage, incident or outcome data | Metric definition, period, denominator, collection method and provenance |
| Case study | Reconstructed event or deployment using multiple sources | Timeline, actors, source triangulation and unresolved gaps |
| Secondary source | Published research, standards, regulation, market analysis or vendor material | Source register reference, date, perspective and limitations |
| Researcher interpretation | Analytical explanation derived from evidence | Supporting evidence refs and alternative explanations |
| Hypothesis | Proposition requiring further testing | Test method, disconfirming evidence and confidence |

A stakeholder statement is evidence that the participant holds or reports a view. It is not, by itself, proof that the described practice is widespread or that the claimed outcome is achieved.

## 3. Maturity of claims

Record the maturity of each claimed practice separately from evidence class:

1. **Aspiration:** desired future state or strategic statement.
2. **Planned:** approved or funded initiative with an identifiable owner and intended timeframe.
3. **Piloted:** trial or limited deployment with defined scope.
4. **Deployed:** used in a live operating environment.
5. **Measured:** outcomes assessed against explicit metrics and a stated baseline.
6. **Repeatable:** demonstrated across multiple contexts or periods with an understood operating model.

Do not infer a later maturity state from a press release, roadmap, proof of concept or interview statement.

## 4. Sampling strategy

Use purposive, maximum-variation sampling rather than a convenience-only sample. Seek variation across:

- Mobile, fixed, converged, wholesale, neutral-host and satellite operators.
- National, regional, challenger, incumbent and specialist providers.
- Infrastructure owners, operators, managed-service providers, aggregators and resellers.
- Enterprise sizes, sectors, geographic footprints and procurement models.
- Centralised, federated, sovereign, hybrid and multi-cloud/edge environments.
- Commercial, service, network, infrastructure, security, finance, risk and customer-operation roles.
- Human-led, AI-assisted and agent-executed work.

The sampling framework is recorded in [sampling-framework.yaml](sampling-framework.yaml). It is a coverage guide, not a statistically representative quota.

## 5. Interview and case reconstruction method

For each interview or case:

1. Establish participant role, decision scope and relevant organisational context.
2. Ask for a recent, specific event rather than a generic description of the ideal process.
3. Reconstruct the sequence from trigger to outcome, including hand-offs and waiting states.
4. Identify each actor, their objective, information, authority, obligations and constraints.
5. Ask what happened when the normal path failed or information was incomplete.
6. Identify systems, interfaces, records, approvals and manual workarounds only after understanding the work.
7. Ask for documentary or measured corroboration where appropriate and permitted.
8. Record contradictions and uncertainty without resolving them through assumption.
9. Ask what would falsify the participant's interpretation or reveal a different cause.
10. Confirm what may be attributed, quoted, anonymised or retained.

Use the [interview guides](interview-guides.md) as prompts, not rigid questionnaires. Follow the participant's actual experience and avoid leading them toward a preselected NG-BSS or NG-OSS interpretation.

## 6. Operating journey coverage

Where relevant, reconstruct the full lifecycle:

- Discover need, capability or provider.
- Qualify feasibility, eligibility, constraints and risk.
- Design and compose the service or solution.
- Price, propose, negotiate and contract.
- Onboard parties, data, policies and access.
- Allocate, configure, activate and verify.
- Monitor service, usage, quality, cost and commitments.
- Change, optimise, scale, relocate or recompose.
- Detect, diagnose, coordinate and resolve incidents.
- Measure, bill, charge, reconcile and settle.
- Dispute, remedy, compensate and learn.
- Renew, transfer, substitute providers or exit.

Do not assume every journey has one owner or follows this sequence. Capture loops, parallel work, conditional paths and responsibilities that cross organisational boundaries.

## 7. Evidence record and traceability

Each captured evidence item should record, at minimum:

- Unique evidence ID and collection date.
- Evidence class and claim maturity.
- Participant role or source identity, using an approved anonymisation approach.
- Organisation type, market/geography and relevant operating context.
- The specific claim or observed event, separated from researcher interpretation.
- Supporting artefact or measurement reference where available.
- Confidence, scope and limitations.
- Related work package, research question, tension and scenario IDs.
- Contradictory or corroborating evidence references.
- Consent, attribution and handling restrictions.

Never place confidential customer, employee, network-security or commercially sensitive material in public repository records. Store only approved, sanitised summaries and controlled references. Obtain appropriate consent and follow applicable privacy, research ethics and organisational policies.

## 8. Analysis and quality controls

- Maintain an evidence ledger and preserve provenance.
- Separate participant quotations from researcher paraphrase.
- Seek disconfirming cases and minority perspectives.
- Triangulate high-impact claims across independent source types.
- Distinguish correlation, participant attribution and demonstrated causation.
- Record the denominator and measurement period for quantitative claims.
- Identify selection bias, recall bias, sponsorship and conflicts of interest.
- Keep contradictory accounts visible until their context explains the difference.
- Do not convert a single interview into a market-wide conclusion.
- Do not turn an observed workflow into a software requirement without testing the underlying need and alternatives.

## 9. Research outputs and exit criteria

The tranche is ready for synthesis when it has:

- A documented sample and coverage-gap assessment.
- Interview/case records with consent and provenance controls.
- Reconstructed journeys for priority scenarios.
- Evidence-backed stakeholder jobs, constraints and decision rights.
- Contradictions and cross-cutting tensions with traceable evidence.
- Scenario revisions that distinguish observed facts from proposed branches.
- A prioritised list of unresolved questions for Stage 1 and Stage 2.

A target number of interviews is not a substitute for evidence quality. Report the actual sample, limitations and saturation rationale rather than claiming representativeness.

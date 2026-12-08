# Stage 1: Outside-in landscape and ambition research

**Status:** Initial secondary evidence baseline plus proposed stakeholder and scenario research tranche  
**Research cut-off:** 8 December 2026  
**Maturity:** Preliminary. This is not a validated industry consensus, approved target architecture, or normative requirements baseline.

## Purpose

Establish a traceable account of the external changes affecting telecommunications businesses, service ecosystems and operational environments. Identify stakeholder ambitions, constraints and unresolved questions before deriving future user experiences, capabilities, responsibilities or software requirements.

Stage 1 is deliberately outside-in. It does not take an existing BSS/OSS taxonomy, the NG-BOSS eight-system specification, TM Forum ODA, or another industry architecture as its conceptual starting point. Existing models may be examined later as comparative evidence.

## Research discipline

Each record distinguishes:

- **Evidence:** a sourced observation, documented policy, published research result or stakeholder statement.
- **Interpretation:** an explanation of why the evidence may matter.
- **Hypothesis:** a proposition that requires further investigation.
- **Implication:** a potential consequence for business, service, operational, information, interaction or control design.

Confidence is not importance. A high-impact issue may have low confidence. Conflicting evidence must be retained rather than averaged away. Vendor and industry-association research is useful but must be labelled with its provenance and potential perspective.

## Research assets

| Asset | Purpose |
|---|---|
| [Source register](source-register.yaml) | Provenance, dates, source type, perspective and limitations |
| [Evidence register](evidence-register.yaml) | Atomic evidence statements with interpretation and implications |
| [Change-driver assessment](change-driver-assessment.yaml) | Cross-domain assessment of external forces and uncertainties |
| [Stakeholder ambitions](stakeholder-ambitions.yaml) | Initial ambition and tension hypotheses by stakeholder group |
| [Research questions](research-questions.yaml) | Questions to direct interviews, desk research and scenario work |
| [Research agenda](research-agenda.yaml) | Six prioritised Stage 1 work packages |
| [Source expansion](source-expansion.yaml) and [evidence expansion](evidence-expansion.yaml) | Additional research sources and evidence records |
| [Cross-cutting tensions](cross-cutting-tensions.yaml) | Unresolved tensions to test, not design decisions |
| [Stakeholder evidence protocol](stakeholder-evidence-protocol.md) | Evidence classes, claim maturity, sampling, collection and quality controls |
| [Interview guides](interview-guides.md) | Semi-structured prompts for WP-1A to WP-1F |
| [Sampling framework](sampling-framework.yaml) | Maximum-variation coverage across stakeholder and operating contexts |
| [Operating scenario catalogue](operating-scenarios.yaml) | Eight proposed cross-ecosystem operating scenarios |
| [Operating scenario schema](../../schemas/operating-scenario-catalog.schema.json) | Machine validation for the detailed scenario catalogue |

## Initial synthesis

The first evidence pass indicates several important shifts:

1. **Connectivity is becoming more heterogeneous.** Terrestrial mobile and fixed networks increasingly need to coexist with satellite and other non-terrestrial access, while 6G work explicitly includes ubiquitous connectivity, AI-native communication and integrated sensing.
2. **Network capabilities are becoming potential commercial inputs.** Network APIs and aggregator routes to market create a need to understand capability discovery, eligibility, entitlement, quality, consumption, charging and multi-party settlement as an end-to-end commercial-operational problem.
3. **The service environment is distributed across providers.** Cloud, edge, network and specialist infrastructure may be supplied by different organisations. Portability, interoperability and switching are increasingly material commercial and regulatory concerns.
4. **AI is moving from assistance toward operational participation.** Operator surveys show substantial AIOps evaluation and transformation activity, while the wider governance environment makes accountability, transparency and risk management material design concerns. Evidence of pilots or evaluation must not be misrepresented as proof of safe autonomy at scale.
5. **Resilience, energy and sustainability are operating constraints.** They affect service commitments, resource decisions, cost structures and operational trade-offs rather than being isolated technical metrics.
6. **Regulation is an operating-model input.** Data portability, cloud switching, AI governance, privacy, cybersecurity and sector-specific obligations may shape information access, provider relationships and delegated decision-making.

These are preliminary interpretations of the cited evidence, not settled requirements.

## Stakeholder research and scenario tranche

The next tranche moves from secondary-source synthesis to primary stakeholder evidence and case-based operating research.

### Evidence collection

The protocol distinguishes direct observation, stakeholder account, documentary evidence, operational measurement, case study, secondary source, interpretation and hypothesis. It separately classifies the maturity of a claimed practice as aspiration, planned, piloted, deployed, measured or repeatable.

Research should reconstruct specific recent events and journeys, not rely only on generic descriptions of desired futures. It should cover commercial and operational lifecycles, decision rights, contractual commitments, information access, provider hand-offs, exceptions, disputes and recovery. Sample selection should maximise variation across operator types, enterprise contexts, geographies, infrastructure ownership and operating models. It is not a statistical quota.

### Initial operating scenarios

The catalogue defines eight proposed scenarios:

1. Enterprise service composition across independent providers.
2. Service recomposition when capacity becomes constrained.
3. Continuity across terrestrial and non-terrestrial access.
4. An authorised agent discovering and invoking a network capability.
5. Cross-provider degradation and incident coordination.
6. Provider substitution while preserving service accountability.
7. Disputed usage and multi-party settlement.
8. Containment and recovery after a failed agentic operational action.

Each scenario records context, trigger, actors, objectives, normal flow, exception paths, decision points, information needs, authority questions, outcome measures, evidence links and validation needs. The scenarios are research constructs, not claims of universal current practice or approved target-state designs.

### Synthesis rules

- Preserve the distinction between what is observed, reported, inferred and proposed.
- Link stakeholder evidence to research questions, tensions and scenarios.
- Seek disconfirming cases and retain contradictions.
- Do not infer market-wide prevalence from a small sample.
- Do not turn scenarios directly into software requirements or architecture.
- Interpret shared findings separately for NG-BSS and NG-OSS only after the operating need and responsibility context are understood.

## Research sequence

1. Complete the stakeholder evidence collection and scenario validation tranche.
2. Expand and diversify evidence, especially primary operator, enterprise customer, developer, infrastructure-provider and regulator material.
3. Identify contradictions and structural tensions, not only trends.
4. Separate near-term realities (0–3 years), medium-term transitions (3–7 years) and longer-horizon possibilities (7–12+ years).
5. Produce reviewed findings with explicit confidence and traceability before Stage 2 experience design.

## Interpretation guardrails

- A 6G usage scenario is not evidence that a commercial 6G service will be widely deployed on a particular date.
- A network API launch or deployment count is not proof of sustainable developer demand or operator revenue.
- An AIOps survey response is not proof of production autonomy or positive operational outcomes.
- Regulatory obligations must be assessed for jurisdiction, scope, applicability and effective date.
- Do not assume one organisation owns the customer relationship, network, service, data, control plane or operational accountability.
- Do not treat human and AI participation as interchangeable. Authority, accountability, identity and recourse need explicit treatment.
- Do not derive the future software boundary from current product packaging or organisational silos.

## Review status

The secondary evidence baseline and proposed stakeholder/scenario research instruments are available for review. Stakeholder ambitions and operating scenarios remain hypotheses until supported by direct evidence. No capability model, target architecture or normative requirement is approved by this research package.

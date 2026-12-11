# NG-BOSS research corpus model

## Purpose

The research corpus is the shared, evidence-backed knowledge base from which NG-BSS and NG-OSS research, capability hypotheses and requirements are derived. It combines external technology and environmental developments with publicly expressed industry needs, challenges, obligations and observed outcomes.

## Canonical record chain

Source → Evidence claim → Industry need / change driver → Implication → Scenario → Capability / responsibility hypothesis → Requirement → Temporal assessment

The chain is traceable but not strictly linear. One source can support multiple claims; one claim can corroborate or contradict others; one need can influence several scenarios and requirements; requirements can depend on several domains.

## Canonical assets

| Record | Existing or new location | Responsibility |
|---|---|---|
| Source | research/stage-1/source-register.yaml, source-expansion.yaml | Public and technical source provenance |
| Evidence claim | research/stage-1/evidence-register.yaml, evidence-expansion.yaml | Atomic observations, interpretation and limitations |
| Industry need | research/stage-1/industry-needs-register.yaml | Publicly expressed needs, expectations, ambitions and challenges |
| Change driver | research/change-drivers.yaml, Stage 1 assessment | External technology and environmental change |
| Scenario | research/stage-1/operating-scenarios.yaml | Future operating situations and tests |
| Requirement | requirements/requirement-baseline.yaml and domain repositories | Candidate and approved requirement records |
| Requirement history | requirements/requirement-history.yaml | Append-only temporal assessment history |

The existing source and evidence registers remain canonical. Do not duplicate sources in a separate disclosure index or create parallel evidence identifiers.

## Evidence identity and citation

- SRC identifies a source.
- EVD identifies a bounded evidence claim.
- NGBOSS-NEED identifies an expressed or documented industry need.
- NGBOSS-REQ identifies a requirement.

Dossiers, scenarios and requirements must cite the evidence identifiers that support material claims. The evidence record links back to its source identifiers. A reader must be able to traverse in both directions.

## Evidence and interpretation

Keep source facts, attributed claims, researcher interpretations and hypotheses distinguishable. Record contradictions and source lineage. Repeated reports of the same underlying announcement do not count as independent corroboration.

## Temporal integrity

The corpus preserves publication, event, effective, observation, first-seen, applicability and revalidation dates as separate concepts. Requirements have an artefact lifecycle and a separate substantive assessment of currency, satisfaction, future significance and confidence.

The baseline is a dated snapshot, not a mutable statement of timeless truth. Changes are recorded in requirement history. Historical evidence remains available when a source or requirement becomes obsolete.

## Research ownership

The shared foundation defines identifiers, schemas, evidence rules and cross-domain conventions. NG-BSS and NG-OSS own their domain-specific dossiers, findings and requirement elaboration. The integrated specification consumes reviewed requirements and scenarios but does not predetermine research conclusions.

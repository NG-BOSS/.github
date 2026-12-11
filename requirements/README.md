# Requirements foundation

Requirements are derived from public evidence, expressed industry needs, change drivers, scenarios, outcomes and capability/responsibility analysis. A technology trend or public statement alone is not sufficient to define the software solution.

Each requirement has a stable identifier, owning domain, type, lifecycle status, testable statement, rationale and traceability links. Acceptance criteria and verification methods are added as the requirement matures.

## Separate lifecycle from substantive assessment

The requirement lifecycle describes the maturity of the requirement as a programme artefact:

- proposed
- under_research
- reviewed
- accepted
- rejected
- superseded

The temporal assessment describes the need and its observed state at a particular date:

- Currency: emerging, current, historical, unknown or not applicable.
- Satisfaction: not assessed, unmet, partially met, met, contested or not applicable.
- Future significance: increasing, stable, transforming, declining or uncertain.
- Confidence: low, medium, high or to be assessed.

Do not infer that a requirement is unmet from a public ambition, strategy announcement, procurement notice or technology trend. Satisfaction assessments require evidence about the relevant system, organisation, context and period. Use not_assessed when that evidence is unavailable.

## Baseline and history

The [programme requirement baseline](requirement-baseline.yaml) demonstrates dated, evidence-linked candidate requirements. The [requirement history](requirement-history.yaml) records material changes without erasing previous assessments.

See the [public evidence method](../research/stage-1/public-evidence-method.md) and [research corpus model](../research/corpus-model.md) for source attribution, temporal rules and traceability.

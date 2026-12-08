# NG-BOSS Programme Foundation

This repository contains the shared programme definitions, research conventions, conceptual vocabulary, machine-readable schemas and governance assets used across the [NG-BOSS](https://github.com/NG-BOSS) organisation.

The public organisation overview is maintained in [profile/README.md](profile/README.md).

## Repository responsibilities

This repository owns shared programme-wide assets:

- Programme purpose, scope, principles, roadmap and repository register.
- Outside-in research method, change-driver taxonomy and common research prompts.
- Shared actor, experience, conceptual and relationship vocabulary.
- Common data contracts and schemas for research items, scenarios, capabilities, personas, jobs to be done and requirements.
- Requirement derivation and traceability conventions.
- Contribution, terminology and change-control guidance.
- Automated validation of structured assets and examples.

It is not the permanent home for all NG-BOSS research or domain requirements. Detailed commercial research belongs in [NG-BSS](https://github.com/NG-BOSS/NG-BSS); service, network and infrastructure operations research belongs in [NG-OSS](https://github.com/NG-BOSS/NG-OSS). Integrated scenarios, requirements and architectural specifications are consolidated in [NG-BOSS/specification](https://github.com/NG-BOSS/specification).

## Structure

| Path | Purpose |
|---|---|
| `programme/` | Programme definition, scope, principles, roadmap and repository responsibilities |
| `research/` | Research method, change drivers, stakeholder ambitions and research questions |
| `experience/` | Actor vocabulary and persona, job-to-be-done and scenario structures |
| `model/` | Shared concepts, relationships and provisional domain boundaries |
| `requirements/` | Requirement types, lifecycle and traceability |
| `schemas/` | JSON Schema contracts for machine-readable assets |
| `examples/` | Illustrative records used to demonstrate and validate the contracts |
| `governance/` | Terminology, contribution and change-control conventions |
| `.github/workflows/` | Automated validation workflow |
| `scripts/` | Local validation tooling |

## Important status convention

The initial taxonomies, research questions, stakeholder ambitions, examples and domain boundaries are starting hypotheses. They are not validated industry findings, approved requirements or a final architecture.

The foundation deliberately does not adopt a single industry reference architecture as its initial conceptual basis. Existing standards, frameworks and implementations remain available for evidence and later comparative assessment.

## Validation

Run locally:

```bash
python -m pip install pyyaml jsonschema
python scripts/validate_foundation.py
```

GitHub Actions runs the same validation on pull requests and pushes to `main`.

## Contribution

Use pull requests for changes to shared definitions and schemas. Update examples alongside schema changes, preserve stable identifiers, and explain the impact on NG-BSS, NG-OSS and the integrated specification. See [CONTRIBUTING.md](CONTRIBUTING.md).

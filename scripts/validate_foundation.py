from pathlib import Path
import json
import sys

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
errors = []


def load_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: YAML parse error: {exc}")
        return None


yaml_files = sorted(
    path for folder in ("programme", "research", "experience", "model", "requirements", "examples")
    for path in (ROOT / folder).rglob("*.yaml")
)
for path in yaml_files:
    load_yaml(path)

schemas = {}
for path in sorted((ROOT / "schemas").glob("*.schema.json")):
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        schemas[path.name] = schema
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON Schema: {exc}")

schema_examples = {
    "research-item.example.yaml": "research-item.schema.json",
    "scenario.example.yaml": "scenario.schema.json",
    "capability.example.yaml": "capability.schema.json",
    "requirement.example.yaml": "requirement.schema.json",
    "persona.example.yaml": "persona.schema.json",
    "job-to-be-done.example.yaml": "job-to-be-done.schema.json",
}
for example_name, schema_name in schema_examples.items():
    example_path = ROOT / "examples" / example_name
    schema = schemas.get(schema_name)
    if not example_path.exists() or schema is None:
        errors.append(f"Missing example or schema: {example_name} / {schema_name}")
        continue
    instance = load_yaml(example_path)
    if instance is not None:
        for error in Draft202012Validator(schema).iter_errors(instance):
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            errors.append(f"{example_name}:{location}: {error.message}")

validated_records = [
    ("research/stage-1/operating-scenarios.yaml", "operating-scenario-catalog.schema.json"),
    ("research/stage-1/industry-case-register.yaml", "industry-case-register.schema.json"),
    ("research/stage-1/primary-case-reconstruction/primary-cases/PCR-001-enterprise-service-accountability.yaml", "primary-case-reconstruction.schema.json"),
    ("research/stage-1/primary-case-reconstruction/primary-cases/PCR-002-provider-substitution.yaml", "primary-case-reconstruction.schema.json"),
    ("research/stage-1/primary-case-reconstruction/primary-cases/PCR-003-usage-settlement-dispute.yaml", "primary-case-reconstruction.schema.json"),
    ("research/stage-1/fieldwork-recruitment/fieldwork-register.yaml", "research-fieldwork-register.schema.json"),
    ("research/stage-1/fieldwork-recruitment/access-register.yaml", "research-case-access-register.schema.json"),
    ("research/stage-1/fieldwork-recruitment/access-route-verification.yaml", "research-access-route-verification.schema.json"),
    ("research/stage-1/fieldwork-recruitment/candidate-screening-assessment.yaml", "research-candidate-screening.schema.json"),
    ("research/stage-1/source-register.yaml", "source-register.schema.json"),
    ("research/stage-1/source-expansion.yaml", "source-register.schema.json"),
    ("research/stage-1/evidence-register.yaml", "evidence-register.schema.json"),
    ("research/stage-1/evidence-expansion.yaml", "evidence-register.schema.json"),
    ("research/stage-1/industry-needs-register.yaml", "industry-needs.schema.json"),
    ("requirements/requirement-baseline.yaml", "requirement-baseline.schema.json"),
    ("requirements/requirement-history.yaml", "requirement-history.schema.json"),
]
for relative_path, schema_name in validated_records:
    data_path = ROOT / relative_path
    schema = schemas.get(schema_name)
    if not data_path.exists() or schema is None:
        errors.append(f"Missing {relative_path} or schema {schema_name}.")
        continue
    instance = load_yaml(data_path)
    if instance is not None:
        for error in Draft202012Validator(schema).iter_errors(instance):
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            errors.append(f"{relative_path}:{location}: {error.message}")
        if relative_path == "requirements/requirement-baseline.yaml":
            requirement_schema = schemas.get("requirement.schema.json")
            if requirement_schema:
                for index, requirement in enumerate(instance.get("requirements", [])):
                    for error in Draft202012Validator(requirement_schema).iter_errors(requirement):
                        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
                        errors.append(f"{relative_path}:requirements[{index}].{location}: {error.message}")


def records(path, key):
    data = load_yaml(ROOT / path)
    return data.get(key, []) if isinstance(data, dict) else []


source_records = (
    records("research/stage-1/source-register.yaml", "sources")
    + records("research/stage-1/source-expansion.yaml", "sources")
)
evidence_records = (
    records("research/stage-1/evidence-register.yaml", "evidence")
    + records("research/stage-1/evidence-expansion.yaml", "evidence")
)
source_ids = {item.get("id") for item in source_records}
evidence_ids = {item.get("id") for item in evidence_records}
need_records = records("research/stage-1/industry-needs-register.yaml", "needs")
baseline_records = records("requirements/requirement-baseline.yaml", "requirements")
history_records = records("requirements/requirement-history.yaml", "history")
requirement_ids = {item.get("id") for item in baseline_records}


def check_unique(items, label):
    seen = set()
    for item in items:
        identifier = item.get("id")
        if identifier in seen:
            errors.append(f"Duplicate {label} identifier: {identifier}")
        seen.add(identifier)


check_unique(source_records, "source")
check_unique(evidence_records, "evidence")
check_unique(need_records, "industry need")
check_unique(baseline_records, "requirement")

for source in source_records:
    for evidence_ref in source.get("supports", []):
        if evidence_ref not in evidence_ids:
            errors.append(f"{source.get('id')} supports unknown evidence {evidence_ref}")
for evidence in evidence_records:
    for source_ref in evidence.get("source_refs", []):
        if source_ref not in source_ids:
            errors.append(f"{evidence.get('id')} references unknown source {source_ref}")
    for relation in ("corroborates", "contradicts"):
        for evidence_ref in evidence.get(relation, []):
            if evidence_ref not in evidence_ids:
                errors.append(f"{evidence.get('id')} {relation} unknown evidence {evidence_ref}")
for need in need_records:
    for source_ref in need.get("source_refs", []):
        if source_ref not in source_ids:
            errors.append(f"{need.get('id')} references unknown source {source_ref}")
    for evidence_ref in need.get("evidence_refs", []):
        if evidence_ref not in evidence_ids:
            errors.append(f"{need.get('id')} references unknown evidence {evidence_ref}")
for requirement in baseline_records:
    refs = set(requirement.get("derived_from", {}).get("evidence", []))
    refs.update(requirement.get("assessment", {}).get("evidence_refs", []))
    for evidence_ref in refs:
        if evidence_ref not in evidence_ids:
            errors.append(f"{requirement.get('id')} references unknown evidence {evidence_ref}")
for event in history_records:
    if event.get("requirement_ref") not in requirement_ids:
        errors.append(f"{event.get('event_id')} references unknown requirement {event.get('requirement_ref')}")
    for evidence_ref in event.get("evidence_refs", []):
        if evidence_ref not in evidence_ids:
            errors.append(f"{event.get('event_id')} references unknown evidence {evidence_ref}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print(
    f"Validated {len(yaml_files)} YAML files, {len(schemas)} JSON Schemas, "
    f"{len(schema_examples)} examples, Stage 1 scenarios, case and fieldwork records, "
    f"{len(source_records)} sources, {len(evidence_records)} evidence claims, "
    f"{len(need_records)} industry needs, {len(baseline_records)} baseline requirements "
    "and their cross-references."
)

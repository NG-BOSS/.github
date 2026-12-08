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

if errors:
    print("\n".join(errors))
    sys.exit(1)

print(
    f"Validated {len(yaml_files)} YAML files, {len(schemas)} JSON Schemas, "
    f"{len(schema_examples)} examples, Stage 1 scenarios, case registers, "
    "fieldwork register and case access register."
)

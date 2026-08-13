from __future__ import annotations

import uuid
from typing import Any

SCHEMA_VERSION = "1.0.0"


def op_model_core(data):
    features = data.get("features", {})
    weights = data.get("weights", {})
    score = sum(float(features.get(k, 0)) * float(v) for k, v in weights.items())
    return {"score": score, "feature_count": len(features)}
def op_assurance_core(data):
    checks = data.get("checks", [])
    failed = [c.get("name") for c in checks if not c.get("passed", False)]
    return {"passed": not failed, "failed": failed, "checks": len(checks)}


OPERATIONS = {
    "model-core": op_model_core,
    "assurance-core": op_assurance_core
}


def dispatch(envelope: dict[str, Any]) -> dict[str, Any]:
    module = envelope.get("module")
    if module not in OPERATIONS:
        raise ValueError(f"unknown module: {module}")
    run_id = str(envelope.get("run_id") or uuid.uuid4())
    output = OPERATIONS[module](envelope.get("input") or {})
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "module": module,
        "output": output,
        "lineage": {"run_id": run_id, "module": module},
    }

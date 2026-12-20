#!/usr/bin/env python3
"""Validate an image-generation plan using only the Python standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

TASKS = {"text-to-image", "image-to-image", "inpaint", "outpaint", "variation", "upscale", "restore", "composite"}
MODES = {"local", "hosted", "hybrid", "plan-only"}
FORMATS = {"png", "jpeg", "webp", "tiff"}
INPUT_TYPES = {"image", "mask", "depth", "edge", "pose", "segmentation", "identity", "style", "product"}
CONTROL_TYPES = {"mask", "depth", "edge", "pose", "segmentation", "reference", "identity", "lighting", "lora"}


def require(condition, message, errors):
    if not condition:
        errors.append(message)


def validate(plan):
    errors = []
    require(isinstance(plan, dict), "plan must be a JSON object", errors)
    if not isinstance(plan, dict):
        return errors
    required = {"schema_version", "task", "brief", "output", "rights", "route", "prompt", "inputs", "controls", "evaluation", "provenance"}
    missing = sorted(required - set(plan))
    require(not missing, "missing fields: " + ", ".join(missing), errors)
    if missing:
        return errors

    require(plan["schema_version"] == "1.0", "schema_version must be 1.0", errors)
    require(plan["task"] in TASKS, "unsupported task", errors)
    require(isinstance(plan["brief"], str) and bool(plan["brief"].strip()), "brief must be non-empty", errors)

    output = plan["output"]
    require(isinstance(output, dict), "output must be an object", errors)
    if isinstance(output, dict):
        require(isinstance(output.get("width"), int) and output["width"] > 0, "output.width must be a positive integer", errors)
        require(isinstance(output.get("height"), int) and output["height"] > 0, "output.height must be a positive integer", errors)
        require(output.get("format") in FORMATS, "unsupported output.format", errors)
        require(isinstance(output.get("quantity"), int) and 1 <= output["quantity"] <= 100, "output.quantity must be 1..100", errors)

    rights = plan["rights"]
    require(isinstance(rights, dict), "rights must be an object", errors)
    if isinstance(rights, dict):
        require(rights.get("inputs_authorized") is True, "inputs_authorized must be true before execution", errors)
        require(isinstance(rights.get("identity_consent"), bool), "identity_consent must be boolean", errors)
        intended = rights.get("intended_use")
        require(isinstance(intended, str) and bool(intended.strip()), "rights.intended_use must be non-empty", errors)

    route = plan["route"]
    require(isinstance(route, dict), "route must be an object", errors)
    if isinstance(route, dict):
        require(route.get("mode") in MODES, "unsupported route.mode", errors)
        model = route.get("model")
        require(isinstance(model, str) and bool(model.strip()), "route.model must be non-empty", errors)

    prompt = plan["prompt"]
    require(isinstance(prompt, dict), "prompt must be an object", errors)
    if isinstance(prompt, dict):
        positive = prompt.get("positive")
        require(isinstance(positive, str) and bool(positive.strip()), "prompt.positive must be non-empty", errors)
        require(isinstance(prompt.get("locked_constraints"), list), "prompt.locked_constraints must be an array", errors)
        require(isinstance(prompt.get("allowed_changes"), list), "prompt.allowed_changes must be an array", errors)

    inputs = plan["inputs"]
    require(isinstance(inputs, list), "inputs must be an array", errors)
    input_ids = set()
    if isinstance(inputs, list):
        for index, item in enumerate(inputs):
            require(isinstance(item, dict), f"inputs[{index}] must be an object", errors)
            if not isinstance(item, dict):
                continue
            ident = item.get("id")
            require(isinstance(ident, str) and bool(ident), f"inputs[{index}].id must be non-empty", errors)
            require(ident not in input_ids, f"duplicate input id: {ident}", errors)
            input_ids.add(ident)
            require(item.get("type") in INPUT_TYPES, f"inputs[{index}].type unsupported", errors)
            path = item.get("path")
            require(isinstance(path, str) and bool(path), f"inputs[{index}].path must be non-empty", errors)

    controls = plan["controls"]
    require(isinstance(controls, list), "controls must be an array", errors)
    if isinstance(controls, list):
        for index, item in enumerate(controls):
            require(isinstance(item, dict), f"controls[{index}] must be an object", errors)
            if not isinstance(item, dict):
                continue
            require(item.get("type") in CONTROL_TYPES, f"controls[{index}].type unsupported", errors)
            require(item.get("source_id") in input_ids, f"controls[{index}].source_id is unknown", errors)
            strength = item.get("strength")
            numeric = isinstance(strength, (int, float)) and not isinstance(strength, bool)
            require(numeric and 0 <= strength <= 2, f"controls[{index}].strength must be 0..2", errors)

    evaluation = plan["evaluation"]
    require(isinstance(evaluation, dict), "evaluation must be an object", errors)
    if isinstance(evaluation, dict):
        require(isinstance(evaluation.get("hard_gates"), list) and bool(evaluation["hard_gates"]), "evaluation.hard_gates must be non-empty", errors)
        require(isinstance(evaluation.get("criteria"), list) and bool(evaluation["criteria"]), "evaluation.criteria must be non-empty", errors)

    provenance = plan["provenance"]
    require(isinstance(provenance, dict), "provenance must be an object", errors)
    if isinstance(provenance, dict):
        require(isinstance(provenance.get("disclosure_required"), bool), "provenance.disclosure_required must be boolean", errors)
        metadata = provenance.get("metadata_plan")
        require(isinstance(metadata, str) and bool(metadata.strip()), "provenance.metadata_plan must be non-empty", errors)
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("plan", type=Path)
    parser.add_argument("--digest", action="store_true", help="print SHA-256 of canonical JSON after validation")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid plan file: {exc}", file=sys.stderr)
        return 2
    errors = validate(plan)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Image generation plan is structurally valid.")
    if args.digest:
        canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        print(hashlib.sha256(canonical).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())

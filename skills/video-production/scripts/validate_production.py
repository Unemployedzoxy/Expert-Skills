#!/usr/bin/env python3
"""Validate a primary-picture plan; do not inspect or generate assets."""
import argparse
import json
import re
import sys
from pathlib import Path

def label(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()

def integer(value):
    return type(value) is int

def validate(plan):
    if not isinstance(plan, dict):
        return ["manifest must be an object"]
    errors = []
    fps = plan.get("fps")
    if not isinstance(fps, str) or not re.fullmatch(r"[1-9][0-9]*/[1-9][0-9]*", fps):
        errors.append("fps must be a positive rational string, e.g. 24/1")
    duration = plan.get("duration_frames")
    for key in ("width", "height", "duration_frames"):
        if not integer(plan.get(key)) or plan[key] <= 0:
            errors.append(f"{key} must be a positive integer")
    assets = plan.get("assets")
    shots = plan.get("shots")
    if not isinstance(assets, list) or not isinstance(shots, list) or not shots:
        return errors + ["assets and nonempty shots arrays required"]
    registry = {}
    for i, a in enumerate(assets):
        if not isinstance(a, dict) or not all(label(a.get(k)) for k in ("id", "revision", "reference", "provenance")):
            errors.append(f"asset {i}: missing identity/reference/provenance")
            continue
        key = a["id"], a["revision"]
        if key in registry:
            errors.append(f"duplicate asset {key}")
        status = a.get("status")
        if status not in ("approved", "draft", "rejected"):
            errors.append(f"{key}: invalid status")
        registry[key] = status
    expected = 0
    ids = set()
    for i, s in enumerate(shots):
        if not isinstance(s, dict) or not label(s.get("id")):
            errors.append(f"shot {i}: missing ID")
            continue
        tid = s["id"]
        if tid in ids:
            errors.append(f"{tid}: duplicate shot")
        ids.add(tid)
        start, end = s.get("start_frame"), s.get("end_frame")
        if not integer(start) or not integer(end) or start < 0 or end <= start:
            errors.append(f"{tid}: invalid interval")
        else:
            if start != expected:
                errors.append(f"{tid}: expected start {expected}, got {start}")
            expected = end
        if not label(s.get("action")):
            errors.append(f"{tid}: missing visible action")
        refs = s.get("asset_refs")
        if not isinstance(refs, list):
            errors.append(f"{tid}: asset_refs must be an array")
            continue
        for ref in refs:
            if not isinstance(ref, dict) or not all(label(ref.get(k)) for k in ("id", "revision")):
                errors.append(f"{tid}: invalid asset reference")
                continue
            key = ref["id"], ref["revision"]
            if registry.get(key) != "approved":
                errors.append(f"{tid}: absent or unapproved asset {key}")
    if expected != duration:
        errors.append(f"end frame {expected} differs from duration {duration}")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        errors = validate(json.loads(args.manifest.read_text(encoding="utf-8")))
    except (OSError, ValueError, UnicodeError) as exc:
        errors = [str(exc)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Manifest structure passed; asset rights/files, approvals and media behavior are not verified.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Structural validator for the Expert-Skills catalog; no third-party dependencies."""
from pathlib import Path
import re
import json
import sys

def validate(root):
    errors = []
    skills = sorted((root / "skills").iterdir())
    if not skills:
        errors.append("no skills found")
    for skill in skills:
        if not skill.is_dir():
            continue
        path = skill / "SKILL.md"
        if not path.is_file():
            errors.append(f"{skill.name}: missing SKILL.md")
            continue
        raw = path.read_bytes()
        try:
            content = raw.decode("utf-8")
        except UnicodeError:
            errors.append(f"{path}: invalid UTF-8")
            continue
        if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
            errors.append(f"{path}: BOM or non-LF line ending")
        m = re.match(r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n", content)
        if not m or m.group(1) != skill.name or len(skill.name)>64 or not 1<=len(m.group(2))<=1024:
            errors.append(f"{path}: invalid frontmatter")
        if len(content.splitlines())>500:
            errors.append(f"{path}: entry point too long")
        for required in ("guide.md","implementation.md","sources.md"):
            if not (skill/"references"/required).is_file():
                errors.append(f"{path}: missing {required}")
        for doc in skill.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)",doc.read_text(encoding="utf-8")):
                if re.match(r"^[a-zA-Z]+://", link) or link.startswith("#"):
                    continue
                dest=(doc.parent/link.split("#")[0]).resolve()
                if not dest.is_relative_to(skill.resolve()) or not dest.exists():
                    errors.append(f"{doc}: invalid local link {link}")
        for schema in skill.rglob("*.schema.json"):
            try:
                json.loads(schema.read_text(encoding="utf-8"))
            except ValueError:
                errors.append(f"{schema}: invalid JSON")
    return errors

if __name__ == "__main__":
    root=Path(__file__).resolve().parents[1]
    problems=validate(root)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    print("Catalog structure passed:", len(list((root/"skills").glob("*/SKILL.md"))), "skills")

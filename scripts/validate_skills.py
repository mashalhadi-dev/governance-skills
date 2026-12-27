#!/usr/bin/env python3
"""Validate every skill: frontmatter name/description, Steps, Output, Rules."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
skills = sorted((root / "skills").glob("*/SKILL.md"))
errors = []
if not skills:
    errors.append("no skills found")
for path in skills:
    text = path.read_text()
    if not text.startswith("---"):
        errors.append(f"{path.parent.name}: missing frontmatter")
        continue
    fm = text.split("---", 2)[1]
    for key in ("name:", "description:"):
        if key not in fm:
            errors.append(f"{path.parent.name}: frontmatter missing {key}")
    if f"name: {path.parent.name}" not in fm:
        errors.append(f"{path.parent.name}: name must match folder")
    for section in ("## Steps", "## Output", "## Rules"):
        if section not in text:
            errors.append(f"{path.parent.name}: missing {section}")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(skills)} skills, all frontmatter valid, all sections present")

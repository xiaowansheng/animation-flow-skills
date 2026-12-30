#!/usr/bin/env python3
"""Validate an Agent Skills directory against the standard SKILL.md contract.

Checks:
- YAML frontmatter with required name/description and only supported standard fields
- name rules: 1-64 chars, lowercase a-z/0-9/hyphens, no leading/trailing/consecutive hyphens,
  and matches the skill directory name
- description 1-1024 chars; compatibility <=500; metadata is string->string map
- relative Markdown links resolve inside the skill directory
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required to validate SKILL.md frontmatter", file=sys.stderr)
    sys.exit(2)

ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", re.S)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    if not skill_dir.exists() or not skill_dir.is_dir():
        return [f"skill directory not found: {skill_dir}"]
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"missing SKILL.md in {skill_dir}"]

    text = skill_md.read_text(encoding="utf-8")
    match = FM_RE.match(text)
    if not match:
        return [f"{skill_md}: missing YAML frontmatter delimited by ---"]

    raw_fm, body = match.group(1), match.group(2)
    try:
        fm = yaml.safe_load(raw_fm) or {}
    except yaml.YAMLError as exc:
        return [f"{skill_md}: invalid YAML frontmatter: {exc}"]
    if not isinstance(fm, dict):
        return [f"{skill_md}: frontmatter must be a mapping"]

    unknown = set(fm) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"unsupported frontmatter field(s): {sorted(unknown)}")

    name = fm.get("name")
    if not isinstance(name, str) or not name:
        errors.append("frontmatter 'name' is required and must be a string")
    else:
        if len(name) > 64:
            errors.append(f"name too long ({len(name)} > 64)")
        if not NAME_RE.match(name):
            errors.append(
                "name must use lowercase letters, digits and single hyphens, with no leading/trailing hyphen"
            )
        if name != skill_dir.name:
            errors.append(f"name '{name}' must match skill directory name '{skill_dir.name}'")

    description = fm.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("frontmatter 'description' is required and must be non-empty")
    elif len(description) > 1024:
        errors.append(f"description too long ({len(description)} > 1024)")

    if "license" in fm and not isinstance(fm["license"], str):
        errors.append("license must be a string")
    if "allowed-tools" in fm and not isinstance(fm["allowed-tools"], str):
        errors.append("allowed-tools must be a space-separated string")
    if "compatibility" in fm:
        compat = fm["compatibility"]
        if not isinstance(compat, str):
            errors.append("compatibility must be a string")
        elif len(compat) > 500:
            errors.append(f"compatibility too long ({len(compat)} > 500)")
    if "metadata" in fm:
        meta = fm["metadata"]
        if not isinstance(meta, dict):
            errors.append("metadata must be a mapping of string keys to string values")
        else:
            for key, value in meta.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    errors.append(f"metadata key/value must be strings: {key!r}={value!r}")

    if not body.strip():
        errors.append("SKILL.md body is empty")

    lines = body.splitlines()
    if len(lines) > 500:
        errors.append(f"SKILL.md body too long ({len(lines)} lines > 500 recommended limit)")

    root = skill_dir.resolve()
    for raw in LINK_RE.findall(body):
        target = raw.strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        path = (skill_md.parent / target).resolve()
        if not path.exists():
            errors.append(f"broken relative link: {raw}")
            continue
        if path != root and root not in path.parents:
            errors.append(f"relative link escapes skill directory: {raw}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", nargs="?", default=".", help="path to skill directory (default: current directory)")
    args = parser.parse_args()
    skill_dir = Path(args.skill_dir).expanduser().absolute()
    errors = validate(skill_dir)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    lines = (skill_dir / "SKILL.md").read_text(encoding="utf-8").splitlines()
    print(f"OK: {skill_dir.name} ({len(lines)} lines) — standard Agent Skill")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

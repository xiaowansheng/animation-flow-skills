"""Metadata and documentation checks for the Master Skill and 12 specialized skills."""
from __future__ import annotations

import json
import re

import pytest

from tests.helpers import (
    ALL_SKILLS,
    DESIGN_TEMPLATE_FILES,
    ERROR_CODES,
    MASTER_EXAMPLES,
    MASTER_REFERENCES,
    MASTER_SCHEMAS,
    MASTER_SKILL,
    MASTER_TEMPLATES,
    OUTPUT_OBJECTS,
    ROOT,
    SKILL_EXAMPLES,
    SKILL_PACKS,
    SKILL_SCHEMAS,
    SKILLS,
    STANDARD_SECTIONS,
    format_errors,
    load_json,
    markdown_links,
    parse_frontmatter,
    section_text,
    skill_dir,
    skill_md_path,
    validate_json,
)

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
KEBAB_RE = re.compile(r"^[a-z][a-z0-9-]*$")


def test_expected_skill_inventory():
    found = sorted(
        str(p.relative_to(ROOT / "skills")).replace("\\", "/")
        for p in (ROOT / "skills").rglob("SKILL.md")
    )
    expected = sorted(f"{SKILL_PACKS[s]}/{s}/SKILL.md" for s in ALL_SKILLS)
    assert found == expected, f"unexpected skill inventory: {found}"
    assert len(ALL_SKILLS) == 13
    assert len(SKILLS) == 12
    assert MASTER_SKILL in ALL_SKILLS
    for skill in SKILLS:
        assert skill_dir(skill).is_dir(), f"missing dir for {skill}"
        assert (skill_dir(skill) / "examples").is_dir(), f"missing examples dir for {skill}"
    assert skill_md_path(MASTER_SKILL).exists()


def test_master_required_files_exist():
    base = skill_dir(MASTER_SKILL)
    assert (base / "SKILL.md").exists()
    for rel in MASTER_REFERENCES:
        path = base / rel
        assert path.exists() and path.stat().st_size > 300, f"missing master reference {rel}"
    for rel in MASTER_TEMPLATES:
        assert (base / rel).exists(), f"missing master template {rel}"
    for rel in MASTER_EXAMPLES:
        path = base / rel
        assert path.exists() and path.stat().st_size > 300, f"missing master example {rel}"
        text = path.read_text(encoding="utf-8")
        assert text.lstrip().startswith("#")
        assert "```json" in text

    plan_tpl = load_json(base / "templates/production-plan.json")
    report_tpl = load_json(base / "templates/production-report.json")
    errors = validate_json(plan_tpl, "production-plan.schema.json")
    assert not errors, f"master production-plan template invalid:\n{format_errors(errors)}"
    errors = validate_json(report_tpl, "production-report.schema.json")
    assert not errors, f"master production-report template invalid:\n{format_errors(errors)}"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_frontmatter_fields(skill):
    fm, body = parse_frontmatter(skill_md_path(skill))
    required = {
        "name",
        "description",
        "version",
        "category",
        "tags",
        "inputs",
        "outputs",
        "dependencies",
    }
    assert required.issubset(fm.keys()), f"{skill} missing frontmatter keys: {required - set(fm)}"

    assert fm["name"] == skill
    assert KEBAB_RE.match(fm["name"]), f"invalid skill name: {fm['name']}"
    for banned in ("gpt", "midjourney", "sora", "runway", "dalle", "stable-diffusion"):
        assert banned not in fm["name"].lower()

    assert isinstance(fm["description"], str)
    assert len(fm["description"].strip()) >= 30
    assert SEMVER_RE.match(str(fm["version"]))
    assert fm["version"] == "1.0.0"

    assert fm["category"] == SKILL_PACKS[skill]
    assert fm["category"] in {
        "master",
        "creative",
        "storyboard",
        "character",
        "scene",
        "animation",
        "production",
    }

    assert isinstance(fm["tags"], list) and len(fm["tags"]) >= 2
    assert len(fm["tags"]) == len(set(fm["tags"]))
    assert all(isinstance(t, str) and t.strip() for t in fm["tags"])

    for key in ("inputs", "outputs", "dependencies"):
        assert isinstance(fm[key], list), f"{skill}: {key} must be a list"
        assert len(fm[key]) == len(set(fm[key])), f"{skill}: duplicate {key}"
        assert all(isinstance(v, str) and v.strip() for v in fm[key])
    assert fm["outputs"] == OUTPUT_OBJECTS[skill]
    for dep in fm["dependencies"]:
        assert dep in ALL_SKILLS, f"{skill}: unknown dependency {dep}"
        assert dep != skill, f"{skill}: self dependency"
    assert body.strip()


def test_all_skill_dependencies_form_dag():
    graph = {}
    for skill in ALL_SKILLS:
        fm, _ = parse_frontmatter(skill_md_path(skill))
        graph[skill] = fm["dependencies"]
    visiting = set()
    visited = set()

    def visit(node, trail):
        if node in visited:
            return
        assert node not in visiting, f"dependency cycle detected: {trail + [node]}"
        visiting.add(node)
        for dep in graph[node]:
            visit(dep, trail + [node])
        visiting.remove(node)
        visited.add(node)

    for skill in ALL_SKILLS:
        visit(skill, [])


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_standard_sections_in_order(skill):
    _, body = parse_frontmatter(skill_md_path(skill))
    headings = re.findall(r"^##\s+(.+?)\s*$", body, re.M)
    positions = []
    for section in STANDARD_SECTIONS:
        assert section in headings, f"{skill}: missing section '## {section}'"
        positions.append(headings.index(section))
    assert positions == sorted(positions), f"{skill}: standard sections out of order: {headings}"
    for section in STANDARD_SECTIONS:
        text = section_text(body, section)
        assert text is not None and text.strip(), f"{skill}: empty section {section}"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_documented_inputs_match_frontmatter(skill):
    fm, body = parse_frontmatter(skill_md_path(skill))
    req = section_text(body, "Required Inputs") or ""
    opt = section_text(body, "Optional Inputs") or ""
    documented = set(re.findall(r"^\|\s*`([^`]+)`\s*\|", req + "\n" + opt, re.M))
    assert documented == set(fm["inputs"]), (
        f"{skill}: input table vs frontmatter mismatch: "
        f"doc-only={sorted(documented - set(fm['inputs']))}, "
        f"frontmatter-only={sorted(set(fm['inputs']) - documented)}"
    )

    out_section = section_text(body, "Output Specification") or ""
    for output in fm["outputs"]:
        assert f"`{output}`" in out_section, f"{skill}: output {output} not documented in Output Specification"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_skill_links_resolve(skill):
    fm, body = parse_frontmatter(skill_md_path(skill))
    skill_md = skill_md_path(skill)
    targets = markdown_links(body)
    assert targets, f"{skill}: no markdown links found"

    resolved = set()
    for raw in targets:
        target = raw.strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        path = (skill_md.parent / target).resolve()
        assert path.exists(), f"{skill}: broken link '{raw}' -> {path}"
        resolved.add(path)

    if skill == MASTER_SKILL:
        for schema_name in MASTER_SCHEMAS:
            schema_path = (ROOT / "shared" / "schemas" / schema_name).resolve()
            assert schema_path in resolved, f"{skill}: missing link to {schema_name}"
            out_section = section_text(body, "Output Specification") or ""
            assert schema_name in out_section
        example_path = (skill_dir(skill) / SKILL_EXAMPLES[skill]).resolve()
        assert example_path in resolved, f"{skill}: missing primary example link"
        for rel in MASTER_EXAMPLES:
            assert (skill_dir(skill) / rel).resolve() in resolved, f"{skill}: example {rel} not linked"
        refs_section = section_text(body, "References") or ""
        ref_links = markdown_links(refs_section)
        assert len(ref_links) >= 5
        own_refs = (skill_dir(skill) / "references").resolve()
        for raw in ref_links:
            target = raw.strip().split()[0]
            path = (skill_md.parent / target).resolve()
            assert own_refs == path.parent or own_refs in path.parents or "shared/skill-registry.json" in path.as_posix(), (
                f"{skill}: reference link outside master references: {raw}"
            )
    else:
        schema_path = (ROOT / "shared" / "schemas" / SKILL_SCHEMAS[skill]).resolve()
        assert schema_path in resolved, f"{skill}: missing link to {SKILL_SCHEMAS[skill]}"
        out_section = section_text(body, "Output Specification") or ""
        assert SKILL_SCHEMAS[skill] in out_section, f"{skill}: Output Specification must link its schema"

        example_path = (skill_dir(skill) / SKILL_EXAMPLES[skill]).resolve()
        assert example_path in resolved, f"{skill}: missing link to {SKILL_EXAMPLES[skill]}"
        assert example_path.exists()

        refs_section = section_text(body, "References") or ""
        ref_links = markdown_links(refs_section)
        assert len(ref_links) >= 2, f"{skill}: References must list at least 2 shared references"
        for raw in ref_links:
            target = raw.strip().split()[0]
            path = (skill_md.parent / target).resolve()
            assert (ROOT / "shared" / "references").resolve() in path.parents, (
                f"{skill}: reference link outside shared/references: {raw}"
            )
            assert path.exists(), f"{skill}: broken reference link {raw}"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_error_handling_uses_unified_codes(skill):
    _, body = parse_frontmatter(skill_md_path(skill))
    section = section_text(body, "Error Handling")
    assert section
    codes = set(re.findall(r"`([A-Z][A-Z0-9]*_[A-Z0-9_]+)`", section))
    assert codes, f"{skill}: no unified error codes in Error Handling"
    assert codes.issubset(ERROR_CODES), f"{skill}: unknown error codes {codes - ERROR_CODES}"
    assert len(codes) >= 2, f"{skill}: Error Handling should cover at least 2 conditions"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_quality_checklist_has_items(skill):
    _, body = parse_frontmatter(skill_md_path(skill))
    section = section_text(body, "Quality Checklist") or ""
    items = re.findall(r"^\s*-\s*\[ \]\s+\S", section, re.M)
    minimum = 8 if skill == MASTER_SKILL else 4
    assert len(items) >= minimum, f"{skill}: expected at least {minimum} quality checklist items, got {len(items)}"


@pytest.mark.parametrize("skill", SKILLS)
def test_examples_valid_and_schema_valid(skill):
    base = skill_dir(skill)
    canonical = base / SKILL_EXAMPLES[skill]
    assert canonical.exists(), f"{skill}: missing canonical example {canonical}"
    files = sorted((base / "examples").glob("*.json"))
    assert files, f"{skill}: no JSON examples"
    schema_name = SKILL_SCHEMAS[skill]
    for path in files:
        data = load_json(path)
        errors = validate_json(data, schema_name)
        assert not errors, f"{skill}: {path.name} invalid against {schema_name}:\n{format_errors(errors)}"
        assert data.get("schema_version") == "1.0.0", f"{skill}: example {path.name} missing schema_version 1.0.0"
        if skill in {"image-generation", "video-generation"}:
            pc = data.get("prompt_components", {})
            required_pc = {
                "subject", "action", "environment", "composition",
                "camera", "lighting", "style", "constraints", "references",
            }
            assert required_pc.issubset(pc.keys()), f"{skill}: prompt_components missing {required_pc - set(pc)}"


@pytest.mark.parametrize("skill", ALL_SKILLS)
def test_workflow_and_other_sections_are_substantive(skill):
    _, body = parse_frontmatter(skill_md_path(skill))
    workflow = section_text(body, "Execution Workflow") or ""
    steps = re.findall(r"^\d+\.\s+\S", workflow, re.M)
    assert len(steps) >= 5, f"{skill}: workflow should have at least 5 numbered steps"

    purpose = section_text(body, "Purpose") or ""
    assert len(purpose.strip()) >= 80, f"{skill}: Purpose is too thin"
    when = section_text(body, "When to Use") or ""
    assert len(re.findall(r"^\s*-\s+\S", when, re.M)) >= 2
    not_when = section_text(body, "When Not to Use") or ""
    assert len(re.findall(r"^\s*-\s+\S", not_when, re.M)) >= 2
    examples = section_text(body, "Examples") or ""
    assert "```" in examples and "example" in examples.lower()


def test_top_level_documentation_and_links():
    required_files = [
        "README.md",
        "SKILL_INDEX.md",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "LICENSE",
        "docs/design.md",
        "shared/skill-registry.json",
    ]
    for rel in required_files:
        path = ROOT / rel
        assert path.exists() and path.stat().st_size > 200, f"missing or tiny {rel}"

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    index = (ROOT / "SKILL_INDEX.md").read_text(encoding="utf-8")
    for skill in ALL_SKILLS:
        assert skill in readme, f"README does not mention {skill}"
        assert skill in index, f"SKILL_INDEX does not mention {skill}"
        rel_skill = f"skills/{SKILL_PACKS[skill]}/{skill}/SKILL.md"
        assert rel_skill in index, f"SKILL_INDEX missing link for {skill}"

    for doc_name in ("README.md", "SKILL_INDEX.md"):
        doc = ROOT / doc_name
        text = doc.read_text(encoding="utf-8")
        for raw in markdown_links(text):
            target = raw.strip().split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            assert (doc.parent / target).resolve().exists(), f"{doc_name}: broken link {raw}"

    for name in DESIGN_TEMPLATE_FILES:
        assert (ROOT / "shared" / "templates" / name).exists(), f"missing template {name}"
    for name in (
        "animation-principles.md",
        "visual-storytelling.md",
        "cinematography.md",
        "character-design.md",
        "environment-design.md",
        "color-theory.md",
        "animation-timing.md",
        "visual-consistency.md",
    ):
        assert (ROOT / "shared" / "references" / name).exists(), f"missing reference {name}"


def test_shared_template_json_parse():
    for path in sorted((ROOT / "shared" / "templates").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict) and data, f"{path.name} must be a non-empty JSON object"
    for path in sorted((ROOT / "shared" / "templates").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        assert text.lstrip().startswith("#"), f"{path.name} must start with a markdown heading"


def test_all_markdown_relative_links_resolve():
    for path in sorted(ROOT.rglob("*.md")):
        if any(part.startswith(".") for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        for raw in markdown_links(text):
            target = raw.strip().split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            assert (path.parent / target).resolve().exists(), (
                f"{path.relative_to(ROOT)}: broken link '{raw}'"
            )


def test_all_json_files_parse():
    json_files = sorted(ROOT.rglob("*.json"))
    assert json_files, "no JSON files found"
    for path in json_files:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(data, (dict, list)), f"{path.relative_to(ROOT)} must contain JSON object/array"

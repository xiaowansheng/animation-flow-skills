"""Skill Registry tests — registration completeness, paths, dependencies and metadata sync."""
from __future__ import annotations

import json

from tests.helpers import (
    ALL_SKILLS,
    MASTER_SKILL,
    ROOT,
    SKILL_PACKS,
    SKILLS,
    format_errors,
    load_json,
    load_schema,
    parse_frontmatter,
    skill_md_path,
    validate_json,
)

REGISTRY_PATH = ROOT / "shared" / "skill-registry.json"


def registry():
    return load_json(REGISTRY_PATH)


def entries_by_name():
    return {e["name"]: e for e in registry()["skills"]}


def test_registry_schema_valid_and_inventory_complete():
    reg = registry()
    errors = validate_json(reg, "skill-registry.schema.json")
    assert not errors, f"skill-registry.json invalid:\n{format_errors(errors)}"
    assert reg["registry_version"] == "1.0.0"
    assert reg["master_skill"] == MASTER_SKILL
    names = [e["name"] for e in reg["skills"]]
    assert len(names) == len(set(names)), "duplicate registry names"
    assert len(names) == 13, f"expected 13 skills (1 master + 12 specialized), got {len(names)}"
    assert set(names) == set(ALL_SKILLS)
    assert MASTER_SKILL in names
    assert sum(1 for e in reg["skills"] if e["category"] != "master") == len(SKILLS) == 12
    assert reg.get("metadata", {}).get("skill_count") == 13


def test_registry_paths_exist_and_match_layout():
    for entry in registry()["skills"]:
        assert entry["path"] == f"skills/{SKILL_PACKS[entry['name']]}/{entry['name']}/SKILL.md"
        path = ROOT / entry["path"]
        assert path.exists(), f"registry path missing: {entry['path']}"
        assert path.is_file()


def test_registry_entries_sync_with_skill_frontmatter():
    for entry in registry()["skills"]:
        fm, _ = parse_frontmatter(skill_md_path(entry["name"]))
        assert entry["name"] == fm["name"]
        assert entry["version"] == fm["version"]
        assert entry["category"] == fm["category"] == SKILL_PACKS[entry["name"]]
        assert " ".join(entry["description"].split()) == " ".join(fm["description"].split())
        assert entry["inputs"] == fm["inputs"]
        assert entry["outputs"] == fm["outputs"]
        assert entry["dependencies"] == fm["dependencies"]
        assert entry["tags"] == fm["tags"]
        assert isinstance(entry["approval"], bool)


def test_registry_dependencies_exist_and_are_acyclic():
    entries = entries_by_name()
    graph = {name: entry["dependencies"] for name, entry in entries.items()}
    for name, deps in graph.items():
        assert name not in deps, f"{name}: self dependency"
        for dep in deps:
            assert dep in entries, f"{name}: dependency {dep} not registered"

    visiting, visited = set(), set()

    def visit(node, trail):
        if node in visited:
            return
        assert node not in visiting, f"dependency cycle: {trail + [node]}"
        visiting.add(node)
        for dep in graph[node]:
            visit(dep, trail + [node])
        visiting.remove(node)
        visited.add(node)

    for name in graph:
        visit(name, [])
    assert visited == set(entries)


def test_registry_output_schemas_exist_and_cover_outputs():
    for entry in registry()["skills"]:
        schemas = entry["output_schemas"]
        assert set(schemas.keys()) == set(entry["outputs"]), (
            f"{entry['name']}: output_schemas keys {list(schemas)} != outputs {entry['outputs']}"
        )
        for output, rel in schemas.items():
            assert rel.startswith("shared/schemas/"), f"{entry['name']}: schema path {rel}"
            path = ROOT / rel
            assert path.exists(), f"{entry['name']}: schema file missing: {rel}"
            data = json.loads(path.read_text(encoding="utf-8"))
            assert data.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
            assert data.get("type") == "object"


def test_registry_approval_flags():
    entries = entries_by_name()
    # Design examples: idea-development false; story-writing and script-writing true.
    assert entries["idea-development"]["approval"] is False
    assert entries["story-writing"]["approval"] is True
    assert entries["script-writing"]["approval"] is True
    assert entries["character-design"]["approval"] is True
    assert entries["scene-design"]["approval"] is True
    assert entries["storyboard-generation"]["approval"] is True
    assert entries["shot-planning"]["approval"] is True
    assert entries["video-review-and-export"]["approval"] is True
    for name, entry in entries.items():
        assert isinstance(entry["approval"], bool), name


def test_registry_master_skill_registered():
    reg = registry()
    entries = entries_by_name()
    master = entries[MASTER_SKILL]
    assert reg["master_skill"] == master["name"] == MASTER_SKILL
    assert master["category"] == "master"
    assert master["dependencies"] == []
    assert set(master["outputs"]) == {"production_plan", "production_report"}
    assert set(master["output_schemas"]) == {"production_plan", "production_report"}
    assert "user_request" in master["inputs"]

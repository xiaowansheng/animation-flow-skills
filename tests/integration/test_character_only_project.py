"""Integration scenario 2 — character-only production plan and outputs."""
from __future__ import annotations

from tests.helpers import ROOT, format_errors, load_json, validate_json

FIX = ROOT / "tests" / "integration" / "fixtures" / "character-only-project"


def load(name):
    return load_json(FIX / name)


def test_character_only_artifacts_validate():
    checks = [
        ("production-plan.json", "production-plan.schema.json"),
        ("production-report.json", "production-report.schema.json"),
        ("character-cat.json", "character.schema.json"),
        ("quality-report.json", "quality-report.schema.json"),
    ]
    for filename, schema in checks:
        data = load(filename)
        errors = validate_json(data, schema)
        assert not errors, f"{filename} invalid against {schema}:\n{format_errors(errors)}"
        assert data.get("schema_version") == "1.0.0"


def test_character_only_plan_is_minimal():
    plan = load("production-plan.json")
    assert plan["plan_id"] == "plan_character_001"
    assert "character" in plan["objective"].lower()
    assert len(plan["tasks"]) == 1
    task = plan["tasks"][0]
    assert task["skill"] == "character-design"
    assert task["dependencies"] == []
    assert task["outputs"] == ["character_profile"]
    assert task["approval_required"] is True
    assert task["approval_level"] == "P1"
    assert plan["approval_gates"] == [
        {"gate": "P1", "skills": ["character-design"], "required": True}
    ]
    # No upstream story/script or downstream production skills are planned.
    skills = {t["skill"] for t in plan["tasks"]}
    assert skills == {"character-design"}


def test_character_only_report_and_quality():
    plan = load("production-plan.json")
    report = load("production-report.json")
    quality = load("quality-report.json")
    character = load("character-cat.json")

    assert report["plan_id"] == plan["plan_id"]
    assert report["status"] == "completed"
    assert report["quality_summary"]["passed"] is True
    assert report["approvals"] == [
        {
            "gate": "P1",
            "status": "approved",
            "approved_by": "user",
            "notes": "Character design approved.",
        }
    ]
    assert report["remaining_items"] == []
    assert len(report["task_results"]) == 1
    result = report["task_results"][0]
    assert result["skill"] == "character-design"
    assert result["status"] == "completed"
    for rel in result["output_paths"]:
        assert (FIX / rel).exists(), f"missing fixture output {rel}"
    assert result["quality_report"] == quality

    assert quality["skill_name"] == "character-design"
    assert quality["status"] == "passed"
    assert quality["issues"] == []
    assert {c["name"] for c in quality["checks"]} >= {
        "appearance_completeness",
        "color_consistency",
        "style_compliance",
    }

    assert character["character_id"] == "character_cat"
    assert character["name"] == "Little Cat"
    assert character["appearance"]["body_shape"]
    assert character["identity_constraints"]
    assert character["reference_assets"] == ["asset_cat_001"]
    assert character["visual_style"] == "2D cartoon"

"""Integration scenario 3 — storyboard-only production from an existing script."""
from __future__ import annotations

from tests.helpers import ROOT, format_errors, load_json, validate_json

FIX = ROOT / "tests" / "integration" / "fixtures" / "storyboard-only-project"


def load(name):
    return load_json(FIX / name)


def test_storyboard_only_artifacts_validate():
    checks = [
        ("production-plan.json", "production-plan.schema.json"),
        ("production-report.json", "production-report.schema.json"),
        ("script.json", "script.schema.json"),
        ("storyboard.json", "storyboard.schema.json"),
    ] + [(f"shots/shot-{i:03d}.json", "shot.schema.json") for i in range(1, 7)]
    for filename, schema in checks:
        data = load(filename)
        errors = validate_json(data, schema)
        assert not errors, f"{filename} invalid against {schema}:\n{format_errors(errors)}"
        assert data.get("schema_version") == "1.0.0"


def test_storyboard_only_plan_skips_upstream_creative_skills():
    plan = load("production-plan.json")
    assert plan["plan_id"] == "plan_storyboard_001"
    assert [t["skill"] for t in plan["tasks"]] == ["storyboard-generation", "shot-planning"]
    first, second = plan["tasks"]
    assert first["dependencies"] == []
    assert second["dependencies"] == [first["task_id"]]
    assert first["approval_required"] and second["approval_required"]
    assert {first["approval_level"], second["approval_level"]} == {"P2"}
    assert plan["approval_gates"] == [
        {"gate": "P2", "skills": ["storyboard-generation", "shot-planning"], "required": True}
    ]
    skills = {t["skill"] for t in plan["tasks"]}
    assert skills.isdisjoint(
        {"idea-development", "story-writing", "script-writing", "character-design", "scene-design"}
    )
    assert "script.json" in str(first["inputs"])


def test_storyboard_only_data_chain_and_report():
    script = load("script.json")
    board = load("storyboard.json")
    plan = load("production-plan.json")
    report = load("production-report.json")

    assert script["fps"] == board["fps"] == 24
    assert sum(s["duration_frames"] for s in script["scenes"]) == 720
    assert sum(s["duration_frames"] for s in board["shots"]) == 720
    assert board["aspect_ratio"] == "16:9"
    assert len(board["shots"]) == 6
    assert {s["scene_id"] for s in board["shots"]} == {s["scene_id"] for s in script["scenes"]}

    shot_ids = [s["shot_id"] for s in board["shots"]]
    for idx, shot_id in enumerate(shot_ids):
        board_shot = board["shots"][idx]
        plan_file = f"shots/{shot_id.replace('_', '-')}.json"
        shot_plan = load(plan_file)
        assert shot_plan["shot_id"] == shot_id
        assert shot_plan["duration_frames"] == board_shot["duration_frames"]
        expected_prev = None if idx == 0 else shot_ids[idx - 1]
        expected_next = None if idx == len(shot_ids) - 1 else shot_ids[idx + 1]
        assert shot_plan["continuity"]["previous_shot"] == expected_prev
        assert shot_plan["continuity"]["next_shot"] == expected_next

    assert report["plan_id"] == plan["plan_id"]
    assert report["status"] == "completed"
    assert report["quality_summary"]["passed"] is True
    assert len(report["task_results"]) == 2
    assert [r["skill"] for r in report["task_results"]] == ["storyboard-generation", "shot-planning"]
    assert all(r["status"] == "completed" for r in report["task_results"])
    for result in report["task_results"]:
        for rel in result["output_paths"]:
            assert (FIX / rel).exists(), f"missing fixture output {rel}"
        qr = result["quality_report"]
        assert validate_json(qr, "quality-report.schema.json") == []
        assert qr["status"] == "passed"
    assert report["approvals"][0]["gate"] == "P2"
    assert report["approvals"][0]["status"] == "approved"
    assert report["remaining_items"] == []

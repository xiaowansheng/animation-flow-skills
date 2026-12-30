"""Integration scenario 1 — full 30-second Little Cat pipeline (Master + 12 specialized skills)."""
from __future__ import annotations

import re

from tests.helpers import (
    EXAMPLES_DIR,
    SKILL_SCHEMAS,
    SKILLS,
    format_errors,
    load_json,
    validate_json,
)

EX = EXAMPLES_DIR / "little-cat-animation"
WORKFLOW = load_json(EX / "workflow.json")
PROJECT = load_json(EX / "project.json")
PROMPT_COMPONENTS = {
    "subject",
    "action",
    "environment",
    "composition",
    "camera",
    "lighting",
    "style",
    "constraints",
    "references",
}


def load(rel: str):
    return load_json(EX / rel)


def workflow_outputs(step_number: int):
    step = next(s for s in WORKFLOW["steps"] if s["step"] == step_number)
    return step.get("outputs") or [step["output"]]


def all_example_json_files():
    return sorted(p.relative_to(EX).as_posix() for p in EX.rglob("*.json"))


def test_workflow_covers_all_skills_and_artifacts_validate():
    steps = WORKFLOW["steps"]
    assert len(steps) == 12
    assert [s["step"] for s in steps] == list(range(1, 13))
    assert [s["skill"] for s in steps] == SKILLS
    assert WORKFLOW["master_plan"] == "master/production-plan.json"
    assert WORKFLOW["master_report"] == "master/production-report.json"
    assert (EX / WORKFLOW["master_plan"]).exists()
    assert (EX / WORKFLOW["master_report"]).exists()

    covered = set()
    for step in steps:
        skill = step["skill"]
        assert step["schema"] == SKILL_SCHEMAS[skill], f"step {step['step']} schema mismatch"
        outputs = step.get("outputs") or [step["output"]]
        assert outputs, f"step {step['step']} has no outputs"
        for rel in outputs:
            path = EX / rel
            assert path.exists(), f"missing artifact {rel}"
            data = load(rel)
            errors = validate_json(data, step["schema"])
            assert not errors, f"{rel} invalid against {step['schema']}:\n{format_errors(errors)}"
            assert data.get("schema_version") == "1.0.0", f"{rel}: missing schema_version"
            covered.add(rel)

    untracked = set(all_example_json_files()) - covered - {
        "workflow.json",
        "project.json",
        "master/production-plan.json",
        "master/production-report.json",
    }
    assert not untracked, f"untracked JSON artifacts in example project: {sorted(untracked)}"


def test_master_plan_and_report_are_consistent():
    plan = load("master/production-plan.json")
    report = load("master/production-report.json")
    for name, data, schema in (
        ("production-plan.json", plan, "production-plan.schema.json"),
        ("production-report.json", report, "production-report.schema.json"),
    ):
        errors = validate_json(data, schema)
        assert not errors, f"{name} invalid:\n{format_errors(errors)}"
        assert data["schema_version"] == "1.0.0"

    assert plan["plan_id"] == report["plan_id"] == "plan_001"
    assert plan["project_id"] == report["project_id"] == "project_001"
    assert len(plan["tasks"]) == 12
    plan_skills = [t["skill"] for t in plan["tasks"]]
    assert len(plan_skills) == len(set(plan_skills)) == 12
    assert set(plan_skills) == set(SKILLS)
    task_ids = [t["task_id"] for t in plan["tasks"]]
    assert len(task_ids) == len(set(task_ids)) == 12
    seen = set()
    for task in plan["tasks"]:
        for dep in task["dependencies"]:
            assert dep in task_ids and dep in seen, f"{task['task_id']} dependency order invalid: {dep}"
        seen.add(task["task_id"])

    assert len(report["task_results"]) == 12
    assert [r["task_id"] for r in report["task_results"]] == task_ids
    assert [r["skill"] for r in report["task_results"]] == plan_skills
    assert all(r["status"] == "completed" for r in report["task_results"])
    for result in report["task_results"]:
        qr = result["quality_report"]
        errors = validate_json(qr, "quality-report.schema.json")
        assert not errors, f"{result['skill']} quality_report invalid:\n{format_errors(errors)}"
        assert qr["status"] == "passed"
        for rel in result.get("output_paths", []):
            assert (EX / rel).exists(), f"{result['skill']} output_path missing: {rel}"

    assert report["status"] == "completed"
    assert report["quality_summary"]["passed"] is True
    assert report["quality_summary"]["issue_count"] == 0
    assert {a["gate"]: a["status"] for a in report["approvals"]} == {
        "P0": "approved",
        "P1": "approved",
        "P2": "approved",
        "P3": "approved",
    }
    assert report["remaining_items"] == []


def test_project_manifest_matches_outputs():
    errors = validate_json(PROJECT, "project.schema.json")
    assert not errors, f"project.json invalid:\n{format_errors(errors)}"

    project = PROJECT["project"]
    assert PROJECT["schema_version"] == "1.0.0"
    assert project["id"] == WORKFLOW["project_id"] == "project_001"
    assert project["name"] == WORKFLOW["title"] == "The Little Cat"
    assert project["fps"] == WORKFLOW["fps"] == 24
    assert project["duration_frames"] == WORKFLOW["duration_frames"] == 720
    assert project["aspect_ratio"] == WORKFLOW["aspect_ratio"] == "16:9"
    assert WORKFLOW["runtime_seconds"] == 30
    assert PROJECT["metadata"]["aspect_ratio"] == "16:9"

    board = load("storyboard/storyboard.json")
    board_shots = board["shots"]
    assert len(PROJECT["shots"]) == len(board_shots) == 6
    for proj_shot, board_shot in zip(PROJECT["shots"], board_shots):
        assert proj_shot["shot_id"] == board_shot["shot_id"]
        assert proj_shot["scene_id"] == board_shot["scene_id"]
        assert proj_shot["duration_frames"] == board_shot["duration_frames"]
        assert (EX / proj_shot["file_uri"]).exists()

    assert len(PROJECT["characters"]) == 1
    assert PROJECT["characters"][0]["character_id"] == "character_cat"
    assert (EX / PROJECT["characters"][0]["file_uri"]).exists()
    assert len(PROJECT["scenes"]) == 1
    assert PROJECT["scenes"][0]["scene_id"] == "forest_001"
    assert (EX / PROJECT["scenes"][0]["file_uri"]).exists()

    asset_ids = [a["asset_id"] for a in PROJECT["assets"]]
    assert len(asset_ids) == len(set(asset_ids)), "duplicate project asset IDs"
    assets = {a["asset_id"]: a for a in PROJECT["assets"]}
    expected_assets = {
        "asset_cat_001",
        "asset_forest_001",
        *[f"asset_video_shot_{i:03d}" for i in range(1, 7)],
        "asset_final_film_001",
    }
    assert set(assets) == expected_assets
    for asset in PROJECT["assets"]:
        for key in ("asset_id", "asset_type", "file_uri", "mime_type", "version", "source_skill", "source_task_id"):
            assert asset.get(key), f"project asset {asset.get('asset_id')} missing {key}"

    for rel in workflow_outputs(9):
        data = load(rel)
        result = data["result"]
        assert result["asset_id"] in assets
        assert assets[result["asset_id"]]["file_uri"] == result["file_uri"]
        assert result["status"] == "completed"
        assert data["quality_check"]["passed"] is True
        for ref in data["reference_assets"]:
            assert ref in assets
        assert PROMPT_COMPONENTS.issubset(data["prompt_components"].keys()), f"{rel}: incomplete prompt_components"

    for rel in workflow_outputs(11):
        data = load(rel)
        result = data["result"]
        assert result["asset_id"] in assets
        assert assets[result["asset_id"]]["file_uri"] == result["file_uri"]
        assert assets[result["asset_id"]]["shot_id"] == data["shot_id"]
        assert result["status"] == "completed"
        assert data["quality_check"]["passed"] is True
        assert data["quality_check"]["issues"] == []
        for ref in data["reference_assets"]:
            assert ref in assets, f"{rel}: reference asset {ref} not in project"
        assert PROMPT_COMPONENTS.issubset(data["prompt_components"].keys()), f"{rel}: incomplete prompt_components"

    review = load("review/review-report.json")
    assert review["asset_id"] in assets
    assert set(review["metadata"]["reviewed_assets"]) == {
        f"asset_video_shot_{i:03d}" for i in range(1, 7)
    }
    assert all(a in assets for a in review["metadata"]["reviewed_assets"])


def test_runtime_and_timeline_math():
    idea = load("creative/idea.json")
    story = load("creative/story.json")
    script = load("creative/script.json")
    board = load("storyboard/storyboard.json")
    review = load("review/review-report.json")

    assert idea["duration_seconds"] == 30
    assert sum(a["duration_frames"] for a in story["acts"]) == 720
    assert all(isinstance(a["duration_frames"], int) and a["duration_frames"] > 0 for a in story["acts"])
    assert len(story["acts"]) == 3
    assert [a["act_id"] for a in story["acts"]] == ["act_001", "act_002", "act_003"]

    assert script["fps"] == 24
    assert sum(s["duration_frames"] for s in script["scenes"]) == 720
    assert all(isinstance(s["duration_frames"], int) and s["duration_frames"] > 0 for s in script["scenes"])
    assert len(script["scenes"]) == len({s["scene_id"] for s in script["scenes"]}) == 3

    assert board["fps"] == 24
    assert board["total_duration_frames"] == 720
    assert board["aspect_ratio"] == "16:9"
    assert sum(s["duration_frames"] for s in board["shots"]) == 720
    assert 720 == sum(a["duration_frames"] for a in story["acts"])

    # Each script scene's frame duration equals the sum of its storyboard shots' frames.
    for scene in script["scenes"]:
        scene_shots = [s for s in board["shots"] if s["scene_id"] == scene["scene_id"]]
        assert scene_shots, f"no storyboard shots for {scene['scene_id']}"
        assert sum(s["duration_frames"] for s in scene_shots) == scene["duration_frames"]
    assert [s["scene_id"] for s in board["shots"]] == [
        "scene_001", "scene_001", "scene_002", "scene_002", "scene_003", "scene_003"
    ]

    for board_shot in board["shots"]:
        shot_id = board_shot["shot_id"]
        plan = load(f"storyboard/shots/{shot_id.replace('_', '-')}.json")
        assert plan["shot_id"] == shot_id
        assert plan["duration_frames"] == board_shot["duration_frames"]

    anim_files = workflow_outputs(10)
    assert len(anim_files) == 6
    for rel in anim_files:
        anim = load(rel)
        board_shot = next(s for s in board["shots"] if s["shot_id"] == anim["shot_id"])
        assert anim["fps"] == 24
        assert anim["duration_frames"] == board_shot["duration_frames"]

    video_files = workflow_outputs(11)
    assert len(video_files) == 6
    for rel in video_files:
        video = load(rel)
        board_shot = next(s for s in board["shots"] if s["shot_id"] == video["shot_id"])
        assert video["duration_frames"] == board_shot["duration_frames"]
        assert video["fps"] == 24
        assert video["aspect_ratio"] == "16:9"

    assert review["technical_check"] == {
        "file_valid": True,
        "resolution": "1920x1080",
        "fps": 24,
        "duration_frames": 720,
    }
    assert all(v == "passed" for v in review["visual_check"].values())
    assert review["issues"] == []
    assert review["export"] == {
        "format": "mp4",
        "resolution": "1920x1080",
        "fps": 24,
        "status": "ready_for_export",
    }
    assert review["metadata"]["runtime_seconds"] == 30
    assert review["metadata"]["shot_count"] == 6


def test_id_and_reference_consistency():
    idea = load("creative/idea.json")
    story = load("creative/story.json")
    script = load("creative/script.json")
    board = load("storyboard/storyboard.json")
    character = load("characters/character-cat.json")
    consistency = load("characters/character-consistency.json")
    scene = load("scenes/forest.json")

    assert idea["title"] == story["title"] == script["title"] == PROJECT["project"]["name"]
    assert idea["idea_id"] == "idea_001"
    assert story["story_id"] == "story_001"
    assert script["script_id"] == "script_001"
    assert board["storyboard_id"] == "storyboard_001"

    # Character IDs
    assert character["character_id"] == consistency["character_id"] == "character_cat"
    assert character["name"] == "Little Cat"
    assert character["reference_assets"] == ["asset_cat_001"]
    assert character["identity_constraints"]
    assert "character_cat" in story["character_ids"]
    dialogue_ids = {
        line["character_id"]
        for s in script["scenes"]
        for line in s["dialogue"]
    }
    assert dialogue_ids <= {"character_cat", "narrator"}
    assert dialogue_ids == {"character_cat"}
    board_char_ids = {cid for s in board["shots"] for cid in s["character_ids"]}
    assert board_char_ids == {"character_cat"}
    for rel in workflow_outputs(10):
        anim = load(rel)
        for motion in anim["motions"]:
            assert motion["character_id"] == "character_cat"
    assert consistency["target_summary"]["shot_id"] == "shot_001"

    # Scene/environment IDs
    assert scene["scene_id"] == PROJECT["scenes"][0]["scene_id"] == "forest_001"
    assert scene["reference_assets"] == ["asset_forest_001"]
    assert all(s["environment_id"] == "forest_001" for s in board["shots"])
    script_scene_ids = [s["scene_id"] for s in script["scenes"]]
    board_scene_ids = {s["scene_id"] for s in board["shots"]}
    assert board_scene_ids == set(script_scene_ids)
    assert {s["scene_id"] for s in script["scenes"]} == {"scene_001", "scene_002", "scene_003"}

    # Shot IDs and continuity chain
    shot_ids = [s["shot_id"] for s in board["shots"]]
    assert shot_ids == [f"shot_{i:03d}" for i in range(1, 7)]
    for idx, shot_id in enumerate(shot_ids):
        plan = load(f"storyboard/shots/{shot_id.replace('_', '-')}.json")
        assert plan["shot_id"] == shot_id
        expected_prev = None if idx == 0 else shot_ids[idx - 1]
        expected_next = None if idx == len(shot_ids) - 1 else shot_ids[idx + 1]
        assert plan["continuity"]["previous_shot"] == expected_prev, f"{shot_id} previous link mismatch"
        assert plan["continuity"]["next_shot"] == expected_next, f"{shot_id} next link mismatch"

    # Animation and video shot references
    assert [load(rel)["shot_id"] for rel in workflow_outputs(10)] == shot_ids
    assert [load(rel)["shot_id"] for rel in workflow_outputs(11)] == shot_ids


def test_animation_plans_are_frame_consistent():
    board = load("storyboard/storyboard.json")
    board_by_id = {s["shot_id"]: s for s in board["shots"]}
    anim_files = workflow_outputs(10)
    assert len(anim_files) == 6
    seen_animation_ids = set()

    for rel in anim_files:
        anim = load(rel)
        assert anim["animation_id"] not in seen_animation_ids
        seen_animation_ids.add(anim["animation_id"])
        shot_id = anim["shot_id"]
        shot = board_by_id[shot_id]
        plan = load(f"storyboard/shots/{shot_id.replace('_', '-')}.json")
        duration = anim["duration_frames"]
        assert anim["fps"] == board["fps"] == 24
        assert duration == shot["duration_frames"] == plan["duration_frames"]

        assert len(anim["motions"]) >= 1
        motion_ids = {m["motion_id"] for m in anim["motions"]}
        assert len(motion_ids) == len(anim["motions"])
        for motion in anim["motions"]:
            assert motion["character_id"] == "character_cat"
            assert motion["action"].strip()
            assert 0 <= motion["start_frame"] < motion["end_frame"] <= duration, (
                f"{rel}:{motion['motion_id']} frame range outside 0..{duration}"
            )
            frames = [k["frame"] for k in motion["keyframes"]]
            assert len(frames) >= 2, f"{rel}:{motion['motion_id']} needs multiple keyframes"
            assert frames == sorted(frames), f"{rel}:{motion['motion_id']} keyframes unsorted"
            assert len(frames) == len(set(frames)), f"{rel}:{motion['motion_id']} duplicate keyframes"
            assert motion["start_frame"] <= frames[0] and frames[-1] <= motion["end_frame"]
            assert all(isinstance(f, int) for f in frames)
            assert motion["interpolation"] in {
                "linear", "ease", "ease_in", "ease_out", "ease_in_out",
                "smooth", "step", "bezier", "spring",
            }

        cam = anim["camera_animation"]
        assert 0 <= cam["start_frame"] < cam["end_frame"] <= duration
        assert cam["direction"] == plan["camera_plan"]["movement_direction"], (
            f"{rel}: camera direction differs from shot plan"
        )
        if cam["type"] == "static":
            assert cam["direction"] == "none"
        else:
            assert cam["direction"] != "none"

    primary = load("animation/animation-plan.json")
    assert primary["animation_id"] == "animation_001"
    assert primary["shot_id"] == "shot_001"
    assert primary["motions"][0]["start_frame"] == 0
    assert primary["motions"][0]["end_frame"] == 72
    assert [k["pose"] for k in primary["motions"][0]["keyframes"]] == [
        "standing", "left_step", "right_step", "standing"
    ]


def test_video_generation_briefs_declare_supported_capabilities():
    board = load("storyboard/storyboard.json")
    board_by_id = {s["shot_id"]: s for s in board["shots"]}
    video_files = workflow_outputs(11)
    seen_ids = set()
    seen_results = set()

    for rel in video_files:
        video = load(rel)
        assert video["video_generation_id"] not in seen_ids
        seen_ids.add(video["video_generation_id"])
        assert video["result"]["asset_id"] not in seen_results
        seen_results.add(video["result"]["asset_id"])

        shot_id = video["shot_id"]
        shot = board_by_id[shot_id]
        anim = load(f"animation/{'animation-plan' if shot_id == 'shot_001' else shot_id.replace('_', '-') + '-animation'}.json")
        assert video["duration_frames"] == shot["duration_frames"] == anim["duration_frames"]
        assert video["fps"] == anim["fps"] == 24
        assert video["aspect_ratio"] == board["aspect_ratio"] == "16:9"
        assert video["prompt"].strip() and len(video["prompt"]) >= 80
        assert "2d cartoon" in video["prompt"].lower()
        assert PROMPT_COMPONENTS == set(video["prompt_components"].keys())
        assert all(isinstance(v, str) and v.strip() for v in video["prompt_components"].values())
        assert len(video["motion_requirements"]) >= 2
        assert video["reference_assets"] == ["asset_cat_001", "asset_forest_001"]

        caps = video["capability_requirements"]
        assert isinstance(caps, list) and caps
        assert "image_reference" in caps
        assert "24fps" in caps
        assert "16:9" in caps
        duration_cap = [c for c in caps if c.startswith("duration_up_to_")]
        assert duration_cap, f"{rel}: missing duration capability declaration"
        limit = int(re.fullmatch(r"duration_up_to_(\d+)_frames", duration_cap[0]).group(1))
        assert limit >= video["duration_frames"], f"{rel}: declared duration capability too small"


def test_example_project_contains_design_files():
    expected_paths = [
        "README.md",
        "project.json",
        "workflow.json",
        "master/production-plan.json",
        "master/production-report.json",
        "creative/idea.json",
        "creative/story.json",
        "creative/script.json",
        "storyboard/storyboard.json",
        "storyboard/shots/shot-001.json",
        "storyboard/shots/shot-006.json",
        "characters/character-cat.json",
        "characters/character-consistency.json",
        "scenes/forest.json",
        "animation/animation-plan.json",
        "animation/shot-006-animation.json",
        "production/image-cat-turnaround.json",
        "production/image-forest-background.json",
        "production/video-shot-001.json",
        "production/video-shot-006.json",
        "review/review-report.json",
    ]
    for rel in expected_paths:
        path = EXAMPLES_DIR / "little-cat-animation" / rel
        assert path.exists() and path.stat().st_size > 0, f"missing example file {rel}"

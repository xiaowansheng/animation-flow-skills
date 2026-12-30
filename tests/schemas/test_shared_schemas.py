"""JSON Schema, template and shared reference checks (v2 architecture)."""
from __future__ import annotations

import copy
import json

import pytest
from jsonschema import Draft202012Validator

from tests.helpers import (
    ALL_SCHEMA_FILES,
    DESIGN_TEMPLATE_FILES,
    EXAMPLES_DIR,
    PROTOCOL_EXAMPLES,
    REFERENCES_DIR,
    REFERENCE_FILES,
    ROOT,
    SCHEMA_VALID_INSTANCES,
    SCHEMAS_DIR,
    SHARED_JSON_TEMPLATES,
    SHARED_MARKDOWN_TEMPLATES,
    TEMPLATES_DIR,
    format_errors,
    load_json,
    load_schema,
    validate_json,
)

TEMPLATE_SCHEMAS = {
    "project-template.json": "project.schema.json",
    "asset-template.json": "asset.schema.json",
    "idea-template.json": "idea.schema.json",
    "story-template.json": "story.schema.json",
    "script-template.json": "script.schema.json",
    "storyboard-template.json": "storyboard.schema.json",
    "shot-template.json": "shot.schema.json",
    "character-profile.json": "character.schema.json",
    "character-consistency-template.json": "character-consistency.schema.json",
    "scene-profile.json": "scene.schema.json",
    "image-generation-template.json": "image-generation.schema.json",
    "animation-plan.json": "animation.schema.json",
    "video-generation-template.json": "video-generation.schema.json",
    "review-template.json": "review.schema.json",
    "quality-report-template.json": "quality-report.schema.json",
}


def test_schema_inventory():
    actual = sorted(p.name for p in SCHEMAS_DIR.glob("*.json"))
    assert actual == sorted(ALL_SCHEMA_FILES), f"schema inventory mismatch: {actual}"
    assert len(ALL_SCHEMA_FILES) == 20


@pytest.mark.parametrize("schema_name", ALL_SCHEMA_FILES)
def test_schema_is_valid_draft_2020_12(schema_name):
    schema = load_schema(schema_name)
    Draft202012Validator.check_schema(schema)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id", "").startswith("https://animflow.dev/schemas/")
    assert schema.get("title") and schema.get("description")
    assert schema.get("type") == "object"
    assert "schema_version" in schema.get("properties", {}), (
        f"{schema_name} must define a schema_version property (protocol §7.9)"
    )


def test_protocol_examples_validate():
    for filename, schema_name in PROTOCOL_EXAMPLES.items():
        path = EXAMPLES_DIR / "protocol" / filename
        assert path.exists(), f"missing protocol example {filename}"
        data = load_json(path)
        errors = validate_json(data, schema_name)
        assert not errors, f"{filename} invalid against {schema_name}:\n{format_errors(errors)}"
        assert data.get("schema_version") == "1.0.0"


@pytest.mark.parametrize("schema_name", sorted(SCHEMA_VALID_INSTANCES))
def test_known_valid_instances(schema_name):
    path = SCHEMA_VALID_INSTANCES[schema_name]
    assert path.exists(), f"missing valid instance for {schema_name}: {path}"
    errors = validate_json(load_json(path), schema_name)
    assert not errors, f"{path.name} invalid against {schema_name}:\n{format_errors(errors)}"


@pytest.mark.parametrize("schema_name", sorted(SCHEMA_VALID_INSTANCES))
def test_removing_each_required_field_fails(schema_name):
    schema = load_schema(schema_name)
    base = load_json(SCHEMA_VALID_INSTANCES[schema_name])
    assert isinstance(base, dict)
    required = schema.get("required", [])
    assert required, f"{schema_name} has no required fields"
    for field in required:
        broken = copy.deepcopy(base)
        broken.pop(field, None)
        errors = validate_json(broken, schema_name)
        assert errors, f"{schema_name} unexpectedly accepted missing required field '{field}'"


def test_negative_schema_cases():
    # Project: aspect ratio and fps
    project = load_json(SCHEMA_VALID_INSTANCES["project.schema.json"])
    bad = copy.deepcopy(project)
    bad["project"].pop("aspect_ratio")
    assert validate_json(bad, "project.schema.json")
    bad = copy.deepcopy(project)
    bad["project"]["fps"] = 0
    assert validate_json(bad, "project.schema.json")

    # Asset: bad version / missing source_task_id
    asset = load_json(SCHEMA_VALID_INSTANCES["asset.schema.json"])
    bad = copy.deepcopy(asset)
    bad["version"] = 0
    assert validate_json(bad, "asset.schema.json")
    bad = copy.deepcopy(asset)
    bad.pop("source_task_id")
    assert validate_json(bad, "asset.schema.json")

    # Idea
    idea = load_json(SCHEMA_VALID_INSTANCES["idea.schema.json"])
    bad = copy.deepcopy(idea)
    bad["duration_seconds"] = 0
    assert validate_json(bad, "idea.schema.json")
    bad = copy.deepcopy(idea)
    bad["main_characters"] = []
    assert validate_json(bad, "idea.schema.json")

    # Story: frames required
    story = load_json(SCHEMA_VALID_INSTANCES["story.schema.json"])
    bad = copy.deepcopy(story)
    bad["acts"][0]["duration_frames"] = 0
    assert validate_json(bad, "story.schema.json")
    bad = copy.deepcopy(story)
    bad["acts"][0].pop("duration_frames")
    assert validate_json(bad, "story.schema.json")

    # Script: fps and frame durations
    script = load_json(SCHEMA_VALID_INSTANCES["script.schema.json"])
    bad = copy.deepcopy(script)
    bad["fps"] = 0
    assert validate_json(bad, "script.schema.json")
    bad = copy.deepcopy(script)
    bad["scenes"][0]["duration_frames"] = -1
    assert validate_json(bad, "script.schema.json")
    bad = copy.deepcopy(script)
    bad["scenes"][0].pop("sound_cues")
    assert validate_json(bad, "script.schema.json")

    # Storyboard: required shot fields and aspect ratio
    board = load_json(SCHEMA_VALID_INSTANCES["storyboard.schema.json"])
    bad = copy.deepcopy(board)
    bad["shots"][0].pop("visual_description")
    assert validate_json(bad, "storyboard.schema.json")
    bad = copy.deepcopy(board)
    bad["aspect_ratio"] = "wide"
    assert validate_json(bad, "storyboard.schema.json")

    # Shot: both profiles validated; bad shape fails
    shot = load_json(SCHEMA_VALID_INSTANCES["shot.schema.json"])
    bad = copy.deepcopy(shot)
    bad["camera_plan"].pop("focus_target")
    assert validate_json(bad, "shot.schema.json")
    bad = copy.deepcopy(shot)
    bad["continuity"]["next_shot"] = 123
    assert validate_json(bad, "shot.schema.json")
    bad = copy.deepcopy(shot)
    bad["camera_plan"].pop("focus_target")
    bad["composition"].pop("foreground")
    bad["continuity"].pop("previous_shot")
    bad["generation_description"] = ""
    assert validate_json(bad, "shot.schema.json")

    # Character: optional rich fields still constrained when present
    character = load_json(SCHEMA_VALID_INSTANCES["character.schema.json"])
    bad = copy.deepcopy(character)
    bad["color_palette"] = ["orange"]
    assert validate_json(bad, "character.schema.json")
    bad = copy.deepcopy(character)
    bad["personality"] = []
    assert validate_json(bad, "character.schema.json")
    bad = copy.deepcopy(character)
    bad["appearance"].pop("body_shape")
    assert validate_json(bad, "character.schema.json")

    # Consistency
    consistency = load_json(SCHEMA_VALID_INSTANCES["character-consistency.schema.json"])
    bad = copy.deepcopy(consistency)
    bad["identity_constraints"] = {}
    assert validate_json(bad, "character-consistency.schema.json")
    bad = copy.deepcopy(consistency)
    bad["consistency_checks"][0]["priority"] = "urgent"
    assert validate_json(bad, "character-consistency.schema.json")

    # Scene
    scene = load_json(SCHEMA_VALID_INSTANCES["scene.schema.json"])
    bad = copy.deepcopy(scene)
    bad["layout"].pop("background")
    assert validate_json(bad, "scene.schema.json")
    bad = copy.deepcopy(scene)
    bad["color_palette"] = ["#GGGGGG"]
    assert validate_json(bad, "scene.schema.json")

    # Image generation + prompt components
    image = load_json(SCHEMA_VALID_INSTANCES["image-generation.schema.json"])
    bad = copy.deepcopy(image)
    bad["aspect_ratio"] = "square"
    assert validate_json(bad, "image-generation.schema.json")
    bad = copy.deepcopy(image)
    bad["quality_check"]["issues"] = [{"severity": "high"}]
    assert validate_json(bad, "image-generation.schema.json")
    bad = copy.deepcopy(image)
    bad["prompt_components"].pop("lighting")
    assert validate_json(bad, "image-generation.schema.json")

    # Animation: pose track + property track
    anim = load_json(SCHEMA_VALID_INSTANCES["animation.schema.json"])
    bad = copy.deepcopy(anim)
    bad["motions"][0]["start_frame"] = -1
    assert validate_json(bad, "animation.schema.json")
    bad = copy.deepcopy(anim)
    bad["motions"][0]["interpolation"] = "teleport"
    assert validate_json(bad, "animation.schema.json")
    bad = copy.deepcopy(anim)
    bad["motions"][0]["keyframes"] = []
    assert validate_json(bad, "animation.schema.json")
    prop = load_json(EXAMPLES_DIR / "protocol" / "animation-property-example.json")
    bad = copy.deepcopy(prop)
    bad["motions"][0]["keyframes"][0].pop("value")
    assert validate_json(bad, "animation.schema.json")

    # Video generation + prompt components
    video = load_json(SCHEMA_VALID_INSTANCES["video-generation.schema.json"])
    bad = copy.deepcopy(video)
    bad["motion_requirements"] = []
    assert validate_json(bad, "video-generation.schema.json")
    bad = copy.deepcopy(video)
    bad["result"]["status"] = "maybe"
    assert validate_json(bad, "video-generation.schema.json")
    bad = copy.deepcopy(video)
    bad["prompt_components"].pop("references")
    assert validate_json(bad, "video-generation.schema.json")

    # Review
    review = load_json(SCHEMA_VALID_INSTANCES["review.schema.json"])
    bad = copy.deepcopy(review)
    bad["visual_check"]["motion_quality"] = "ok"
    assert validate_json(bad, "review.schema.json")
    bad = copy.deepcopy(review)
    bad["technical_check"]["resolution"] = "1080p"
    assert validate_json(bad, "review.schema.json")

    # Quality report
    qr = load_json(SCHEMA_VALID_INSTANCES["quality-report.schema.json"])
    bad = copy.deepcopy(qr)
    bad["status"] = "unknown"
    assert validate_json(bad, "quality-report.schema.json")
    bad = copy.deepcopy(qr)
    bad["checks"] = []
    assert validate_json(bad, "quality-report.schema.json")

    # Production plan
    plan = load_json(SCHEMA_VALID_INSTANCES["production-plan.schema.json"])
    bad = copy.deepcopy(plan)
    bad["tasks"][0].pop("dependencies")
    assert validate_json(bad, "production-plan.schema.json")
    bad = copy.deepcopy(plan)
    bad["tasks"][0]["approval_required"] = "yes"
    assert validate_json(bad, "production-plan.schema.json")

    # Production report
    report = load_json(SCHEMA_VALID_INSTANCES["production-report.schema.json"])
    bad = copy.deepcopy(report)
    bad["status"] = "done"
    assert validate_json(bad, "production-report.schema.json")
    bad = copy.deepcopy(report)
    bad["task_results"][0].pop("skill")
    assert validate_json(bad, "production-report.schema.json")

    # Registry
    reg = load_json(SCHEMA_VALID_INSTANCES["skill-registry.schema.json"])
    bad = copy.deepcopy(reg)
    bad["skills"][0].pop("output_schemas")
    assert validate_json(bad, "skill-registry.schema.json")
    bad = copy.deepcopy(reg)
    bad["skills"][0]["approval"] = "yes"
    assert validate_json(bad, "skill-registry.schema.json")

    # Error, task
    error = load_json(SCHEMA_VALID_INSTANCES["error.schema.json"])
    bad = copy.deepcopy(error)
    bad["error"]["code"] = "SOMETHING_BROKE"
    assert validate_json(bad, "error.schema.json")
    task = load_json(SCHEMA_VALID_INSTANCES["task.schema.json"])
    bad = copy.deepcopy(task)
    bad["status"] = "done"
    assert validate_json(bad, "task.schema.json")


def test_templates_inventory_and_validation():
    for name in DESIGN_TEMPLATE_FILES:
        assert (TEMPLATES_DIR / name).exists(), f"missing design template {name}"
    for name in SHARED_JSON_TEMPLATES:
        path = TEMPLATES_DIR / name
        assert path.exists(), f"missing JSON template {name}"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict) and data
        errors = validate_json(data, TEMPLATE_SCHEMAS[name])
        assert not errors, f"template {name} invalid against {TEMPLATE_SCHEMAS[name]}:\n{format_errors(errors)}"
    for name in SHARED_MARKDOWN_TEMPLATES:
        path = TEMPLATES_DIR / name
        assert path.exists(), f"missing markdown template {name}"
        text = path.read_text(encoding="utf-8")
        assert text.lstrip().startswith("#"), f"{name} must be markdown with a heading"
        assert len(text) > 200, f"{name} is too thin"


@pytest.mark.parametrize("name", REFERENCE_FILES)
def test_shared_references_are_present_and_substantive(name):
    path = REFERENCES_DIR / name
    assert path.exists(), f"missing reference {name}"
    text = path.read_text(encoding="utf-8")
    assert len(text) > 800, f"{name} is unexpectedly short ({len(text)} chars)"
    headings = [line for line in text.splitlines() if line.startswith("#")]
    assert len(headings) >= 3, f"{name} should have structured headings"
    assert path.stat().st_size > 0

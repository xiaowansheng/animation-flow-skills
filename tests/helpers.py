"""Shared helpers for the AnimFlow Skills test suite."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SCHEMAS_DIR = ROOT / "shared" / "schemas"
TEMPLATES_DIR = ROOT / "shared" / "templates"
REFERENCES_DIR = ROOT / "shared" / "references"
EXAMPLES_DIR = ROOT / "shared" / "examples"
TESTS_DIR = ROOT / "tests"

MASTER_SKILL = "animflow-orchestrator"

SKILL_PACKS = {
    # Specialized skills in design workflow order
    "idea-development": "creative",
    "story-writing": "creative",
    "script-writing": "creative",
    "storyboard-generation": "storyboard",
    "shot-planning": "storyboard",
    "character-design": "character",
    "character-consistency": "character",
    "scene-design": "scene",
    "image-generation": "production",
    "animation-planning": "animation",
    "video-generation": "production",
    "video-review-and-export": "production",
    MASTER_SKILL: "master",
}
SKILLS = [s for s in SKILL_PACKS if s != MASTER_SKILL]
ALL_SKILLS = [MASTER_SKILL, *SKILLS]

SKILL_SCHEMAS = {
    "idea-development": "idea.schema.json",
    "story-writing": "story.schema.json",
    "script-writing": "script.schema.json",
    "storyboard-generation": "storyboard.schema.json",
    "shot-planning": "shot.schema.json",
    "character-design": "character.schema.json",
    "character-consistency": "character-consistency.schema.json",
    "scene-design": "scene.schema.json",
    "animation-planning": "animation.schema.json",
    "image-generation": "image-generation.schema.json",
    "video-generation": "video-generation.schema.json",
    "video-review-and-export": "review.schema.json",
    MASTER_SKILL: "production-plan.schema.json",
}
MASTER_SCHEMAS = ["production-plan.schema.json", "production-report.schema.json"]

SKILL_EXAMPLES = {
    "idea-development": "examples/example-idea.json",
    "story-writing": "examples/example-story.json",
    "script-writing": "examples/example-script.json",
    "storyboard-generation": "examples/example-storyboard.json",
    "shot-planning": "examples/example-shot-plan.json",
    "character-design": "examples/example-character-cat.json",
    "character-consistency": "examples/example-consistency-cat.json",
    "scene-design": "examples/example-scene-forest.json",
    "animation-planning": "examples/example-animation-plan.json",
    "image-generation": "examples/example-image-generation-cat.json",
    "video-generation": "examples/example-video-generation-shot-001.json",
    "video-review-and-export": "examples/example-review.json",
    MASTER_SKILL: "examples/full-animation-project.md",
}
MASTER_EXAMPLES = [
    "examples/full-animation-project.md",
    "examples/character-only-project.md",
    "examples/storyboard-only-project.md",
]
MASTER_REFERENCES = [
    "references/skill-registry.md",
    "references/orchestration-rules.md",
    "references/production-pipeline.md",
    "references/quality-gates.md",
    "references/revision-rules.md",
]
MASTER_TEMPLATES = [
    "templates/production-plan.json",
    "templates/production-report.json",
]

REQUIRED_INPUTS = {
    "idea-development": ["user_idea"],
    "story-writing": ["idea"],
    "script-writing": ["story"],
    "storyboard-generation": ["script"],
    "shot-planning": ["storyboard", "shot_description"],
    "character-design": ["character_description"],
    "character-consistency": ["character_profile", "target_shot"],
    "scene-design": ["scene_description"],
    "animation-planning": ["storyboard", "shot_plan"],
    "image-generation": ["image_purpose", "visual_description"],
    "video-generation": ["shot_plan", "animation_plan"],
    "video-review-and-export": ["video_assets"],
    MASTER_SKILL: ["user_request"],
}

OUTPUT_OBJECTS = {
    "idea-development": ["idea"],
    "story-writing": ["story"],
    "script-writing": ["script"],
    "storyboard-generation": ["storyboard"],
    "shot-planning": ["shot_plan"],
    "character-design": ["character_profile"],
    "character-consistency": ["consistency_constraints"],
    "scene-design": ["scene_profile"],
    "animation-planning": ["animation_plan"],
    "image-generation": ["image_generation"],
    "video-generation": ["video_generation"],
    "video-review-and-export": ["review_report"],
    MASTER_SKILL: ["production_plan", "production_report"],
}

ERROR_CODES = {
    "INVALID_INPUT",
    "MISSING_CONTEXT",
    "INVALID_REFERENCE",
    "SCHEMA_ERROR",
    "CONSTRAINT_CONFLICT",
    "GENERATION_FAILED",
    "QUALITY_FAILED",
    "UNSUPPORTED_CAPABILITY",
}

STANDARD_SECTIONS = [
    "Purpose",
    "When to Use",
    "When Not to Use",
    "Required Inputs",
    "Optional Inputs",
    "Execution Workflow",
    "Output Specification",
    "Quality Checklist",
    "Error Handling",
    "Examples",
    "References",
]

TEST_TYPES = {"task", "schema", "quality", "constraint", "input", "regression"}
REQUIRED_CASE_TYPES = {"task", "schema", "quality", "constraint", "input"}

DESIGN_TEMPLATE_FILES = [
    "creative-brief.md",
    "story-template.md",
    "script-template.md",
    "storyboard-template.md",
    "character-profile.json",
    "scene-profile.json",
    "shot-template.json",
    "animation-plan.json",
]

SHARED_JSON_TEMPLATES = [
    "project-template.json",
    "asset-template.json",
    "idea-template.json",
    "story-template.json",
    "script-template.json",
    "storyboard-template.json",
    "shot-template.json",
    "character-profile.json",
    "character-consistency-template.json",
    "scene-profile.json",
    "image-generation-template.json",
    "animation-plan.json",
    "video-generation-template.json",
    "review-template.json",
    "quality-report-template.json",
]

SHARED_MARKDOWN_TEMPLATES = [
    "creative-brief.md",
    "story-template.md",
    "script-template.md",
    "storyboard-template.md",
]

REFERENCE_FILES = [
    "animation-principles.md",
    "visual-storytelling.md",
    "cinematography.md",
    "character-design.md",
    "environment-design.md",
    "color-theory.md",
    "animation-timing.md",
    "visual-consistency.md",
]

ALL_SCHEMA_FILES = [
    "project.schema.json",
    "asset.schema.json",
    "task.schema.json",
    "error.schema.json",
    "idea.schema.json",
    "story.schema.json",
    "script.schema.json",
    "storyboard.schema.json",
    "shot.schema.json",
    "character.schema.json",
    "character-consistency.schema.json",
    "scene.schema.json",
    "animation.schema.json",
    "image-generation.schema.json",
    "video-generation.schema.json",
    "review.schema.json",
    "quality-report.schema.json",
    "production-plan.schema.json",
    "production-report.schema.json",
    "skill-registry.schema.json",
]

PROTOCOL_EXAMPLES = {
    "asset-example.json": "asset.schema.json",
    "task-example.json": "task.schema.json",
    "error-example.json": "error.schema.json",
    "character-core-example.json": "character.schema.json",
    "scene-core-example.json": "scene.schema.json",
    "shot-core-example.json": "shot.schema.json",
    "animation-property-example.json": "animation.schema.json",
    "quality-report-example.json": "quality-report.schema.json",
}

# Schema -> a known-valid instance used for negative "remove required field" tests.
SCHEMA_VALID_INSTANCES = {
    "project.schema.json": EXAMPLES_DIR / "little-cat-animation" / "project.json",
    "asset.schema.json": EXAMPLES_DIR / "protocol" / "asset-example.json",
    "task.schema.json": EXAMPLES_DIR / "protocol" / "task-example.json",
    "error.schema.json": EXAMPLES_DIR / "protocol" / "error-example.json",
    "quality-report.schema.json": EXAMPLES_DIR / "protocol" / "quality-report-example.json",
    "production-plan.schema.json": EXAMPLES_DIR / "little-cat-animation" / "master" / "production-plan.json",
    "production-report.schema.json": EXAMPLES_DIR / "little-cat-animation" / "master" / "production-report.json",
    "skill-registry.schema.json": ROOT / "shared" / "skill-registry.json",
    **{SKILL_SCHEMAS[s]: ROOT / "skills" / SKILL_PACKS[s] / s / SKILL_EXAMPLES[s] for s in SKILLS},
}

FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", re.S)


def load_json(path) -> object:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def parse_frontmatter(path):
    text = Path(path).read_text(encoding="utf-8")
    match = FM_RE.match(text)
    if not match:
        raise AssertionError(f"Missing YAML frontmatter in {path}")
    data = yaml.safe_load(match.group(1)) or {}
    return data, match.group(2)


@lru_cache(maxsize=None)
def load_schema(name: str) -> dict:
    return load_json(SCHEMAS_DIR / name)


@lru_cache(maxsize=None)
def validator_for(name: str) -> Draft202012Validator:
    return Draft202012Validator(load_schema(name))


def validate_json(instance, schema_name: str):
    errors = list(validator_for(schema_name).iter_errors(instance))
    return sorted(errors, key=lambda e: (list(map(str, e.path)), e.message))


def format_errors(errors) -> str:
    lines = []
    for err in errors:
        path = "/".join(str(p) for p in err.path) or "<root>"
        lines.append(f"{path}: {err.message}")
    return "\n".join(lines)


def skill_dir(skill: str) -> Path:
    return SKILLS_DIR / SKILL_PACKS[skill] / skill


def skill_md_path(skill: str) -> Path:
    return skill_dir(skill) / "SKILL.md"


def section_text(body: str, heading: str) -> str | None:
    match = re.search(rf"^##\s+{re.escape(heading)}\s*$", body, re.M)
    if not match:
        return None
    rest = body[match.end():]
    nxt = re.search(r"^##\s+", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def markdown_links(text: str):
    """Return raw link targets from Markdown links/images."""
    return re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)


def case_files(skill: str):
    return sorted((TESTS_DIR / "skills" / skill).glob("*.md"))


def body_checks(text: str):
    return re.findall(r"^\s*-\s*\[[ xX]\]\s+.+$", text, re.M)

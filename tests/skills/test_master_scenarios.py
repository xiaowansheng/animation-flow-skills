"""Master Skill scenario tests (10 required scenarios)."""
from __future__ import annotations

import json

from tests.helpers import (
    ALL_SKILLS,
    ERROR_CODES,
    MASTER_SKILL,
    OUTPUT_OBJECTS,
    ROOT,
    SKILLS,
    TEST_TYPES,
    body_checks,
    format_errors,
    load_json,
    parse_frontmatter,
    section_text,
    validate_json,
)

MASTER_DIR = ROOT / "tests" / "skills" / MASTER_SKILL
REQUIRED_SCENARIO_FILES = {
    "only-story.md",
    "only-character.md",
    "only-storyboard.md",
    "full-animation-production.md",
    "existing-project-continuation.md",
    "character-revision.md",
    "skill-failure.md",
    "approval-skip.md",
    "style-change.md",
    "video-review-only.md",
}


def master_cases():
    return [(p, *parse_frontmatter(p)) for p in sorted(MASTER_DIR.glob("*.md"))]


def test_master_has_ten_required_scenarios():
    files = {p.name for p in MASTER_DIR.glob("*.md")}
    assert REQUIRED_SCENARIO_FILES.issubset(files), f"missing scenarios: {REQUIRED_SCENARIO_FILES - files}"
    assert len(files) >= 10
    case_ids = [fm["case_id"] for _p, fm, _b in master_cases()]
    assert len(case_ids) == len(set(case_ids))


def test_master_scenario_cases_structure_and_routing():
    for path, fm, body in master_cases():
        assert fm["skill"] == MASTER_SKILL
        assert fm["case_id"] == f"{MASTER_SKILL}--{path.stem}"
        assert isinstance(fm["description"], str) and len(fm["description"]) >= 10
        types = fm["types"]
        assert isinstance(types, list) and types and set(types).issubset(TEST_TYPES)

        inp = fm["input"]
        assert isinstance(inp, dict)
        assert isinstance(inp.get("user_request"), str) and inp["user_request"].strip()
        assert isinstance(fm.get("expected"), dict)

        for heading in ("Scenario", "Input (reference)", "Expected Behavior", "Evaluation Checks"):
            text = section_text(body, heading)
            assert text is not None and text.strip(), f"{path.name}: missing section {heading}"
        assert len(body_checks(section_text(body, "Evaluation Checks") or "")) >= 3

        expected = fm["expected"]
        assert expected["status"] == "completed"
        assert expected["schema"] == "production-plan.schema.json"

        selected = expected["selected_skills"]
        excluded = expected["excluded_skills"]
        assert isinstance(selected, list) and selected
        assert len(selected) == len(set(selected))
        assert set(selected).issubset(set(SKILLS))
        assert set(excluded).issubset(set(SKILLS))
        assert set(selected).isdisjoint(set(excluded))
        assert set(selected) | set(excluded) == set(SKILLS), (
            f"{path.name}: selected+excluded must cover all 12 specialized skills"
        )

        approval_skills = expected["approval_skills"]
        assert isinstance(approval_skills, list)
        assert set(approval_skills).issubset(set(selected))
        levels = expected.get("approval_levels", [])
        assert set(levels).issubset({"P0", "P1", "P2", "P3"})

        for reuse in expected.get("must_reuse", []):
            assert reuse in json.dumps(inp), f"{path.name}: must_reuse {reuse} not present in input"


def test_master_approval_rules_in_scenarios():
    registry = {e["name"]: e for e in load_json(ROOT / "shared" / "skill-registry.json")["skills"]}
    for path, fm, _body in master_cases():
        expected = fm["expected"]
        for skill in expected["approval_skills"]:
            assert registry[skill]["approval"] is True, (
                f"{path.name}: approval skill {skill} is not marked approval:true in registry"
            )
        if expected.get("approval_policy_applied") == "skip_approved":
            assert expected["approval_skills"] == []
            assert set(expected["skipped_gates"]) == {"P0", "P1", "P2", "P3"}


def test_master_revision_and_failure_scenarios():
    for path, fm, _body in master_cases():
        expected = fm["expected"]
        if "revision_scope" in expected:
            assert expected["revision_scope"] == expected["selected_skills"]
            assert set(expected["preserve_skills"]).isdisjoint(expected["selected_skills"])
        if "failure_handling" in expected:
            fh = expected["failure_handling"]
            assert fh["failed_skill"] in expected["selected_skills"]
            assert fh["error_code"] in ERROR_CODES
            assert fh["preserve_completed_upstream"] is True
            assert fh["do_not_fabricate_success"] is True
            assert set(fh["block_downstream"]).issubset(set(expected["selected_skills"]))
            assert fh["report_status"] in {"needs_review", "failed", "partial"}


def test_master_expected_plan_output_validates_and_matches_full_scenario():
    expected_path = MASTER_DIR / "expected-output.json"
    assert expected_path.exists()
    plan = load_json(expected_path)
    errors = validate_json(plan, "production-plan.schema.json")
    assert not errors, f"master expected-output.json invalid:\n{format_errors(errors)}"

    full = next(
        fm for p, fm, _b in master_cases() if p.name == "full-animation-production.md"
    )
    expected = full["expected"]
    assert expected["expected_output"] == "expected-output.json"
    assert expected["expected_task_count"] == len(plan["tasks"]) == 12
    skills = [t["skill"] for t in plan["tasks"]]
    assert sorted(skills) == sorted(SKILLS)

    task_ids = [t["task_id"] for t in plan["tasks"]]
    assert len(task_ids) == len(set(task_ids))
    seen = set()
    for task in plan["tasks"]:
        for dep in task["dependencies"]:
            assert dep in task_ids, f"{task['task_id']}: unknown dependency {dep}"
            assert dep in seen, f"{task['task_id']}: dependency {dep} must be planned earlier (DAG order)"
        seen.add(task["task_id"])
        assert task["outputs"]
        assert isinstance(task["approval_required"], bool)
        assert task["purpose"].strip()

    # All 12 output names map to each skill's declared outputs
    for task in plan["tasks"]:
        assert task["outputs"] == OUTPUT_OBJECTS[task["skill"]]

    # Required parallel pair appears in the same parallel group
    for pair in expected.get("parallel_pairs", []):
        a, b = pair
        group_a = next(t.get("parallel_group") for t in plan["tasks"] if t["skill"] == a)
        group_b = next(t.get("parallel_group") for t in plan["tasks"] if t["skill"] == b)
        assert group_a == group_b and group_a

    # All plan tasks are covered by parallel groups
    grouped = {tid for group in plan["parallel_groups"] for tid in group}
    assert set(task_ids).issubset(grouped)

    # Gate coverage for full production
    gates = {g["gate"]: set(g["skills"]) for g in plan["approval_gates"]}
    assert set(gates) == {"P0", "P1", "P2", "P3"}
    for task in plan["tasks"]:
        if task["approval_required"]:
            level = task["approval_level"]
            assert task["skill"] in gates[level], f"{task['skill']} not covered by gate {level}"
    for skill in expected["approval_skills"]:
        assert any(skill in skills_set for skills_set in gates.values())
        task = next(t for t in plan["tasks"] if t["skill"] == skill)
        assert task["approval_required"] is True


def test_master_case_outputs_reference_valid_artifacts():
    for path, fm, _body in master_cases():
        out = fm["expected"].get("expected_output")
        if not out:
            continue
        out_path = path.parent / out
        assert out_path.exists(), f"{path.name}: missing expected_output {out}"
        data = load_json(out_path)
        errors = validate_json(data, fm["expected"]["schema"])
        assert not errors, f"{path.name}: expected output invalid:\n{format_errors(errors)}"

    # Every case's expected_output reference (if any) is unique/valid
    referenced = [fm["expected"].get("expected_output") for _p, fm, _b in master_cases() if fm["expected"].get("expected_output")]
    assert referenced == ["expected-output.json"]

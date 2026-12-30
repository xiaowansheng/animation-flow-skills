"""Per-skill test case validation (60 cases across 12 skills)."""
from __future__ import annotations

import pytest

from tests.helpers import (
    ERROR_CODES,
    REQUIRED_CASE_TYPES,
    REQUIRED_INPUTS,
    ROOT,
    SKILL_EXAMPLES,
    SKILL_SCHEMAS,
    SKILLS,
    TEST_TYPES,
    body_checks,
    case_files,
    format_errors,
    load_json,
    parse_frontmatter,
    section_text,
    skill_dir,
    validate_json,
)


def iter_cases():
    for skill in SKILLS:
        for path in case_files(skill):
            fm, body = parse_frontmatter(path)
            yield skill, path, fm, body


@pytest.mark.parametrize("skill", SKILLS)
def test_each_skill_has_cases_and_expected_output(skill):
    files = case_files(skill)
    assert len(files) >= 5, f"{skill}: expected at least 5 .md cases, found {len(files)}"
    expected = ROOT / "tests" / "skills" / skill / "expected-output.json"
    assert expected.exists(), f"{skill}: missing expected-output.json"
    schema_name = SKILL_SCHEMAS[skill]
    data = load_json(expected)
    errors = validate_json(data, schema_name)
    assert not errors, f"{skill}/expected-output.json invalid:\n{format_errors(errors)}"

    # primary expected-output must stay in sync with the canonical skill example
    canonical = load_json(skill_dir(skill) / SKILL_EXAMPLES[skill])
    assert data == canonical, f"{skill}: expected-output.json drifted from {SKILL_EXAMPLES[skill]}"


@pytest.mark.parametrize("skill", SKILLS)
def test_cases_structure_and_expectations(skill):
    files = case_files(skill)
    schema_name = SKILL_SCHEMAS[skill]
    all_types = set()
    completed_count = 0
    failed_count = 0
    has_expected_output = False

    for path in files:
        fm, body = parse_frontmatter(path)
        assert fm.get("case_id"), f"{path}: missing case_id"
        assert fm["case_id"] == f"{skill}--{path.stem}", f"{path}: unexpected case_id {fm['case_id']}"
        assert fm.get("skill") == skill, f"{path}: skill mismatch"
        assert isinstance(fm.get("description"), str) and len(fm["description"]) >= 10

        types = fm.get("types")
        assert isinstance(types, list) and types, f"{path}: types must be a non-empty list"
        assert len(types) == len(set(types)), f"{path}: duplicate types"
        assert set(types).issubset(TEST_TYPES), f"{path}: unknown types {set(types) - TEST_TYPES}"
        all_types.update(types)

        inp = fm.get("input")
        assert isinstance(inp, dict) and inp, f"{path}: input must be a non-empty mapping"
        expected = fm.get("expected")
        assert isinstance(expected, dict), f"{path}: expected must be a mapping"

        # human-readable sections
        for heading in ("Scenario", "Input (reference)", "Expected Behavior", "Evaluation Checks"):
            text = section_text(body, heading)
            assert text is not None and text.strip(), f"{path}: missing/empty section {heading}"
        checks = body_checks(section_text(body, "Evaluation Checks") or "")
        assert len(checks) >= 3, f"{path}: expected at least 3 evaluation checks, got {len(checks)}"

        status = expected.get("status")
        assert status in {"completed", "failed"}, f"{path}: invalid expected.status {status}"

        if status == "completed":
            completed_count += 1
            assert expected.get("schema") == schema_name, f"{path}: expected schema {schema_name}"
            must_include = expected.get("must_include")
            assert isinstance(must_include, list) and must_include
            assert all(isinstance(k, str) and k for k in must_include)

            out_name = expected.get("expected_output")
            if out_name:
                has_expected_output = True
                assert out_name == "expected-output.json", f"{path}: only expected-output.json is canonical"
                out_path = path.parent / out_name
                assert out_path.exists()
                out_data = load_json(out_path)
                errors = validate_json(out_data, schema_name)
                assert not errors, f"{path}: expected-output invalid:\n{format_errors(errors)}"
                for field in must_include:
                    assert field in out_data, f"{path}: must_include field '{field}' missing in {out_name}"

            # positive cases must supply every required input for the skill
            for required_input in REQUIRED_INPUTS[skill]:
                assert required_input in inp, (
                    f"{path}: completed case missing required input '{required_input}'"
                )
        else:
            failed_count += 1
            code = expected.get("error_code")
            assert code in ERROR_CODES, f"{path}: invalid error_code {code}"
            assert isinstance(expected.get("recoverable"), bool), f"{path}: recoverable must be bool"
            details = expected.get("details_include")
            assert isinstance(details, list) and details, f"{path}: details_include required"
            assert all(isinstance(d, str) and d for d in details)

    assert completed_count >= 3, f"{skill}: expected at least 3 completed cases"
    assert failed_count >= 1, f"{skill}: expected at least 1 failed/error case"
    assert has_expected_output, f"{skill}: no case references expected-output.json"
    assert REQUIRED_CASE_TYPES.issubset(all_types), (
        f"{skill}: missing required case types {REQUIRED_CASE_TYPES - all_types}"
    )
    assert "regression" in all_types, f"{skill}: no regression case tagged"


def test_case_ids_globally_unique():
    ids = []
    for _skill, path, fm, _body in iter_cases():
        ids.append(fm["case_id"])
    duplicates = {i for i in ids if ids.count(i) > 1}
    assert not duplicates, f"duplicate case_ids: {duplicates}"
    assert len(ids) >= 60, f"expected at least 60 cases (12 x 5), found {len(ids)}"


def test_test_types_globally_covered():
    all_types = set()
    for _skill, _path, fm, _body in iter_cases():
        all_types.update(fm["types"])
    assert TEST_TYPES.issubset(all_types), f"missing test types: {TEST_TYPES - all_types}"


@pytest.mark.parametrize("skill", SKILLS)
def test_design_required_case_categories_present(skill):
    """Design §12.2: standard, minimal, missing optional, incomplete and constraint/error cases."""
    files = case_files(skill)
    names = {p.name for p in files}
    assert "minimal-input.md" in names, f"{skill}: missing minimal-input case"
    assert "missing-optional.md" in names, f"{skill}: missing missing-optional case"

    statuses = []
    types = set()
    for path in files:
        fm, _ = parse_frontmatter(path)
        statuses.append(fm["expected"]["status"])
        types.update(fm["types"])
    assert statuses.count("completed") >= 4, f"{skill}: standard/minimal/variation cases missing"
    assert statuses.count("failed") >= 1, f"{skill}: missing incomplete/error case"
    assert "constraint" in types, f"{skill}: missing constraint/exception case"
    assert len(files) >= 7, f"{skill}: expected at least 7 cases covering design §12.2 categories"

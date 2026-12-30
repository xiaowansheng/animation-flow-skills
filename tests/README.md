# AnimFlow Skills Test Suite

This directory contains the automated quality gate for the Master Skill, 12 specialized skills,
Skill Registry, shared schemas and integration scenarios.

## Layout

```text
tests/
├── metadata/     # 13 skill metadata/frontmatter, registry, links, error codes, Master files
├── schemas/      # 20 Draft 2020-12 schemas, positive/negative cases, templates, references
├── skills/       # 84 specialized cases + expected outputs + 10 Master scenarios
└── integration/  # 3 integration scenarios + fixtures
```

## Running

```bash
python3 -m pytest -q
```

Layered runs:

```bash
python3 -m pytest tests/metadata -q
python3 -m pytest tests/schemas -q
python3 -m pytest tests/skills -q
python3 -m pytest tests/integration -q
```

## Specialized Skill Case Format

Every specialized skill has seven `.md` files under `tests/skills/<skill>/` plus one
`expected-output.json`:

```markdown
---
case_id: character-design--basic-character
skill: character-design
types: [task, schema, quality, regression]
description: Design the protagonist Little Cat for the 2D short.
input:
  character_description: A small orange cat with a white chest and a small red scarf.
  visual_style: 2D cartoon
expected:
  status: completed
  schema: character.schema.json
  must_include: [character_id, appearance, identity_constraints]
  expected_output: expected-output.json
---
```

Positive cases must include every required input; expected outputs must validate against the
skill's schema. Negative cases declare `expected.error_code` from the eight unified codes,
`recoverable` and `details_include`. Each skill covers `task`, `schema`, `quality`, `constraint`,
`input` and `regression` types.

For image-generation and video-generation, examples and expected outputs include the nine
`prompt_components` (subject, action, environment, composition, camera, lighting, style,
constraints, references).

## Master Scenario Format

`tests/skills/animflow-orchestrator/` contains 10+ Master scenarios covering:

1. story only
2. character only
3. storyboard only (existing script)
4. full animation production
5. existing-project continuation
6. character revision (incremental re-execution)
7. skill failure handling
8. user skips approvals
9. visual style change
10. video review only

Each case declares `selected_skills`, `excluded_skills`, `approval_skills`, approval levels and
where relevant `must_reuse`, `parallel_pairs`, `revision_scope`, `preserve_skills`,
`failure_handling` or `skipped_gates`. `expected-output.json` is a schema-valid 12-task full
production plan. `test_master_scenarios.py` verifies minimal skill selection, dependency DAG,
approval flags, parallel groups, revision scope, failure behavior and expected plan validity.

## Integration Scenarios (3)

| Scenario | Location | What is verified |
| --- | --- | --- |
| Full Little Cat pipeline (Master + 12 skills) | `shared/examples/little-cat-animation/` | 12 workflow steps + Master plan/report, schema validity, 720 frames @ 24 fps, ID/reference consistency, animation bounds, prompt components, review/export |
| Character-only project | `tests/integration/fixtures/character-only-project/` | Minimal single-task plan (`character-design`), P1 approval, profile, quality report and production report |
| Storyboard-only project | `tests/integration/fixtures/storyboard-only-project/` | Existing script reuse, 2-task storyboard → shot planning plan, P2 approval, 6 shots/720 frames, continuity chain, reports |

> Note: binary images/videos are represented by asset IDs and URIs only. Tests validate structured
> data contracts, not rendered media.

## Evaluation Dimensions

| Dimension | Checked by |
| --- | --- |
| Accuracy | Scenario + evaluation checks in per-skill and Master cases |
| Completeness | Required fields, `must_include`, workflow/step coverage |
| Consistency | Shared IDs, registry sync, integration fixtures |
| Schema Validity | `tests/schemas`, every example/expected-output/fixture/artifact |
| Constraint Compliance | Constraint-tagged cases, frame/time math, approval/revision expectations |
| Reusability | Variation cases across genres, audiences, species, ratios, styles and partial flows |

# Contributing to AnimFlow Skills

Thank you for improving the library. Every contribution must keep skills independent, model-agnostic, discoverable through the Skill Registry and machine-verifiable.

## Ground Rules

1. Follow `docs/design.md` (Master + Specialized Skills architecture) and the standard `SKILL.md` format.
2. Use lowercase kebab-case names describing the task, never a model or vendor.
3. Keep inputs, outputs and quality checks explicit; never hide key data only in prose.
4. Time in production artifacts uses integer frames (`duration_frames` / `fps`); do not store floating seconds as the core timing unit for keyframes/shots.
5. Use stable IDs and asset references instead of copying binary content.
6. Every structured output should carry `schema_version` and a stable ID.
7. Do not bind a skill to one LLM, image model, video model or software tool.
8. Every skill change must update `shared/skill-registry.json`, examples, tests and docs together.
9. Keep the standard installable root [`SKILL.md`](SKILL.md) routing map and bundled-resource links up to date when adding or renaming skills.

## Adding or Editing a Skill

1. Place specialized skills under `skills/<category>/<skill-name>/SKILL.md`; the Master Skill lives at `skills/master/animflow-orchestrator/`.
2. Required frontmatter fields:

```yaml
---
name: skill-name
description: >
  One or two sentences describing the task capability.
version: 1.0.0
category: creative   # master | creative | storyboard | character | scene | animation | production
tags:
  - tag
inputs:
  - input_name
outputs:
  - output_name
dependencies: []     # registered skill names; must be acyclic
---
```

3. Include all standard sections in order:
   `Purpose`, `When to Use`, `When Not to Use`, `Required Inputs`, `Optional Inputs`,
   `Execution Workflow`, `Output Specification`, `Quality Checklist`, `Error Handling`,
   `Examples`, `References`.
4. Link every output schema in `shared/schemas/` from `Output Specification`, and provide a
   schema-valid example under `examples/`.
5. Include an Error Handling table using the unified error codes only.
6. Explain in `References` when each reference should be read. Put professional depth in
   `shared/references/` (or the skill's own `references/` for Master/craft-heavy skills), not all
   inside `SKILL.md`.
7. Register the skill in `shared/skill-registry.json` with:
   `name`, `version`, `category`, `description`, `path`, `inputs`, `outputs`, `dependencies`,
   `tags`, `approval`, `output_schemas` (output name → schema path).
8. Version with semantic versioning: MAJOR for incompatible I/O changes, MINOR for added optional
   fields/capability, PATCH for clarifications/examples.

## Master Skill Changes

The Master Skill (`animflow-orchestrator`) coordinates rather than performing specialized craft
work. When changing it:

- keep `skills/master/animflow-orchestrator/references/` (registry, orchestration rules,
  pipeline, quality gates, revision rules) in sync;
- keep templates `templates/production-plan.json` and `templates/production-report.json`
  schema-valid;
- update the 10+ Master scenario cases in `tests/skills/animflow-orchestrator/` when selection,
  approval, parallelization, failure or revision rules change;
- never fabricate approvals or successful outputs on failure.

## Schemas and Examples

- Schemas use JSON Schema Draft 2020-12 and live in `shared/schemas/`.
- Every schema defines a `schema_version` property; examples use `"1.0.0"`.
- Allow `additionalProperties` for future extension unless there is a safety reason not to.
- Keep required fields meaningful; mark optional inputs and outputs as optional.
- Image/video generation outputs should populate `prompt_components` with all nine dimensions:
  `subject`, `action`, `environment`, `composition`, `camera`, `lighting`, `style`,
  `constraints`, `references`.
- Every schema change requires updating affected examples, templates, expected outputs and
  integration fixtures.

## Test Cases

### Specialized skills

Each specialized skill keeps at least 5 Markdown test cases under `tests/skills/<skill>/` plus a
schema-valid `expected-output.json`. Cases are Markdown with YAML frontmatter:

```markdown
---
case_id: skill-name--basic
skill: skill-name
types: [task, schema, quality, regression]
description: Short scenario summary.
input:
  required_input: "..."
expected:
  status: completed
  schema: output.schema.json
  expected_output: expected-output.json
  must_include: [field_one, field_two]
---
```

For a negative/error case:

```yaml
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include: [required_input]
```

Coverage expectations per skill:

- at least one case of each type: `task`, `schema`, `quality`, `constraint`, `input`
- `regression` represented in the suite
- at least one completed case with a schema-valid expected output
- at least one failure or constraint-conflict case using a valid unified error code

### Master Skill

Keep at least 10 scenario cases under `tests/skills/animflow-orchestrator/` covering:
story-only, character-only, storyboard-only, full animation, existing-project continuation,
character revision, skill failure, approval skip, style change and video-review-only. Each case
declares `selected_skills`, `excluded_skills`, `approval_skills`, revision/failure expectations
and evaluation checks.

### Integration

Keep at least 3 integration scenarios (full pipeline, character-only, storyboard-only) under
`tests/integration/`, validating every fixture against schemas and cross-artifact consistency.

## Running Tests

```bash
python3 -m pytest -q
python3 -m pytest tests/metadata tests/schemas tests/skills tests/integration -q
```

## Pull Request Checklist

- [ ] `SKILL.md` frontmatter (including `dependencies`) and all standard sections are valid.
- [ ] `shared/skill-registry.json` is updated and passes registry tests.
- [ ] Every changed skill has an updated example JSON/Markdown that validates.
- [ ] Required test cases exist (5+ specialized cases / 10+ Master scenarios / 3+ integration scenarios as applicable).
- [ ] `SKILL_INDEX.md` and `CHANGELOG.md` are updated when skills or public contracts change.
- [ ] `python3 -m pytest -q` passes with no failures.

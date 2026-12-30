---
name: animflow-orchestrator
description: >
  Master animation production director that understands requests, plans tasks,
  selects specialized skills from the shared registry, manages dependencies and
  approvals, validates outputs, plans incremental revisions and summarizes delivery.
version: 1.0.0
category: master
tags:
  - master
  - orchestration
  - production-planning
  - skill-routing
  - quality-gates
  - animation
inputs:
  - user_request
  - project_context
  - existing_assets
  - approval_policy
outputs:
  - production_plan
  - production_report
dependencies: []
---

# AnimFlow Orchestrator (Master Skill)

## Purpose

Act as the single entry point and Animation Production Director for AnimFlow. The Master Skill does not perform specialized craft work itself; it understands the user's goal, discovers specialized skills through the shared registry, plans a minimal dependency-aware production pipeline, coordinates execution through the host Agent, validates schema and context consistency, plans incremental revisions, enforces human approval gates and produces a production report.

Core responsibilities:

1. Understand the request and project goal.
2. Extract style, runtime, technical parameters and constraints.
3. Plan production tasks with dependencies and outputs.
4. Discover and select specialized skills from the registry.
5. Analyze dependencies and parallelizable work.
6. Pass only the relevant structured inputs and outputs between skills.
7. Maintain project context and stable IDs.
8. Validate task outputs and stage quality reports.
9. Plan revisions and re-execution scope when requirements change or a skill fails.
10. Summarize results, quality status, approvals and remaining items for delivery.

## When to Use

- The user asks for an end-to-end animation project or a multi-step animation workflow.
- The request is vague and the right specialized skills must be selected.
- Existing project assets or earlier outputs must be reused without rerunning upstream skills.
- A change request needs impact analysis and incremental re-execution.
- A production plan (`production_plan`) or execution summary (`production_report`) is needed.
- A specialized skill fails and the failure must be recorded and coordinated.

## When Not to Use

- A single specialized task with all inputs ready — call that specialized skill directly.
- The user only asks a craft question covered by one skill (e.g. design a character).
- The task is outside animation production or asks for an unregistered skill.
- The user asks to implement model inference, render farms, UI editors or host runtime services.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `user_request` | string | Yes | Natural-language request describing the desired animation deliverable, change or question. Must be non-empty. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `project_context` | object | `{}` | Existing project state: project metadata, prior outputs, IDs, scripts, storyboards, character/scene profiles, assets, constraints, project FPS/duration, and previous quality reports. |
| `existing_assets` | array of objects/strings | `[]` | Asset IDs/records already available for reuse (character sheets, scenes, scripts, storyboards, videos). |
| `approval_policy` | object | `{}` | Host/user approval configuration, e.g. `{"mode": "standard" | "skip_approved", "allowed_gates": ["P0", "P1", "P2", "P3"]}`. Skipping approvals is recorded, never fabricated. |

## Execution Workflow

1. **Understand.** Read `user_request` and extract objective, deliverable, audience, visual style, runtime/fps/aspect ratio, constraints and any existing project context. Preserve the user's original intent and stable IDs already present.
2. **Analyze.** Inspect `project_context` and `existing_assets` to determine what already exists. Apply the **minimum necessary skills principle**: never rerun `idea-development` or `story-writing` if a script is already provided; never rerun `character-design` if a canonical character profile exists and only consistency is requested.
3. **Plan.** Create a `production_plan` conforming to `production-plan.schema.json`. Every task records `task_id`, `skill`, `purpose`, `inputs`, `outputs`, `dependencies`, `approval_required`, optional `approval_level`, and optional `parallel_group`. Dependencies must reference existing tasks and form a DAG (no cycles).
4. **Select.** Discover skills from [skill-registry.json](../../../shared/skill-registry.json) and the guidance in [references/skill-registry.md](references/skill-registry.md). Use the selection rules:
   - animation story → `idea-development`, `story-writing`
   - animation script → `script-writing` (reuse story context)
   - storyboard → `storyboard-generation`, `shot-planning`
   - character → `character-design`; consistency constraints → `character-consistency`
   - scene → `scene-design`
   - images → `image-generation` (plus `character-design` / `scene-design` when assets are missing)
   - motion plan → `animation-planning`
   - video → `video-generation`; final check/export → `video-review-and-export`
   If the required skill is absent from the registry, return `UNSUPPORTED_CAPABILITY` rather than inventing a skill name.
5. **Execute.** Delegate each task to the selected specialized skill through the host Agent. Pass only task-relevant inputs and upstream references (see §8.3 context passing): a task must not depend on another skill's chat history, only on structured JSON outputs/asset references. Independent tasks may run in parallel; tasks with dependencies must wait.
   - Parallelizable examples: `character-design` and `scene-design`; `character-consistency` and parts of shot planning/visual concept work; independent shot image/video generations.
   - Must wait: script needs story; consistency needs character profile; video generation needs shot, animation and references; final review needs video assets.
6. **Validate.** At each stage verify (a) JSON matches the shared schema, (b) IDs and references resolve, (c) context and constraints remain consistent, (d) the skill's quality checklist/quality report passes. Record a quality report (`quality-report.schema.json` shape) per task result. Stop downstream execution on Critical issues and escalate.
7. **Revise.** When the user changes a requirement or a task fails, perform impact analysis using [references/revision-rules.md](references/revision-rules.md). Produce a minimal `revision_plan` containing only affected tasks. Preserve successful upstream results; never delete completed upstream outputs or fabricate a successful result for a failed skill.
8. **Deliver.** Create a `production_report` conforming to `production-report.schema.json` with task results, outputs, quality summaries, approval records, any revision plan and remaining items. Summarize what was produced, what is pending review, and what changed.

### Human approval gates

| Level | Scope | Typical skills | Policy |
| --- | --- | --- | --- |
| P0 | Idea, story, script | `story-writing`, `script-writing` | Recommended confirmation |
| P1 | Character and visual style | `character-design`, `scene-design` | Recommended confirmation |
| P2 | Storyboard and shots | `storyboard-generation`, `shot-planning` | Recommended confirmation |
| P3 | Final video | `video-review-and-export` | Recommended confirmation |

When the user explicitly authorizes automatic production, the host may skip gates according to `approval_policy`. Record each gate as `approved`, `pending`, `skipped` or `rejected` in the production report. Never mark a gate approved without user/host authorization.

## Output Specification

Output objects: `production_plan`, `production_report`.

Primary schema: [production-plan.schema.json](../../../shared/schemas/production-plan.schema.json)
Secondary schema: [production-report.schema.json](../../../shared/schemas/production-report.schema.json)

### `production_plan`

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `schema_version` | string | No | Protocol version, default `1.0.0`. |
| `plan_id` | string | Yes | Stable plan ID, e.g. `plan_001`. |
| `project_id` | string | Yes | Project ID; reuse existing project ID when continuing. |
| `objective` | string | Yes | One-sentence production objective. |
| `tasks` | array | Yes | Ordered task objects: `task_id`, `skill`, `purpose`, `inputs`, `outputs`, `dependencies`, `approval_required`; optional `approval_level`, `parallel_group`. |
| `parallel_groups` | array | No | Groups of task IDs that may run concurrently. |
| `approval_gates` | array | No | Gate records (`gate`, `skills`, `required`) for P0–P3. |
| `metadata` | object | No | Extended planning notes. |

### `production_report`

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `report_id` / `plan_id` / `project_id` | string | Yes | Traceability IDs. |
| `status` | enum | Yes | `completed`, `needs_review`, `failed`, `partial`, `cancelled`. |
| `summary` | string | No | Human-readable delivery summary. |
| `task_results` | array | Yes | Per-task `task_id`, `skill`, `status`, optional `outputs`, `output_paths`, `quality_report`, `error`. |
| `quality_summary` | object | Yes | `passed`, `status`, `issue_count`, optional counts/details. |
| `approvals` | array | No | Gate records with status (`approved`/`pending`/`skipped`/`rejected`). |
| `revision_plan` | object | No | Affected skills/tasks when revision is triggered. |
| `remaining_items` | array | No | Outstanding actions, open approvals or missing inputs. |
| `metadata` | object | No | Extended report data. |

## Quality Checklist

- [ ] `user_request` is understood and the production objective is explicit.
- [ ] Only the minimum necessary skills are selected; existing assets/upstream outputs are reused.
- [ ] Every selected skill exists in `shared/skill-registry.json` and has a valid path.
- [ ] Task dependencies resolve, form a DAG and respect data dependencies.
- [ ] Parallel groups contain only independent tasks.
- [ ] Approval gates follow P0–P3 rules; skipped approvals are recorded and never forged.
- [ ] Only task-relevant context is passed; no reliance on other skills' chat history.
- [ ] Every task result has schema validation and context consistency checks.
- [ ] Failures are recorded with unified error details; upstream successes are preserved.
- [ ] Revisions target only affected downstream skills (no unnecessary full re-execution).
- [ ] Final production report includes outputs, quality summary, approvals and remaining items.
- [ ] Outputs validate against `production-plan.schema.json` and `production-report.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `INVALID_INPUT` | `user_request` is missing/empty, or technical parameters are invalid. | Return failed status with field details; ask for a concrete request. |
| `MISSING_CONTEXT` | A selected skill needs upstream input/asset that is neither supplied nor produced by a planned task. | Add or request the missing upstream task/context; do not fabricate it. |
| `INVALID_REFERENCE` | Unknown skill, task dependency, asset ID or project ID. | Name the invalid reference and mark task result failed; keep other valid results. |
| `CONSTRAINT_CONFLICT` | User constraints conflict (e.g. runtime, style, approval policy, existing assets). | Explain conflict and propose a plan adjustment; set `recoverable: true`. |
| `UNSUPPORTED_CAPABILITY` | Requested capability or skill is not registered/available in this version. | State the missing skill/capability; do not invent a skill name. |
| `QUALITY_FAILED` | A stage fails its quality gate after retry/repair. | Record failed quality report; block dependent downstream tasks; report remaining items. |
| `SCHEMA_ERROR` | Plan/report or delegated output fails JSON Schema validation. | Reject the invalid artifact, report error and re-plan or repair before delivery. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Full animation project: [full-animation-project.md](examples/full-animation-project.md)
- Character-only project: [character-only-project.md](examples/character-only-project.md)
- Storyboard-only project: [storyboard-only-project.md](examples/storyboard-only-project.md)
- Production plan template: [production-plan.json](templates/production-plan.json)
- Production report template: [production-report.json](templates/production-report.json)

Example invocation:

```json
{
  "user_request": "Create a 30-second 2D animation about a little cat searching for a friend in a forest.",
  "project_context": {"fps": 24, "aspect_ratio": "16:9", "existing_assets": []},
  "approval_policy": {"mode": "standard"}
}
```

Expected output highlights: a `production_plan` with dependency-ordered tasks for the necessary skills, P0–P3 approval gates and parallel groups, followed by a `production_report` summarizing task results, quality status and remaining items.

## References

Read these references when planning, routing, validating or revising work:

- [skill-registry.md](references/skill-registry.md) — read before selecting skills or updating the registry.
- [orchestration-rules.md](references/orchestration-rules.md) — read when applying selection, parallel, approval and context-passing rules.
- [production-pipeline.md](references/production-pipeline.md) — read when planning full or partial production flows.
- [quality-gates.md](references/quality-gates.md) — read when validating task outputs, quality reports and blocking decisions.
- [revision-rules.md](references/revision-rules.md) — read when requirements change or a skill fails and impact analysis is needed.
- Shared registry data: [skill-registry.json](../../../shared/skill-registry.json)

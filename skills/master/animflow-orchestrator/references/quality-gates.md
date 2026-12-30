# Quality Gates Reference

Master Skill quality control operates across five layers and produces structured evidence for
every decision.

## Quality control layers

| Layer | What is checked | Owner |
| --- | --- | --- |
| Skill Level | Output quality against the specialized skill's checklist | Specialized skill |
| Data Level | JSON parses and validates against the shared schema; required fields/types present | Shared schemas + Master |
| Context Level | IDs, references and project context are consistent (character/scene/shot/asset links, fps, frames) | Master |
| Production Level | Story/script/storyboard/design/animation/video stages satisfy their gate criteria | Master + specialized skills |
| Final Level | Completeness of deliverables, review report, approval records and remaining items | Master |

## Quality dimensions

Use these six dimensions consistently in quality checks and reports:

1. **Accuracy** — the task was understood and the output matches the request.
2. **Completeness** — all required fields, scenes/shots/views/requests are present.
3. **Consistency** — IDs, context, style, character identity and scene continuity hold.
4. **Constraint Compliance** — duration/fps/aspect ratio, audience, style, identity and approval constraints are honored.
5. **Schema Validity** — output validates against its JSON Schema (Draft 2020-12).
6. **Reusability** — output is model/tool independent and reusable in another project or revision.

## Unified quality report

Every quality report validates against `shared/schemas/quality-report.schema.json`:

```json
{
  "schema_version": "1.0.0",
  "review_id": "review_quality_001",
  "skill_name": "character-design",
  "status": "passed",
  "checks": [
    {"name": "appearance_completeness", "status": "passed"},
    {"name": "color_consistency", "status": "passed"},
    {"name": "style_compliance", "status": "passed"}
  ],
  "issues": [],
  "recommendations": []
}
```

## Issue severity and Master actions

| Severity | Meaning | Master action |
| --- | --- | --- |
| `critical` | Severe error (invalid output, broken identity, corrupt asset) | Stop downstream production for affected branch; mark report `failed`/`partial`; require fix |
| `high` | Important problem violating a core constraint | Fix before continuing; block dependent tasks |
| `medium` | Moderate issue | Review; may continue with recorded recommendation when allowed |
| `low` | Minor note | Record recommendation; continue |

## Gate decision rules

- **Schema gate:** any output failing JSON Schema validation is rejected (`SCHEMA_ERROR`).
- **Reference gate:** unknown/missing IDs or assets block the task (`INVALID_REFERENCE` / `MISSING_CONTEXT`).
- **Quality gate:** task `quality_report.status` must be `passed` before dependents run, unless a recoverable medium/low issue is explicitly accepted by the Master/host policy.
- **Approval gate:** tasks marked `approval_required` cannot be considered final until the P0–P3 gate is `approved` or explicitly `skipped` under `approval_policy`; pending gates remain `remaining_items`.
- **Final gate:** delivery requires a production report with task results, quality summary, approvals and remaining items; `passed` only when no blocking issues and all required approvals are handled.

## Master validation procedure

1. Parse the skill output JSON; reject non-JSON/schema failure.
2. Validate against the output schema declared in the registry.
3. Check all referenced IDs (`character_id`, `scene_id`, `shot_id`, `asset_id`, `task_id`) resolve in the project context.
4. Check timing: positive integer `fps`/`duration_frames`, frame sums match project duration, keyframe bounds valid.
5. Review the skill quality report and checklist; aggregate issues by severity.
6. Record the result in `production_report.task_results` and update `quality_summary`.
7. Block or continue downstream tasks according to the severity and approval rules above.

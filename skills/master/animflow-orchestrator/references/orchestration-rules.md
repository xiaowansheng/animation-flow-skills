# Orchestration Rules

Operational rules for the Master Skill: understand, analyze, plan, select, execute,
validate, revise and deliver.

## 1. Minimum necessary skills

The Master selects the smallest skill set that produces the requested deliverable.

| User request | Required skills | Do not run |
| --- | --- | --- |
| Write an animation story | `idea-development`, `story-writing` | script, storyboard, character, video |
| Write an animation script | `script-writing` (reuse story) | idea/story if story already exists |
| Generate storyboard | `storyboard-generation`, `shot-planning` | creative skills if script exists |
| Design character | `character-design` | story, script, scene, video |
| Check character consistency | `character-consistency` | character-design if profile exists |
| Design scene | `scene-design` | creative/production unless requested |
| Generate character image | `image-generation` (+ `character-design` if profile missing) | video, review |
| Full animation | full pipeline per `production-pipeline.md` | — |
| Review video | `video-review-and-export` | generation if assets exist |

If an already-provided artifact covers an upstream skill's output, reuse the artifact and skip
that skill. Never re-run completed upstream skills merely for convenience.

## 2. Task planning rules

- Each task has `task_id`, `skill`, `purpose`, `inputs`, `outputs`, `dependencies`,
  `approval_required`.
- `dependencies` reference only earlier task IDs in the same plan (or plan-level project
  artifacts already completed).
- `inputs` should reference structured outputs, e.g. `"idea": "task_001.idea"`, or project
  context IDs such as `"character_id": "character_cat"`.
- Independent tasks should have no dependency edge and may be placed in a `parallel_group`.
- A plan must be a DAG; cycles are invalid and must return `SCHEMA_ERROR` / `INVALID_INPUT`.

## 3. Parallelization rules

Allowed in parallel when inputs are available:

- `character-design` and `scene-design`
- `character-consistency` and `shot-planning` (when both inputs exist)
- independent shot-level `image-generation` or `video-generation` tasks for different shots

Must wait for dependencies:

- `script-writing` waits for `story-writing`
- `character-consistency` waits for `character-design`
- `animation-planning` waits for `storyboard-generation` and `shot-planning`
- `video-generation` waits for shot plan, animation plan and required references
- `video-review-and-export` waits for video assets

## 4. Human-in-the-loop approvals

| Gate | Suggested content | Skills |
| --- | --- | --- |
| P0 | Idea and story | `story-writing`, `script-writing` |
| P1 | Character and visual style | `character-design`, `scene-design` |
| P2 | Storyboard and shots | `storyboard-generation`, `shot-planning` |
| P3 | Final video | `video-review-and-export` |

- Mark `approval_required: true` for tasks at gated stages.
- If the user explicitly authorizes automatic production, the host may skip gates; record each
  skipped gate as `skipped` in the production report with the user's authorization.
- Never fabricate user approval. When approval is pending, keep the task result `needs_review`
  or block dependent tasks.

## 5. Context passing

- Pass only inputs relevant to the target skill (for example, `image-generation` receives
  target character/scene/shot info, style, reference assets and image parameters — not the full
  script).
- Pass references by stable IDs (`character_id`, `scene_id`, `shot_id`, `asset_id`).
- Do not rely on previous skills' conversation history; all handoffs use structured JSON.
- Preserve stable IDs across the entire project.

## 6. Failure handling

When a specialized skill fails:

1. Record the error (`code`, `message`, `details`, `recoverable`).
2. Classify the error using the unified error codes.
3. Check whether missing input can be supplied or a recoverable input error fixed.
4. Decide whether to retry or re-plan; do not loop blindly.
5. Keep already successful upstream results.
6. Never fabricate a success output for a failed skill.
7. Report the failure and affected downstream tasks back to the Master report (`status:
   needs_review`/`failed`/`partial` as appropriate).

## 7. Revision and re-execution

- On a change request, identify affected outputs and downstream tasks only.
- Build a `revision_plan` with affected skills/tasks and reasons.
- Example: changing a character's scarf color affects `character-design` →
  `character-consistency` → `image-generation` → `video-generation` →
  `video-review-and-export`; it does NOT rerun `story-writing`.
- See `revision-rules.md` for the full impact rules.

## 8. Delivery

The final production report contains: task results, outputs/paths, quality summary, approval
records, revision plan (if any) and remaining items. Summarize clearly what was delivered, what
passed/failed quality, and what needs user input.

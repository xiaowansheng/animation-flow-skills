# Storyboard-Only Project Example

## User Request

> Using the existing Little Cat script, create the storyboard and shot plans. Do not rewrite the story or script.

## Existing Context

`project_context` already contains:

- `script_001` (`creative/script.json`) with 3 scenes, `fps: 24`, total 720 frames.
- `character_cat` profile and `forest_001` scene reference (or IDs sufficient for shot refs).

## Master Analysis

- Deliverable: storyboard + shot plans only.
- Existing script is reusable; do not rerun `idea-development`, `story-writing` or
  `script-writing`.
- Minimal skill selection: `storyboard-generation` then `shot-planning`.
- Approval: P2 (storyboard and shots).

## Production Plan

```json
{
  "schema_version": "1.0.0",
  "plan_id": "plan_storyboard_001",
  "project_id": "project_storyboard_001",
  "objective": "Create a 6-shot storyboard and shot plans from the existing Little Cat script.",
  "tasks": [
    {
      "task_id": "task_001",
      "skill": "storyboard-generation",
      "purpose": "Convert the existing 30-second script into timed storyboard shots.",
      "inputs": {
        "script": "project_context.script",
        "visual_style": "2D cartoon",
        "aspect_ratio": "16:9",
        "fps": 24
      },
      "outputs": ["storyboard"],
      "dependencies": [],
      "approval_required": true,
      "approval_level": "P2",
      "parallel_group": "storyboard"
    },
    {
      "task_id": "task_002",
      "skill": "shot-planning",
      "purpose": "Plan camera, composition, continuity and generation description for every shot.",
      "inputs": {
        "storyboard": "task_001.storyboard"
      },
      "outputs": ["shot_plan"],
      "dependencies": ["task_001"],
      "approval_required": true,
      "approval_level": "P2",
      "parallel_group": "shot_planning"
    }
  ],
  "parallel_groups": [["task_001"], ["task_002"]],
  "approval_gates": [
    {"gate": "P2", "skills": ["storyboard-generation", "shot-planning"], "required": true}
  ]
}
```

## Expected Output

- `storyboard` validates against `storyboard.schema.json`: 6 shots across 3 scenes, 720 frames
  total, `fps: 24`, matching `scene_001`–`scene_003`.
- Six `shot_plan` files validate against `shot.schema.json` with continuity links chained
  `shot_001` → … → `shot_006`.
- No creative skills rerun; quality report includes context consistency and frame math.
- After P2 approval, report `status: completed`; if pending, keep P2 in `remaining_items`.

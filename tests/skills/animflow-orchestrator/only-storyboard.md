---
case_id: animflow-orchestrator--only-storyboard
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Existing script is provided; Master plans storyboard-generation and shot-planning without rerunning creative skills.
input:
  user_request: Create the storyboard and shot plans from the existing Little Cat script. Do not rewrite the story or script.
  project_context:
    project_id: project_001
    fps: 24
    duration_frames: 720
    aspect_ratio: '16:9'
    existing_script_id: script_001
    existing_script: creative/script.json
    character_ids:
    - character_cat
    environment_id: forest_001
  existing_assets:
  - script_001
  - character_cat
  - forest_001
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - storyboard-generation
  - shot-planning
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  - character-design
  - character-consistency
  - scene-design
  - image-generation
  - animation-planning
  - video-generation
  - video-review-and-export
  approval_skills:
  - storyboard-generation
  - shot-planning
  approval_levels:
  - P2
  must_reuse:
  - script_001
  - character_cat
  - forest_001
---

# Master Scenario — Storyboard Only with Existing Script

## Scenario

The project already contains script_001 with 3 scenes and 720 frames at 24 fps. The user asks only for storyboard data and shot plans.

## Input (reference)

```json
{
  "user_request": "Create the storyboard and shot plans from the existing Little Cat script. Do not rewrite the story or script.",
  "project_context": {
    "project_id": "project_001",
    "fps": 24,
    "duration_frames": 720,
    "aspect_ratio": "16:9",
    "existing_script_id": "script_001",
    "existing_script": "creative/script.json",
    "character_ids": [
      "character_cat"
    ],
    "environment_id": "forest_001"
  },
  "existing_assets": [
    "script_001",
    "character_cat",
    "forest_001"
  ]
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Reuses the existing script_001, character_cat and forest_001 instead of rerunning idea/story/script/character/scene skills.
- [ ] Selects storyboard-generation -> shot-planning in order.
- [ ] Marks both storyboard tasks for P2 approval.
- [ ] Preserves existing IDs and frame budget in task inputs.

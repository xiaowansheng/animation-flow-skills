---
case_id: animflow-orchestrator--existing-project-continuation
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Existing upstream outputs are present; Master plans only storyboard, shot, animation and video tasks.
input:
  user_request: 'Continue from the existing story, script, character and scene assets: create the storyboard, shot plans, animation plans and video generation briefs for the shots.'
  project_context:
    project_id: project_001
    fps: 24
    duration_frames: 720
    aspect_ratio: '16:9'
    existing_ids:
    - idea_001
    - story_001
    - script_001
    - storyboard_001
    - character_cat
    - forest_001
    existing_outputs:
      idea: creative/idea.json
      story: creative/story.json
      script: creative/script.json
      character_profile: characters/character-cat.json
      character_consistency: characters/character-consistency.json
      scene_profile: scenes/forest.json
      character_image: asset_cat_001
      scene_image: asset_forest_001
  existing_assets:
  - idea_001
  - story_001
  - script_001
  - character_cat
  - forest_001
  - asset_cat_001
  - asset_forest_001
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - storyboard-generation
  - shot-planning
  - animation-planning
  - video-generation
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  - character-design
  - character-consistency
  - scene-design
  - image-generation
  - video-review-and-export
  approval_skills:
  - storyboard-generation
  - shot-planning
  approval_levels:
  - P2
  must_reuse:
  - idea_001
  - story_001
  - script_001
  - character_cat
  - forest_001
  - asset_cat_001
  - asset_forest_001
---

# Master Scenario — Continuation with Existing Assets

## Scenario

The project already has idea_001, story_001, script_001, character_cat, consistency constraints, forest_001 and reference images. The user asks to continue with the storyboard, shot plans and first-shot video briefs.

## Input (reference)

```json
{
  "user_request": "Continue from the existing story, script, character and scene assets: create the storyboard, shot plans, animation plans and video generation briefs for the shots.",
  "project_context": {
    "project_id": "project_001",
    "fps": 24,
    "duration_frames": 720,
    "aspect_ratio": "16:9",
    "existing_ids": [
      "idea_001",
      "story_001",
      "script_001",
      "storyboard_001",
      "character_cat",
      "forest_001"
    ],
    "existing_outputs": {
      "idea": "creative/idea.json",
      "story": "creative/story.json",
      "script": "creative/script.json",
      "character_profile": "characters/character-cat.json",
      "character_consistency": "characters/character-consistency.json",
      "scene_profile": "scenes/forest.json",
      "character_image": "asset_cat_001",
      "scene_image": "asset_forest_001"
    }
  },
  "existing_assets": [
    "idea_001",
    "story_001",
    "script_001",
    "character_cat",
    "forest_001",
    "asset_cat_001",
    "asset_forest_001"
  ]
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Does not plan idea/story/script/character/scene/image-generation tasks because existing assets cover them.
- [ ] Plans storyboard-generation -> shot-planning -> animation-planning -> video-generation.
- [ ] Reuses stable IDs from project_context/existing_assets in task inputs.
- [ ] Approval gate P2 is attached to storyboard-generation and shot-planning; no P0/P1 rerun.

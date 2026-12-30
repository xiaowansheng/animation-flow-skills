---
case_id: animflow-orchestrator--character-revision
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Changing Little Cat's scarf color triggers only affected downstream tasks.
input:
  user_request: Change Little Cat's scarf color from red to blue and update the affected assets.
  project_context:
    project_id: project_001
    fps: 24
    duration_frames: 720
    aspect_ratio: '16:9'
    existing_outputs:
      idea: creative/idea.json
      story: creative/story.json
      script: creative/script.json
      storyboard: storyboard/storyboard.json
      shot_plans: storyboard/shots/
      character_profile: characters/character-cat.json
      scene_profile: scenes/forest.json
      image_generation: production/image-cat-turnaround.json
      animation_plan: animation/
      video_generation: production/
      review_report: review/review-report.json
    change:
      entity: character_cat
      attribute: scarf_color
      from: red
      to: blue
  existing_assets:
  - asset_cat_001
  - asset_forest_001
  - asset_video_shot_001
  - asset_video_shot_002
  - asset_video_shot_003
  - asset_video_shot_004
  - asset_video_shot_005
  - asset_video_shot_006
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - character-design
  - character-consistency
  - image-generation
  - video-generation
  - video-review-and-export
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  - storyboard-generation
  - shot-planning
  - scene-design
  - animation-planning
  preserve_skills:
  - idea-development
  - story-writing
  - script-writing
  - storyboard-generation
  - shot-planning
  - scene-design
  - animation-planning
  approval_skills:
  - character-design
  approval_levels:
  - P1
  revision_scope:
  - character-design
  - character-consistency
  - image-generation
  - video-generation
  - video-review-and-export
---

# Master Scenario — Character Revision (Scarf Color)

## Scenario

The project is complete with red scarf assets. The user asks to change Little Cat's scarf from red to blue.

## Input (reference)

```json
{
  "user_request": "Change Little Cat's scarf color from red to blue and update the affected assets.",
  "project_context": {
    "project_id": "project_001",
    "fps": 24,
    "duration_frames": 720,
    "aspect_ratio": "16:9",
    "existing_outputs": {
      "idea": "creative/idea.json",
      "story": "creative/story.json",
      "script": "creative/script.json",
      "storyboard": "storyboard/storyboard.json",
      "shot_plans": "storyboard/shots/",
      "character_profile": "characters/character-cat.json",
      "scene_profile": "scenes/forest.json",
      "image_generation": "production/image-cat-turnaround.json",
      "animation_plan": "animation/",
      "video_generation": "production/",
      "review_report": "review/review-report.json"
    },
    "change": {
      "entity": "character_cat",
      "attribute": "scarf_color",
      "from": "red",
      "to": "blue"
    }
  },
  "existing_assets": [
    "asset_cat_001",
    "asset_forest_001",
    "asset_video_shot_001",
    "asset_video_shot_002",
    "asset_video_shot_003",
    "asset_video_shot_004",
    "asset_video_shot_005",
    "asset_video_shot_006"
  ]
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Reruns only the affected chain: character-design -> character-consistency -> image-generation -> video-generation -> video-review-and-export.
- [ ] Does not rerun idea-development, story-writing, script-writing, storyboard-generation, shot-planning, scene-design or animation-planning.
- [ ] Creates a revision plan preserving completed upstream artifacts.
- [ ] Records P1 approval for the changed character design.

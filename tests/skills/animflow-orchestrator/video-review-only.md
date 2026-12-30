---
case_id: animflow-orchestrator--video-review-only
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Existing video assets are reviewed without generating new assets.
input:
  user_request: Review the existing Little Cat video assets and define the export configuration. Do not generate new images or videos.
  project_context:
    project_id: project_001
    fps: 24
    duration_frames: 720
    aspect_ratio: '16:9'
    existing_videos:
    - asset_video_shot_001
    - asset_video_shot_002
    - asset_video_shot_003
    - asset_video_shot_004
    - asset_video_shot_005
    - asset_video_shot_006
    storyboard_id: storyboard_001
    character_ids:
    - character_cat
  existing_assets:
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
  - video-review-and-export
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  - storyboard-generation
  - shot-planning
  - character-design
  - character-consistency
  - scene-design
  - image-generation
  - animation-planning
  - video-generation
  approval_skills:
  - video-review-and-export
  approval_levels:
  - P3
  must_reuse:
  - asset_video_shot_001
  - asset_video_shot_002
  - asset_video_shot_003
  - asset_video_shot_004
  - asset_video_shot_005
  - asset_video_shot_006
---

# Master Scenario — Video Review Only

## Scenario

All video assets already exist. The user asks only for quality review and export configuration.

## Input (reference)

```json
{
  "user_request": "Review the existing Little Cat video assets and define the export configuration. Do not generate new images or videos.",
  "project_context": {
    "project_id": "project_001",
    "fps": 24,
    "duration_frames": 720,
    "aspect_ratio": "16:9",
    "existing_videos": [
      "asset_video_shot_001",
      "asset_video_shot_002",
      "asset_video_shot_003",
      "asset_video_shot_004",
      "asset_video_shot_005",
      "asset_video_shot_006"
    ],
    "storyboard_id": "storyboard_001",
    "character_ids": [
      "character_cat"
    ]
  },
  "existing_assets": [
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

- [ ] Selects only video-review-and-export.
- [ ] Does not plan any generation, design or writing skills.
- [ ] Reuses all existing video asset IDs and existing storyboard/character context.
- [ ] Marks final review for P3 approval and returns review_report plus export configuration.

---
case_id: animflow-orchestrator--style-change
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Changing visual style preserves story/script and replans downstream visual, board and production work.
input:
  user_request: Change the visual style from flat 2D cartoon to painterly storybook, including updated boards and all visual production; keep the story and script unchanged.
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
    visual_style: 2D cartoon
    requested_visual_style: Painterly storybook
  existing_assets:
  - idea_001
  - story_001
  - script_001
  - character_cat
  - forest_001
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - storyboard-generation
  - shot-planning
  - character-design
  - character-consistency
  - scene-design
  - image-generation
  - animation-planning
  - video-generation
  - video-review-and-export
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  preserve_skills:
  - idea-development
  - story-writing
  - script-writing
  approval_skills:
  - storyboard-generation
  - shot-planning
  - character-design
  - scene-design
  - video-review-and-export
  approval_levels:
  - P1
  - P2
  - P3
  revision_scope:
  - storyboard-generation
  - shot-planning
  - character-design
  - character-consistency
  - scene-design
  - image-generation
  - animation-planning
  - video-generation
  - video-review-and-export
---

# Master Scenario — Visual Style Change

## Scenario

The story and script are approved in a flat 2D cartoon style. The user asks to switch to a painterly storybook style, including updated boards and visual production, while keeping story and script.

## Input (reference)

```json
{
  "user_request": "Change the visual style from flat 2D cartoon to painterly storybook, including updated boards and all visual production; keep the story and script unchanged.",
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
    "visual_style": "2D cartoon",
    "requested_visual_style": "Painterly storybook"
  },
  "existing_assets": [
    "idea_001",
    "story_001",
    "script_001",
    "character_cat",
    "forest_001"
  ]
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Keeps idea-development, story-writing and script-writing unchanged and excluded from re-execution.
- [ ] Replans visual style downstream: character, consistency, scene, image, board/shot, animation, video and review.
- [ ] Applies style change consistently to inputs and quality checks.
- [ ] Preserves story and script IDs and artifacts.

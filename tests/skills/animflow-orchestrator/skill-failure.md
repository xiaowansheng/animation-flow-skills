---
case_id: animflow-orchestrator--skill-failure
skill: animflow-orchestrator
types:
- task
- quality
- constraint
- input
description: When image-generation fails, Master records the error, keeps upstream results and blocks dependents.
input:
  user_request: Continue the Little Cat production after the image-generation step failed.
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
    execution_events:
    - task_id: task_009
      skill: image-generation
      status: failed
      error:
        code: GENERATION_FAILED
        message: External image generation returned no asset.
        details:
        - provider timeout
        recoverable: true
  existing_assets:
  - asset_cat_001
  - asset_forest_001
  - script_001
  - character_cat
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - image-generation
  - video-generation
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
  - animation-planning
  approval_skills:
  - video-review-and-export
  approval_levels:
  - P3
  failure_handling:
    failed_skill: image-generation
    error_code: GENERATION_FAILED
    preserve_completed_upstream: true
    do_not_fabricate_success: true
    block_downstream:
    - video-generation
    - video-review-and-export
    report_status: needs_review
    retry_or_replan: true
---

# Master Scenario — Skill Failure Handling

## Scenario

The image-generation task fails with GENERATION_FAILED during the Little Cat production. Upstream tasks already completed successfully.

## Input (reference)

```json
{
  "user_request": "Continue the Little Cat production after the image-generation step failed.",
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
    "execution_events": [
      {
        "task_id": "task_009",
        "skill": "image-generation",
        "status": "failed",
        "error": {
          "code": "GENERATION_FAILED",
          "message": "External image generation returned no asset.",
          "details": [
            "provider timeout"
          ],
          "recoverable": true
        }
      }
    ]
  },
  "existing_assets": [
    "asset_cat_001",
    "asset_forest_001",
    "script_001",
    "character_cat"
  ]
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Records GENERATION_FAILED for image-generation without fabricating a successful asset.
- [ ] Preserves all completed upstream artifacts and does not delete them.
- [ ] Blocks or marks downstream video-generation/video-review-and-export as dependent on the failed task.
- [ ] Reports needs_review/partial outcome with actionable retry/re-plan guidance.

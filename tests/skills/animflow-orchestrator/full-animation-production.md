---
case_id: animflow-orchestrator--full-animation-production
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Full 30-second Little Cat production selects all 12 specialized skills with dependencies, approvals and parallel groups.
input:
  user_request: Create a 30-second 2D animation about a little cat searching for a friend in a forest; warm, cute and suitable for children.
  project_context:
    fps: 24
    duration_seconds: 30
    aspect_ratio: '16:9'
    visual_style: 2D cartoon
  existing_assets: []
  approval_policy:
    mode: standard
expected:
  status: completed
  schema: production-plan.schema.json
  expected_output: expected-output.json
  selected_skills:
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
  - video-review-and-export
  excluded_skills: []
  approval_skills:
  - story-writing
  - script-writing
  - storyboard-generation
  - shot-planning
  - character-design
  - scene-design
  - video-review-and-export
  approval_levels:
  - P0
  - P1
  - P2
  - P3
  parallel_pairs:
  - - character-design
    - scene-design
  expected_task_count: 12
  must_reuse: []
---

# Master Scenario — Full Animation Production

## Scenario

The user requests a complete 30-second 2D animation about a little cat searching for a friend in a forest, warm and child-friendly, with no existing project assets.

## Input (reference)

```json
{
  "user_request": "Create a 30-second 2D animation about a little cat searching for a friend in a forest; warm, cute and suitable for children.",
  "project_context": {
    "fps": 24,
    "duration_seconds": 30,
    "aspect_ratio": "16:9",
    "visual_style": "2D cartoon"
  },
  "existing_assets": [],
  "approval_policy": {
    "mode": "standard"
  }
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Plans all 12 specialized skills exactly once as 12 tasks.
- [ ] Dependencies form a valid DAG: creative chain -> storyboard -> visual -> animation/video -> review.
- [ ] Approval gates cover P0 story/script, P1 character/scene, P2 storyboard/shot and P3 final video.
- [ ] character-design and scene-design are allowed to run in parallel in the same parallel group.
- [ ] Output matches expected-output.json and validates against production-plan.schema.json.

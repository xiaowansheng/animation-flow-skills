---
case_id: animflow-orchestrator--approval-skip
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
description: When the user explicitly authorizes automatic production, all gates are recorded skipped, never forged as approved.
input:
  user_request: Produce the full 30-second Little Cat animation automatically without stopping for approvals.
  project_context:
    fps: 24
    duration_seconds: 30
    aspect_ratio: '16:9'
    visual_style: 2D cartoon
  approval_policy:
    mode: skip_approved
    allowed_gates:
    - P0
    - P1
    - P2
    - P3
    authorized_by_user: true
expected:
  status: completed
  schema: production-plan.schema.json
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
  approval_skills: []
  skipped_gates:
  - P0
  - P1
  - P2
  - P3
  approval_policy_applied: skip_approved
  must_reuse: []
---

# Master Scenario — User Skips Approvals

## Scenario

The user asks for full automatic production and explicitly authorizes skipping all approval stops.

## Input (reference)

```json
{
  "user_request": "Produce the full 30-second Little Cat animation automatically without stopping for approvals.",
  "project_context": {
    "fps": 24,
    "duration_seconds": 30,
    "aspect_ratio": "16:9",
    "visual_style": "2D cartoon"
  },
  "approval_policy": {
    "mode": "skip_approved",
    "allowed_gates": [
      "P0",
      "P1",
      "P2",
      "P3"
    ],
    "authorized_by_user": true
  }
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] All 12 specialized skills are planned for the full automatic production.
- [ ] Gates P0-P3 are recorded as skipped under explicit user authorization, not fabricated as approved.
- [ ] No approval-required stop blocks execution.
- [ ] Production report includes skipped gate records and remaining items are empty (unless quality issues exist).

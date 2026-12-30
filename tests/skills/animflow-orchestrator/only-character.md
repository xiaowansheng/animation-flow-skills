---
case_id: animflow-orchestrator--only-character
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Only a character design is requested; Master selects character-design only.
input:
  user_request: 'Design a 2D cartoon animation character: a small orange cat with a white chest and a small red scarf.'
  project_context:
    visual_style: 2D cartoon
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - character-design
  excluded_skills:
  - idea-development
  - story-writing
  - script-writing
  - storyboard-generation
  - shot-planning
  - character-consistency
  - scene-design
  - image-generation
  - animation-planning
  - video-generation
  - video-review-and-export
  approval_skills:
  - character-design
  approval_levels:
  - P1
  must_reuse: []
---

# Master Scenario — Character Only

## Scenario

The user asks to design a small orange cat character for a children's 2D cartoon. No story, script, scene or video is requested.

## Input (reference)

```json
{
  "user_request": "Design a 2D cartoon animation character: a small orange cat with a white chest and a small red scarf.",
  "project_context": {
    "visual_style": "2D cartoon"
  }
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Selects character-design only (minimum necessary skills principle).
- [ ] Does not force idea-development, story-writing, character-consistency or image-generation.
- [ ] Marks character-design for P1 visual approval.
- [ ] Plan is a single-task DAG validating against production-plan.schema.json.

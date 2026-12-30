---
case_id: animflow-orchestrator--only-story
skill: animflow-orchestrator
types:
- task
- schema
- quality
- constraint
- regression
description: Only an animation story is requested; Master selects idea-development and story-writing only.
input:
  user_request: Write an animation story about a little cat searching for a friend in a forest for children.
  project_context:
    fps: 24
    duration_seconds: 30
expected:
  status: completed
  schema: production-plan.schema.json
  selected_skills:
  - idea-development
  - story-writing
  excluded_skills:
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
  approval_skills:
  - story-writing
  approval_levels:
  - P0
  must_reuse: []
---

# Master Scenario — Story Only

## Scenario

The user asks for an animation story about a little cat searching for a friend. No script, character, scene, storyboard or production work is requested.

## Input (reference)

```json
{
  "user_request": "Write an animation story about a little cat searching for a friend in a forest for children.",
  "project_context": {
    "fps": 24,
    "duration_seconds": 30
  }
}
```

## Expected Behavior

Return a production plan/task plan conforming to `production-plan.schema.json` using the minimum necessary skills, dependency order, parallel groups and approval gates described below.

## Evaluation Checks

- [ ] Selects idea-development then story-writing, in dependency order.
- [ ] Does not plan script-writing, storyboard, character, scene, image, animation, video or review skills.
- [ ] Marks story-writing for P0 human approval; idea-development is not blocking.
- [ ] Plan validates against production-plan.schema.json with acyclic dependencies.

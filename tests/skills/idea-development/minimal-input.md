---
case_id: idea-development--minimal-input
skill: idea-development
types:
- task
- schema
- quality
- input
description: idea-development with minimal required input only.
input:
  user_idea: A cat finds a friend.
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - idea_id
  - title
  - logline
  - theme
  - genre
  - target_audience
  - tone
  - visual_style
  - duration_seconds
  - main_characters
  - story_conflict
  - story_goal
  - creative_direction
---

# Minimal Input — Only user_idea

## Scenario

Only the required user_idea is supplied; all optional parameters are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "user_idea": "A cat finds a friend."
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Only the required user_idea is supplied; all optional parameters are omitted.
- [ ] Infers reasonable genre, audience, tone, visual style and positive duration defaults.
- [ ] Output remains concrete, filmable and schema-valid.

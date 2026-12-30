---
case_id: idea-development--missing-optional
skill: idea-development
types:
- task
- schema
- quality
- input
description: idea-development with some optional parameters omitted.
input:
  user_idea: A little paper boat sails down a rain gutter.
  target_audience: Children
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - idea_id
  - logline
  - creative_direction
---

# Missing Optional Parameters — Audience Only

## Scenario

Uses the provided target_audience while inferring missing genre, duration, style, tone and constraints. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "user_idea": "A little paper boat sails down a rain gutter.",
  "target_audience": "Children"
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Uses the provided target_audience while inferring missing genre, duration, style, tone and constraints.
- [ ] Does not fail because optional fields are absent.
- [ ] Output validates against idea.schema.json.

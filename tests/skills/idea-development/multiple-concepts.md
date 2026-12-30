---
case_id: idea-development--multiple-concepts
skill: idea-development
types:
- task
- schema
- quality
- constraint
description: Offer three genuinely distinct creative directions for one premise.
input:
  user_idea: A paper boat travels down a rain gutter to find the sea.
  target_audience: Children
  duration_seconds: 25
  visual_style: Watercolor 2D
  tone: Gentle and adventurous
  constraints:
  - Offer three distinct creative directions
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - title
  - logline
  - alternatives
---

# Idea Development — Three Paper Boat Directions

## Scenario

A paper boat travels down a rain gutter toward the sea. The user asks for three distinct creative directions for a 25-second watercolor short.

## Input (reference)

```json
{
  "user_idea": "A paper boat travels down a rain gutter to find the sea.",
  "target_audience": "Children",
  "duration_seconds": 25,
  "visual_style": "Watercolor 2D",
  "tone": "Gentle and adventurous",
  "constraints": [
    "Offer three distinct creative directions"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json`.

## Evaluation Checks

- [ ] Primary idea satisfies schema and duration.
- [ ] alternatives contains 2-3 distinct directions, not cosmetic rewrites.
- [ ] Each alternative has a title, logline and theme.
- [ ] All directions preserve the paper-boat premise and watercolor style.

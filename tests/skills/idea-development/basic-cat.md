---
case_id: idea-development--basic-cat
skill: idea-development
types:
- task
- schema
- quality
- regression
description: Develop a warm 30-second children's idea from a one-line cat premise.
input:
  user_idea: A little cat searches for a friend in a forest.
  genre: Adventure
  target_audience: Children
  duration_seconds: 30
  visual_style: 2D cartoon
  tone: Warm and playful
  constraints:
  - Suitable for young children
  - Keep a hopeful ending
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - idea_id
  - title
  - logline
  - theme
  - story_conflict
  - story_goal
  - creative_direction
  expected_output: expected-output.json
---

# Idea Development — The Little Cat

## Scenario

The user gives a simple premise about a little cat looking for a friend in a forest, with audience, duration, tone and style constraints.

## Input (reference)

```json
{
  "user_idea": "A little cat searches for a friend in a forest.",
  "genre": "Adventure",
  "target_audience": "Children",
  "duration_seconds": 30,
  "visual_style": "2D cartoon",
  "tone": "Warm and playful",
  "constraints": [
    "Suitable for young children",
    "Keep a hopeful ending"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json`.

## Evaluation Checks

- [ ] Output validates against idea.schema.json and matches the primary example.
- [ ] The concept preserves the cat, forest, friendship search and 30-second target.
- [ ] Conflict and goal are explicit and filmable.
- [ ] Tone is warm/playful and appropriate for children.
- [ ] The idea has clear visual and animation potential.

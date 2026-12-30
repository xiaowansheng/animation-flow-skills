---
case_id: idea-development--space-robot
skill: idea-development
types:
- task
- schema
- quality
- constraint
- regression
description: Develop a 20-second sci-fi children's idea bounded to one location and no required dialogue.
input:
  user_idea: A tiny repair robot on a moonbase tries to catch a runaway star before the lights go out.
  genre: Science fiction
  target_audience: Children 6-9
  duration_seconds: 20
  visual_style: Stylized 3D cartoon
  tone: Curious and hopeful
  constraints:
  - 'Single location: moonbase interior'
  - No dialogue required
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - title
  - logline
  - main_characters
  - story_conflict
  - story_goal
---

# Idea Development — Tiny Moonbase Robot

## Scenario

The premise is a tiny repair robot on a moonbase chasing a runaway star before the lights go out. Constraints: one location and no dialogue dependency.

## Input (reference)

```json
{
  "user_idea": "A tiny repair robot on a moonbase tries to catch a runaway star before the lights go out.",
  "genre": "Science fiction",
  "target_audience": "Children 6-9",
  "duration_seconds": 20,
  "visual_style": "Stylized 3D cartoon",
  "tone": "Curious and hopeful",
  "constraints": [
    "Single location: moonbase interior",
    "No dialogue required"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json`.

## Evaluation Checks

- [ ] Concept stays inside the moonbase interior and fits 20 seconds.
- [ ] Main character list is focused (do not invent a large ensemble).
- [ ] Conflict and goal are concrete and visually staged.
- [ ] No dialogue is required to understand the premise.
- [ ] Output validates against idea.schema.json.

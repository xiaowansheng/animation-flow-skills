---
case_id: idea-development--visual-comedy
skill: idea-development
types:
- task
- schema
- quality
- constraint
description: Develop a wordless 15-second slapstick idea with a single escalating visual gag.
input:
  user_idea: A clumsy penguin tries to deliver a birthday cake across an icy street.
  target_audience: General family
  duration_seconds: 15
  tone: Slapstick and warm
  constraints:
  - No dialogue
  - Visual comedy only
expected:
  status: completed
  schema: idea.schema.json
  must_include:
  - logline
  - story_conflict
  - story_goal
  - creative_direction
---

# Idea Development — Silent Penguin Cake Run

## Scenario

A clumsy penguin must deliver a birthday cake across an icy street. The user requests visual comedy with no dialogue in 15 seconds.

## Input (reference)

```json
{
  "user_idea": "A clumsy penguin tries to deliver a birthday cake across an icy street.",
  "target_audience": "General family",
  "duration_seconds": 15,
  "tone": "Slapstick and warm",
  "constraints": [
    "No dialogue",
    "Visual comedy only"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `idea.schema.json`.

## Evaluation Checks

- [ ] Concept relies on visible physical comedy rather than dialogue.
- [ ] Scope fits 15 seconds (one clear gag with escalation).
- [ ] Logline states protagonist, goal, obstacle and stakes.
- [ ] Output validates against idea.schema.json.

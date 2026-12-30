---
case_id: story-writing--minimal-input
skill: story-writing
types:
- task
- schema
- quality
- input
description: story-writing with minimal required input only.
input:
  idea:
    schema_version: 1.0.0
    idea_id: idea_min
    title: Tiny Light
    logline: A tiny firefly searches for a safe place to shine.
    theme: Hope
    genre: Fable
    target_audience: Children
    tone: Gentle
    visual_style: 2D cartoon
    duration_seconds: 15
    main_characters:
    - Firefly
    story_conflict: Wind keeps blowing the firefly away from the garden.
    story_goal: Find a sheltered leaf to glow beside.
    creative_direction: Soft glowing light and simple movements.
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - story_id
  - title
  - synopsis
  - acts
  - ending
---

# Minimal Input — Idea Only

## Scenario

Only the required idea is supplied; genre, characters, duration, tone and visual_style default from the idea. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "idea": {
    "schema_version": "1.0.0",
    "idea_id": "idea_min",
    "title": "Tiny Light",
    "logline": "A tiny firefly searches for a safe place to shine.",
    "theme": "Hope",
    "genre": "Fable",
    "target_audience": "Children",
    "tone": "Gentle",
    "visual_style": "2D cartoon",
    "duration_seconds": 15,
    "main_characters": [
      "Firefly"
    ],
    "story_conflict": "Wind keeps blowing the firefly away from the garden.",
    "story_goal": "Find a sheltered leaf to glow beside.",
    "creative_direction": "Soft glowing light and simple movements."
  }
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Only the required idea is supplied; genre, characters, duration, tone and visual_style default from the idea.
- [ ] Acts use integer duration_frames summing to 360 frames (15 s @ 24 fps).
- [ ] Output validates against story.schema.json.

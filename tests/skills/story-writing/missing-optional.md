---
case_id: story-writing--missing-optional
skill: story-writing
types:
- task
- schema
- quality
- input
description: story-writing with some optional parameters omitted.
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
    duration_seconds: 20
    main_characters:
    - Firefly
    story_conflict: Wind keeps blowing the firefly away from the garden.
    story_goal: Find a sheltered leaf to glow beside.
    creative_direction: Soft glowing light and simple movements.
  genre: Fable
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - acts
  - ending
---

# Missing Optional Parameters — Genre Only

## Scenario

Supplies only idea and optional genre; other optional parameters default from the idea. The skill must still produce a complete, schema-valid output.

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
    "duration_seconds": 20,
    "main_characters": [
      "Firefly"
    ],
    "story_conflict": "Wind keeps blowing the firefly away from the garden.",
    "story_goal": "Find a sheltered leaf to glow beside.",
    "creative_direction": "Soft glowing light and simple movements."
  },
  "genre": "Fable"
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies only idea and optional genre; other optional parameters default from the idea.
- [ ] Act duration_frames sum to 480 frames (20 s @ 24 fps).
- [ ] Output validates against story.schema.json.

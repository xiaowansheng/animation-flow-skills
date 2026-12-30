---
case_id: storyboard-generation--minimal-input
skill: storyboard-generation
types:
- task
- schema
- quality
- input
description: storyboard-generation with minimal required input only.
input:
  script:
    schema_version: 1.0.0
    script_id: script_min
    title: Tiny Light
    fps: 24
    scenes:
    - scene_id: scene_001
      location: Garden
      time_of_day: Night
      duration_frames: 48
      action: A firefly drifts across the garden.
      dialogue: []
      sound_cues:
      - Night crickets
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - storyboard_id
  - aspect_ratio
  - shots
---

# Minimal Input — Script Only

## Scenario

Only the required script is supplied; aspect_ratio defaults to 16:9 and fps comes from script.fps (24). The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "script": {
    "schema_version": "1.0.0",
    "script_id": "script_min",
    "title": "Tiny Light",
    "fps": 24,
    "scenes": [
      {
        "scene_id": "scene_001",
        "location": "Garden",
        "time_of_day": "Night",
        "duration_frames": 48,
        "action": "A firefly drifts across the garden.",
        "dialogue": [],
        "sound_cues": [
          "Night crickets"
        ]
      }
    ]
  }
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Only the required script is supplied; aspect_ratio defaults to 16:9 and fps comes from script.fps (24).
- [ ] Shots use integer duration_frames summing to 48.
- [ ] Output validates against storyboard.schema.json.

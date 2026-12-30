---
case_id: storyboard-generation--missing-optional
skill: storyboard-generation
types:
- task
- schema
- quality
- input
description: storyboard-generation with some optional parameters omitted.
input:
  script:
    schema_version: 1.0.0
    script_id: script_min2
    title: Tiny Light
    fps: 24
    scenes:
    - scene_id: scene_001
      location: Garden
      time_of_day: Night
      duration_frames: 72
      action: The firefly rises.
      dialogue: []
      sound_cues: []
    - scene_id: scene_002
      location: Pond
      time_of_day: Night
      duration_frames: 48
      action: The firefly crosses the pond.
      dialogue: []
      sound_cues: []
  aspect_ratio: '9:16'
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - aspect_ratio
  - shots
---

# Missing Optional Parameters — Aspect Ratio Only

## Scenario

visual_style, characters, scenes and fps optional inputs are omitted; fps resolves from script.fps. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "script": {
    "schema_version": "1.0.0",
    "script_id": "script_min2",
    "title": "Tiny Light",
    "fps": 24,
    "scenes": [
      {
        "scene_id": "scene_001",
        "location": "Garden",
        "time_of_day": "Night",
        "duration_frames": 72,
        "action": "The firefly rises.",
        "dialogue": [],
        "sound_cues": []
      },
      {
        "scene_id": "scene_002",
        "location": "Pond",
        "time_of_day": "Night",
        "duration_frames": 48,
        "action": "The firefly crosses the pond.",
        "dialogue": [],
        "sound_cues": []
      }
    ]
  },
  "aspect_ratio": "9:16"
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] visual_style, characters, scenes and fps optional inputs are omitted; fps resolves from script.fps.
- [ ] Stores aspect_ratio 9:16 and shot duration_frames sum to 120.
- [ ] Output validates against storyboard.schema.json.

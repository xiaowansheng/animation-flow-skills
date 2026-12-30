---
case_id: shot-planning--missing-optional
skill: shot-planning
types:
- task
- schema
- quality
- input
description: shot-planning with some optional parameters omitted.
input:
  storyboard:
    schema_version: 1.0.0
    storyboard_id: storyboard_min
    aspect_ratio: '16:9'
    fps: 24
    total_duration_frames: 72
    shots:
    - shot_id: shot_001
      scene_id: scene_001
      duration_frames: 72
      shot_type: wide_shot
      camera_angle: eye_level
      visual_description: A small firefly drifts across a moonlit garden.
      character_ids: []
      environment_id: garden_001
      action: The firefly drifts slowly.
  shot_description: shot_001
  visual_style: 2D cartoon
expected:
  status: completed
  schema: shot.schema.json
  must_include:
  - shot_id
  - camera_plan
  - composition
  - continuity
  - generation_description
---

# Missing Optional Parameters — Visual Style Only

## Scenario

Only visual_style is supplied among optional inputs; camera_preferences and duration_frames are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "storyboard": {
    "schema_version": "1.0.0",
    "storyboard_id": "storyboard_min",
    "aspect_ratio": "16:9",
    "fps": 24,
    "total_duration_frames": 72,
    "shots": [
      {
        "shot_id": "shot_001",
        "scene_id": "scene_001",
        "duration_frames": 72,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "visual_description": "A small firefly drifts across a moonlit garden.",
        "character_ids": [],
        "environment_id": "garden_001",
        "action": "The firefly drifts slowly."
      }
    ]
  },
  "shot_description": "shot_001",
  "visual_style": "2D cartoon"
}
```

## Expected Behavior

Return a completed output conforming to `shot.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Only visual_style is supplied among optional inputs; camera_preferences and duration_frames are omitted.
- [ ] Uses storyboard shot duration (72 frames) and plans a default justified framing.
- [ ] Output validates against shot.schema.json.

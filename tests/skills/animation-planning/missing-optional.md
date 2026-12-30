---
case_id: animation-planning--missing-optional
skill: animation-planning
types:
- task
- schema
- quality
- input
description: animation-planning with some optional parameters omitted.
input:
  storyboard:
    schema_version: 1.0.0
    storyboard_id: storyboard_min
    aspect_ratio: '16:9'
    fps: 30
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
  shot_plan:
    schema_version: 1.0.0
    shot_id: shot_001
    duration_frames: 72
    camera_plan:
      shot_type: wide_shot
      angle: eye_level
      movement: static
      movement_direction: none
      focus_target: firefly_001
    composition:
      subject_position: center
      foreground: soft grass
      midground: firefly
      background: moonlit garden
    continuity:
      previous_shot: null
      next_shot: null
    generation_description: A tiny firefly drifts across a moonlit garden in a static wide shot.
  fps: 30
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - shot_id
  - fps
  - duration_frames
  - motions
  - camera_animation
---

# Missing Optional Parameters — FPS Only

## Scenario

Supplies fps 30; omits character_profiles, scene_design, duration_frames, motion_style. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "storyboard": {
    "schema_version": "1.0.0",
    "storyboard_id": "storyboard_min",
    "aspect_ratio": "16:9",
    "fps": 30,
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
  "shot_plan": {
    "schema_version": "1.0.0",
    "shot_id": "shot_001",
    "duration_frames": 72,
    "camera_plan": {
      "shot_type": "wide_shot",
      "angle": "eye_level",
      "movement": "static",
      "movement_direction": "none",
      "focus_target": "firefly_001"
    },
    "composition": {
      "subject_position": "center",
      "foreground": "soft grass",
      "midground": "firefly",
      "background": "moonlit garden"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": null
    },
    "generation_description": "A tiny firefly drifts across a moonlit garden in a static wide shot."
  },
  "fps": 30
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies fps 30; omits character_profiles, scene_design, duration_frames, motion_style.
- [ ] Uses duration_frames 72 from storyboard and fps 30 from input.
- [ ] Output validates against animation.schema.json.

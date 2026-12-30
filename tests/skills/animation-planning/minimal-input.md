---
case_id: animation-planning--minimal-input
skill: animation-planning
types:
- task
- schema
- quality
- input
description: animation-planning with minimal required input only.
input:
  storyboard:
    schema_version: 1.0.0
    storyboard_id: storyboard_min
    aspect_ratio: '16:9'
    fps: 24
    total_duration_frames: 48
    shots:
    - shot_id: shot_001
      scene_id: scene_001
      duration_frames: 48
      shot_type: wide_shot
      camera_angle: eye_level
      visual_description: A small firefly drifts across a moonlit garden.
      character_ids: []
      environment_id: garden_001
      action: The firefly drifts slowly.
  shot_plan:
    schema_version: 1.0.0
    shot_id: shot_001
    duration_frames: 48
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
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - animation_id
  - shot_id
  - fps
  - duration_frames
  - motions
  - camera_animation
---

# Minimal Input — Storyboard and Shot Plan Only

## Scenario

character_profiles, scene_design, duration_frames, fps and motion_style are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "storyboard": {
    "schema_version": "1.0.0",
    "storyboard_id": "storyboard_min",
    "aspect_ratio": "16:9",
    "fps": 24,
    "total_duration_frames": 48,
    "shots": [
      {
        "shot_id": "shot_001",
        "scene_id": "scene_001",
        "duration_frames": 48,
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
    "duration_frames": 48,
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
  }
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] character_profiles, scene_design, duration_frames, fps and motion_style are omitted.
- [ ] Derives fps 24 and duration_frames 48 from the storyboard; produces at least one motion and camera animation.
- [ ] All frames stay within 0..48 and output validates against animation.schema.json.

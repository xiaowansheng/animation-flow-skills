---
case_id: video-generation--missing-optional
skill: video-generation
types:
- task
- schema
- quality
- input
description: video-generation with some optional parameters omitted.
input:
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
  animation_plan:
    schema_version: 1.0.0
    animation_id: animation_min
    shot_id: shot_001
    fps: 24
    duration_frames: 48
    motions:
    - motion_id: motion_min
      character_id: firefly_001
      action: drift gently
      start_frame: 0
      end_frame: 48
      keyframes:
      - frame: 0
        pose: start
      - frame: 48
        pose: end
      interpolation: smooth
    camera_animation:
      type: static
      start_frame: 0
      end_frame: 48
      direction: none
  aspect_ratio: '9:16'
expected:
  status: completed
  schema: video-generation.schema.json
  must_include:
  - shot_id
  - prompt_components
  - duration_frames
  - fps
  - aspect_ratio
---

# Missing Optional Parameters — Aspect Ratio Only

## Scenario

Supplies aspect_ratio 9:16; omits references, frame inputs, duration/fps and backend_capabilities. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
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
  },
  "animation_plan": {
    "schema_version": "1.0.0",
    "animation_id": "animation_min",
    "shot_id": "shot_001",
    "fps": 24,
    "duration_frames": 48,
    "motions": [
      {
        "motion_id": "motion_min",
        "character_id": "firefly_001",
        "action": "drift gently",
        "start_frame": 0,
        "end_frame": 48,
        "keyframes": [
          {
            "frame": 0,
            "pose": "start"
          },
          {
            "frame": 48,
            "pose": "end"
          }
        ],
        "interpolation": "smooth"
      }
    ],
    "camera_animation": {
      "type": "static",
      "start_frame": 0,
      "end_frame": 48,
      "direction": "none"
    }
  },
  "aspect_ratio": "9:16"
}
```

## Expected Behavior

Return a completed output conforming to `video-generation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies aspect_ratio 9:16; omits references, frame inputs, duration/fps and backend_capabilities.
- [ ] Derives duration 48 and fps 24 from the animation plan and keeps 9:16.
- [ ] Output validates against video-generation.schema.json.

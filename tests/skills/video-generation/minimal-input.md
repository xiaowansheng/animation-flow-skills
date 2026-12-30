---
case_id: video-generation--minimal-input
skill: video-generation
types:
- task
- schema
- quality
- input
description: video-generation with minimal required input only.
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
expected:
  status: completed
  schema: video-generation.schema.json
  must_include:
  - video_generation_id
  - shot_id
  - prompt
  - prompt_components
  - reference_assets
  - duration_frames
  - fps
  - aspect_ratio
  - motion_requirements
  - result
---

# Minimal Input — Shot Plan and Animation Plan Only

## Scenario

character_references, scene_references, start/end frames, duration_frames, fps and aspect_ratio are omitted. The skill must still produce a complete, schema-valid output.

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
  }
}
```

## Expected Behavior

Return a completed output conforming to `video-generation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] character_references, scene_references, start/end frames, duration_frames, fps and aspect_ratio are omitted.
- [ ] Derives duration 48 and fps 24 from the animation plan; defaults aspect_ratio to 16:9.
- [ ] Includes all nine prompt_components and validates against video-generation.schema.json.

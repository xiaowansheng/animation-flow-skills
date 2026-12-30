---
case_id: video-generation--unsupported-capability
skill: video-generation
types:
- input
- constraint
- quality
description: Return UNSUPPORTED_CAPABILITY instead of assuming the backend supports the request.
input:
  shot_plan:
    shot_id: shot_040
    duration_frames: 120
    camera_plan:
      shot_type: medium_shot
      angle: eye_level
      movement: static
      movement_direction: none
      focus_target: character_robot
    composition:
      subject_position: center
      foreground: grassy ledge
      midground: garden robot
      background: greenhouse interior
    continuity:
      previous_shot: null
      next_shot: null
    generation_description: A garden robot waters a seedling in a warm greenhouse.
  animation_plan:
    animation_id: animation_040
    shot_id: shot_040
    fps: 60
    duration_frames: 120
    motions:
    - motion_id: motion_040_1
      character_id: character_robot
      action: tips watering can
      start_frame: 0
      end_frame: 90
      keyframes:
      - frame: 0
        pose: upright
      - frame: 45
        pose: tilted
      - frame: 90
        pose: pour
      interpolation: smooth
    camera_animation:
      type: static
      start_frame: 0
      end_frame: 120
      direction: none
  character_references:
  - character_id: character_robot
    asset_id: asset_robot_001
  scene_references:
  - scene_id: greenhouse_001
    asset_id: asset_greenhouse_001
  duration_frames: 120
  fps: 60
  aspect_ratio: '16:9'
  backend_capabilities:
  - image_reference
  - 24fps
  - duration_up_to_96_frames
  - '16:9'
expected:
  status: failed
  error_code: UNSUPPORTED_CAPABILITY
  recoverable: true
  details_include:
  - fps
  - duration_frames
---

# Video Generation — Unsupported 60 fps / 120-Frame Backend

## Scenario

The animation plan and request need 60 fps and 120 frames, but the supplied backend only supports 24 fps and up to 96 frames.

## Input (reference)

```json
{
  "shot_plan": {
    "shot_id": "shot_040",
    "duration_frames": 120,
    "camera_plan": {
      "shot_type": "medium_shot",
      "angle": "eye_level",
      "movement": "static",
      "movement_direction": "none",
      "focus_target": "character_robot"
    },
    "composition": {
      "subject_position": "center",
      "foreground": "grassy ledge",
      "midground": "garden robot",
      "background": "greenhouse interior"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": null
    },
    "generation_description": "A garden robot waters a seedling in a warm greenhouse."
  },
  "animation_plan": {
    "animation_id": "animation_040",
    "shot_id": "shot_040",
    "fps": 60,
    "duration_frames": 120,
    "motions": [
      {
        "motion_id": "motion_040_1",
        "character_id": "character_robot",
        "action": "tips watering can",
        "start_frame": 0,
        "end_frame": 90,
        "keyframes": [
          {
            "frame": 0,
            "pose": "upright"
          },
          {
            "frame": 45,
            "pose": "tilted"
          },
          {
            "frame": 90,
            "pose": "pour"
          }
        ],
        "interpolation": "smooth"
      }
    ],
    "camera_animation": {
      "type": "static",
      "start_frame": 0,
      "end_frame": 120,
      "direction": "none"
    }
  },
  "character_references": [
    {
      "character_id": "character_robot",
      "asset_id": "asset_robot_001"
    }
  ],
  "scene_references": [
    {
      "scene_id": "greenhouse_001",
      "asset_id": "asset_greenhouse_001"
    }
  ],
  "duration_frames": 120,
  "fps": 60,
  "aspect_ratio": "16:9",
  "backend_capabilities": [
    "image_reference",
    "24fps",
    "duration_up_to_96_frames",
    "16:9"
  ]
}
```

## Expected Behavior

Return a failed task using error code `UNSUPPORTED_CAPABILITY` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with UNSUPPORTED_CAPABILITY.
- [ ] Error identifies unsupported fps 60 and duration_frames 120 against backend limits.
- [ ] Does not silently downgrade fps/duration or assume model support.
- [ ] Suggests fallback (lower fps, split into shorter clips, or use a capable backend).

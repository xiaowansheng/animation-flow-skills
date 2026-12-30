---
case_id: video-generation--vertical-closeup
skill: video-generation
types:
- task
- schema
- quality
- constraint
- regression
description: Create a 9:16 30 fps 72-frame close-up brief.
input:
  shot_plan:
    shot_id: shot_020
    duration_frames: 72
    camera_plan:
      shot_type: close_up
      angle: eye_level
      movement: slow_push_in
      movement_direction: inward
      focus_target: character_owl
    composition:
      subject_position: center
      foreground: soft branch leaves
      midground: small owl
      background: night forest bokeh
    continuity:
      previous_shot: shot_019
      next_shot: shot_021
    generation_description: A close-up of a small owl turning its head as moonlight filters through leaves.
  animation_plan:
    animation_id: animation_020
    shot_id: shot_020
    fps: 30
    duration_frames: 72
    motions:
    - motion_id: motion_020_1
      character_id: character_owl
      action: slow head turn
      start_frame: 0
      end_frame: 60
      keyframes:
      - frame: 0
        pose: profile_left
      - frame: 30
        pose: front
      - frame: 60
        pose: profile_right
      interpolation: smooth
    camera_animation:
      type: slow_push_in
      start_frame: 0
      end_frame: 72
      direction: inward
  character_references:
  - character_id: character_owl
    asset_id: asset_owl_001
  scene_references:
  - scene_id: night_forest_001
    asset_id: asset_night_forest_001
  duration_frames: 72
  fps: 30
  aspect_ratio: '9:16'
  backend_capabilities:
  - image_reference
  - duration_up_to_120_frames
  - 30fps
  - '9:16'
expected:
  status: completed
  schema: video-generation.schema.json
  must_include:
  - shot_id
  - prompt
  - duration_frames
  - fps
  - aspect_ratio
  - motion_requirements
---

# Video Generation — Vertical Owl Close-Up

## Scenario

Generate the vertical close-up video brief for shot_020 with a slow head turn and gentle push-in.

## Input (reference)

```json
{
  "shot_plan": {
    "shot_id": "shot_020",
    "duration_frames": 72,
    "camera_plan": {
      "shot_type": "close_up",
      "angle": "eye_level",
      "movement": "slow_push_in",
      "movement_direction": "inward",
      "focus_target": "character_owl"
    },
    "composition": {
      "subject_position": "center",
      "foreground": "soft branch leaves",
      "midground": "small owl",
      "background": "night forest bokeh"
    },
    "continuity": {
      "previous_shot": "shot_019",
      "next_shot": "shot_021"
    },
    "generation_description": "A close-up of a small owl turning its head as moonlight filters through leaves."
  },
  "animation_plan": {
    "animation_id": "animation_020",
    "shot_id": "shot_020",
    "fps": 30,
    "duration_frames": 72,
    "motions": [
      {
        "motion_id": "motion_020_1",
        "character_id": "character_owl",
        "action": "slow head turn",
        "start_frame": 0,
        "end_frame": 60,
        "keyframes": [
          {
            "frame": 0,
            "pose": "profile_left"
          },
          {
            "frame": 30,
            "pose": "front"
          },
          {
            "frame": 60,
            "pose": "profile_right"
          }
        ],
        "interpolation": "smooth"
      }
    ],
    "camera_animation": {
      "type": "slow_push_in",
      "start_frame": 0,
      "end_frame": 72,
      "direction": "inward"
    }
  },
  "character_references": [
    {
      "character_id": "character_owl",
      "asset_id": "asset_owl_001"
    }
  ],
  "scene_references": [
    {
      "scene_id": "night_forest_001",
      "asset_id": "asset_night_forest_001"
    }
  ],
  "duration_frames": 72,
  "fps": 30,
  "aspect_ratio": "9:16",
  "backend_capabilities": [
    "image_reference",
    "duration_up_to_120_frames",
    "30fps",
    "9:16"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `video-generation.schema.json`.

## Evaluation Checks

- [ ] duration_frames 72, fps 30, aspect_ratio 9:16.
- [ ] Prompt covers close-up owl head turn, moonlight, push-in and vertical composition.
- [ ] motion_requirements reflect slow head turn and stable character identity.
- [ ] Capabilities check passes for 9:16/30fps/72 frames.

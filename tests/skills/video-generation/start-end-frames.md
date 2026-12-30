---
case_id: video-generation--start-end-frames
skill: video-generation
types:
- task
- schema
- quality
- constraint
description: Declare first/last frame conditioning and reference both frame assets.
input:
  shot_plan:
    shot_id: shot_030
    duration_frames: 120
    camera_plan:
      shot_type: wide_shot
      angle: eye_level
      movement: static
      movement_direction: none
      focus_target: character_fox
    composition:
      subject_position: left_third moving to right_third
      foreground: bamboo leaves
      midground: fox crossing a bridge
      background: lantern-lit grove
    continuity:
      previous_shot: shot_029
      next_shot: shot_031
    generation_description: A fox walks left to right across a small bridge from one marked position to another.
  animation_plan:
    animation_id: animation_030
    shot_id: shot_030
    fps: 24
    duration_frames: 120
    motions:
    - motion_id: motion_030_1
      character_id: character_fox
      action: walk left to right
      start_frame: 0
      end_frame: 120
      keyframes:
      - frame: 0
        pose: start_mark
      - frame: 60
        pose: mid_bridge
      - frame: 120
        pose: end_mark
      interpolation: ease_in_out
    camera_animation:
      type: static
      start_frame: 0
      end_frame: 120
      direction: none
  start_frame: asset_shot030_start
  end_frame: asset_shot030_end
  character_references:
  - character_id: character_fox
    asset_id: asset_fox_001
  scene_references:
  - scene_id: bamboo_bridge_001
    asset_id: asset_bridge_001
  duration_frames: 120
  fps: 24
  aspect_ratio: '16:9'
  backend_capabilities:
  - image_reference
  - first_last_frame_conditioning
  - duration_up_to_144_frames
  - 24fps
  - '16:9'
expected:
  status: completed
  schema: video-generation.schema.json
  must_include:
  - start_frame_asset
  - end_frame_asset
  - capability_requirements
  - reference_assets
---

# Video Generation — Start and End Frame Conditioning

## Scenario

Generate shot_030's video brief using explicit start and end frame images for a fox crossing a bridge.

## Input (reference)

```json
{
  "shot_plan": {
    "shot_id": "shot_030",
    "duration_frames": 120,
    "camera_plan": {
      "shot_type": "wide_shot",
      "angle": "eye_level",
      "movement": "static",
      "movement_direction": "none",
      "focus_target": "character_fox"
    },
    "composition": {
      "subject_position": "left_third moving to right_third",
      "foreground": "bamboo leaves",
      "midground": "fox crossing a bridge",
      "background": "lantern-lit grove"
    },
    "continuity": {
      "previous_shot": "shot_029",
      "next_shot": "shot_031"
    },
    "generation_description": "A fox walks left to right across a small bridge from one marked position to another."
  },
  "animation_plan": {
    "animation_id": "animation_030",
    "shot_id": "shot_030",
    "fps": 24,
    "duration_frames": 120,
    "motions": [
      {
        "motion_id": "motion_030_1",
        "character_id": "character_fox",
        "action": "walk left to right",
        "start_frame": 0,
        "end_frame": 120,
        "keyframes": [
          {
            "frame": 0,
            "pose": "start_mark"
          },
          {
            "frame": 60,
            "pose": "mid_bridge"
          },
          {
            "frame": 120,
            "pose": "end_mark"
          }
        ],
        "interpolation": "ease_in_out"
      }
    ],
    "camera_animation": {
      "type": "static",
      "start_frame": 0,
      "end_frame": 120,
      "direction": "none"
    }
  },
  "start_frame": "asset_shot030_start",
  "end_frame": "asset_shot030_end",
  "character_references": [
    {
      "character_id": "character_fox",
      "asset_id": "asset_fox_001"
    }
  ],
  "scene_references": [
    {
      "scene_id": "bamboo_bridge_001",
      "asset_id": "asset_bridge_001"
    }
  ],
  "duration_frames": 120,
  "fps": 24,
  "aspect_ratio": "16:9",
  "backend_capabilities": [
    "image_reference",
    "first_last_frame_conditioning",
    "duration_up_to_144_frames",
    "24fps",
    "16:9"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `video-generation.schema.json`.

## Evaluation Checks

- [ ] Output declares start_frame_asset asset_shot030_start and end_frame_asset asset_shot030_end.
- [ ] Both frame assets are included in reference_assets alongside character/scene references.
- [ ] capability_requirements includes first_last_frame_conditioning and is satisfied by backend_capabilities.
- [ ] Prompt describes progression from start mark to end mark; no unsupported assumptions.

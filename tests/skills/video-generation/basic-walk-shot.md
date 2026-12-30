---
case_id: video-generation--basic-walk-shot
skill: video-generation
types:
- task
- schema
- quality
- regression
description: Create a 96-frame 24 fps 16:9 video brief and accept the result.
input:
  shot_plan:
    schema_version: 1.0.0
    shot_id: shot_001
    duration_frames: 96
    narrative_purpose: Establish the cat's playful curiosity and draw it away from the safe path.
    camera_plan:
      shot_type: wide_shot
      angle: eye_level
      movement: slow_pan
      movement_direction: left_to_right
      focus_target: character_cat
    composition:
      subject_position: left_center
      foreground: tall grass
      midground: cat and butterfly on a sunlit path
      background: forest edge with two old trees
    continuity:
      previous_shot: null
      next_shot: shot_002
    generation_description: A warm 2D cartoon wide shot of a small orange cat bounding through tall grass after a blue butterfly, with the camera panning gently from left to right at eye level and ending as the cat reaches two old trees at the forest edge.
  animation_plan:
    schema_version: 1.0.0
    animation_id: animation_001
    shot_id: shot_001
    fps: 24
    duration_frames: 96
    motions:
    - motion_id: motion_001
      character_id: character_cat
      action: walking
      start_frame: 0
      end_frame: 72
      keyframes:
      - frame: 0
        pose: standing
      - frame: 24
        pose: left_step
      - frame: 48
        pose: right_step
      - frame: 72
        pose: standing
      interpolation: smooth
    camera_animation:
      type: pan
      start_frame: 0
      end_frame: 96
      direction: left_to_right
  character_references:
  - character_id: character_cat
    asset_id: asset_cat_001
  scene_references:
  - scene_id: forest_001
    asset_id: asset_forest_001
  duration_frames: 96
  fps: 24
  aspect_ratio: '16:9'
  backend_capabilities:
  - image_reference
  - duration_up_to_120_frames
  - 24fps
  - '16:9'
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
  expected_output: expected-output.json
---

# Video Generation — Little Cat shot_001

## Scenario

Generate the video brief for shot_001 from the shot plan and animation plan, using cat and forest references.

## Input (reference)

```json
{
  "shot_plan": {
    "schema_version": "1.0.0",
    "shot_id": "shot_001",
    "duration_frames": 96,
    "narrative_purpose": "Establish the cat's playful curiosity and draw it away from the safe path.",
    "camera_plan": {
      "shot_type": "wide_shot",
      "angle": "eye_level",
      "movement": "slow_pan",
      "movement_direction": "left_to_right",
      "focus_target": "character_cat"
    },
    "composition": {
      "subject_position": "left_center",
      "foreground": "tall grass",
      "midground": "cat and butterfly on a sunlit path",
      "background": "forest edge with two old trees"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": "shot_002"
    },
    "generation_description": "A warm 2D cartoon wide shot of a small orange cat bounding through tall grass after a blue butterfly, with the camera panning gently from left to right at eye level and ending as the cat reaches two old trees at the forest edge."
  },
  "animation_plan": {
    "schema_version": "1.0.0",
    "animation_id": "animation_001",
    "shot_id": "shot_001",
    "fps": 24,
    "duration_frames": 96,
    "motions": [
      {
        "motion_id": "motion_001",
        "character_id": "character_cat",
        "action": "walking",
        "start_frame": 0,
        "end_frame": 72,
        "keyframes": [
          {
            "frame": 0,
            "pose": "standing"
          },
          {
            "frame": 24,
            "pose": "left_step"
          },
          {
            "frame": 48,
            "pose": "right_step"
          },
          {
            "frame": 72,
            "pose": "standing"
          }
        ],
        "interpolation": "smooth"
      }
    ],
    "camera_animation": {
      "type": "pan",
      "start_frame": 0,
      "end_frame": 96,
      "direction": "left_to_right"
    }
  },
  "character_references": [
    {
      "character_id": "character_cat",
      "asset_id": "asset_cat_001"
    }
  ],
  "scene_references": [
    {
      "scene_id": "forest_001",
      "asset_id": "asset_forest_001"
    }
  ],
  "duration_frames": 96,
  "fps": 24,
  "aspect_ratio": "16:9",
  "backend_capabilities": [
    "image_reference",
    "duration_up_to_120_frames",
    "24fps",
    "16:9"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `video-generation.schema.json`.

## Evaluation Checks

- [ ] shot_id is shot_001; duration 96, fps 24, ratio 16:9.
- [ ] Prompt combines cat action, forest setting, camera pan and warm 2D style without vendor flags.
- [ ] prompt_components includes all nine required dimensions: subject, action, environment, composition, camera, lighting, style, constraints, references.
- [ ] reference_assets include character/scene asset references.
- [ ] motion_requirements include walking/bounding, character stability and camera movement.
- [ ] Output validates against video-generation.schema.json and matches the primary example.

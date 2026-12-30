---
case_id: animation-planning--static-hold
skill: animation-planning
types:
- task
- schema
- quality
- constraint
description: Plan a restrained static camera hold with minimal motion.
input:
  storyboard:
    storyboard_id: storyboard_hold_001
    aspect_ratio: '16:9'
    fps: 24
    shots:
    - shot_id: shot_060
      scene_id: scene_060
      duration_frames: 48
      shot_type: close_up
      camera_angle: eye_level
      composition: Cat centered, butterfly resting on its nose.
      visual_description: The cat sits very still as a butterfly settles on its nose, then blinks.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat holds still and blinks.
      dialogue: null
  shot_plan:
    shot_id: shot_060
    duration_frames: 48
    camera_plan:
      shot_type: close_up
      angle: eye_level
      movement: static
      movement_direction: none
      focus_target: character_cat
    composition:
      subject_position: center
      foreground: soft grass tips
      midground: cat's face and butterfly
      background: blurred forest green
    continuity:
      previous_shot: null
      next_shot: null
    generation_description: A quiet close-up hold of the cat blinking while a butterfly rests on its nose.
  character_profiles:
  - schema_version: 1.0.0
    character_id: character_cat
    name: Little Cat
    role: Protagonist
    species: Cat
    age: Young kitten
    personality:
    - Curious
    - Friendly
    - Brave
    appearance:
      body_shape: Small and round
      fur_color: Orange
      eye_color: Green
      distinctive_features:
      - White chest
      - Small red scarf
      main_color: orange
    color_palette:
    - '#F4A340'
    - '#FFFFFF'
    - '#D94B40'
    design_views:
    - front
    - side
    - back
    expressions:
    - happy
    - sad
    - surprised
    - angry
    visual_style: 2D cartoon
    identity_constraints:
    - Small round body
    - Orange fur
    - Green eyes
    - White chest
    - Small red scarf
    reference_assets:
    - asset_cat_001
  duration_frames: 48
  fps: 24
  motion_style: limited
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - motions
  - camera_animation
---

# Animation Planning — Quiet Hold with Blink (48 frames)

## Scenario

Plan shot_060: a 48-frame close-up hold where the cat sits still and blinks once; use limited animation.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_hold_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "shots": [
      {
        "shot_id": "shot_060",
        "scene_id": "scene_060",
        "duration_frames": 48,
        "shot_type": "close_up",
        "camera_angle": "eye_level",
        "composition": "Cat centered, butterfly resting on its nose.",
        "visual_description": "The cat sits very still as a butterfly settles on its nose, then blinks.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat holds still and blinks.",
        "dialogue": null
      }
    ]
  },
  "shot_plan": {
    "shot_id": "shot_060",
    "duration_frames": 48,
    "camera_plan": {
      "shot_type": "close_up",
      "angle": "eye_level",
      "movement": "static",
      "movement_direction": "none",
      "focus_target": "character_cat"
    },
    "composition": {
      "subject_position": "center",
      "foreground": "soft grass tips",
      "midground": "cat's face and butterfly",
      "background": "blurred forest green"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": null
    },
    "generation_description": "A quiet close-up hold of the cat blinking while a butterfly rests on its nose."
  },
  "character_profiles": [
    {
      "schema_version": "1.0.0",
      "character_id": "character_cat",
      "name": "Little Cat",
      "role": "Protagonist",
      "species": "Cat",
      "age": "Young kitten",
      "personality": [
        "Curious",
        "Friendly",
        "Brave"
      ],
      "appearance": {
        "body_shape": "Small and round",
        "fur_color": "Orange",
        "eye_color": "Green",
        "distinctive_features": [
          "White chest",
          "Small red scarf"
        ],
        "main_color": "orange"
      },
      "color_palette": [
        "#F4A340",
        "#FFFFFF",
        "#D94B40"
      ],
      "design_views": [
        "front",
        "side",
        "back"
      ],
      "expressions": [
        "happy",
        "sad",
        "surprised",
        "angry"
      ],
      "visual_style": "2D cartoon",
      "identity_constraints": [
        "Small round body",
        "Orange fur",
        "Green eyes",
        "White chest",
        "Small red scarf"
      ],
      "reference_assets": [
        "asset_cat_001"
      ]
    }
  ],
  "duration_frames": 48,
  "fps": 24,
  "motion_style": "limited"
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json`.

## Evaluation Checks

- [ ] camera_animation type is static with direction none and bounds within 0..48.
- [ ] Motion is minimal (a short blink/settle), using step or smooth interpolation appropriately.
- [ ] All keyframes are inside the motion range and sorted.
- [ ] Duration is 48 frames at 24 fps (2 seconds).

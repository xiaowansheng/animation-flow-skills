---
case_id: animation-planning--camera-pan
skill: animation-planning
types:
- task
- schema
- quality
- regression
description: Plan a 144-frame left-to-right pan with matching character walk.
input:
  storyboard:
    storyboard_id: storyboard_pan_001
    aspect_ratio: '16:9'
    fps: 24
    shots:
    - shot_id: shot_050
      scene_id: scene_050
      duration_frames: 144
      shot_type: wide_shot
      camera_angle: eye_level
      composition: Cat starts left and walks along a garden path toward the right third.
      visual_description: The cat strolls past flower beds while the camera pans to reveal a sunny gate.
      character_ids:
      - character_cat
      environment_id: garden_001
      action: The cat walks left to right toward a garden gate.
      dialogue: null
  shot_plan:
    shot_id: shot_050
    duration_frames: 144
    camera_plan:
      shot_type: wide_shot
      angle: eye_level
      movement: slow_pan
      movement_direction: left_to_right
      focus_target: character_cat
    composition:
      subject_position: left_third
      foreground: flower bed
      midground: garden path and cat
      background: sunny gate
    continuity:
      previous_shot: null
      next_shot: null
    generation_description: A slow left-to-right pan accompanies the cat walking toward a garden gate.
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
  duration_frames: 144
  fps: 24
  motion_style: gentle
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - motions
  - camera_animation
---

# Animation Planning — Walk with Slow Pan (144 frames)

## Scenario

Plan shot_050: the cat walks along a garden path while the camera pans slowly left to right for 144 frames.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_pan_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "shots": [
      {
        "shot_id": "shot_050",
        "scene_id": "scene_050",
        "duration_frames": 144,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "composition": "Cat starts left and walks along a garden path toward the right third.",
        "visual_description": "The cat strolls past flower beds while the camera pans to reveal a sunny gate.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "garden_001",
        "action": "The cat walks left to right toward a garden gate.",
        "dialogue": null
      }
    ]
  },
  "shot_plan": {
    "shot_id": "shot_050",
    "duration_frames": 144,
    "camera_plan": {
      "shot_type": "wide_shot",
      "angle": "eye_level",
      "movement": "slow_pan",
      "movement_direction": "left_to_right",
      "focus_target": "character_cat"
    },
    "composition": {
      "subject_position": "left_third",
      "foreground": "flower bed",
      "midground": "garden path and cat",
      "background": "sunny gate"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": null
    },
    "generation_description": "A slow left-to-right pan accompanies the cat walking toward a garden gate."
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
  "duration_frames": 144,
  "fps": 24,
  "motion_style": "gentle"
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json`.

## Evaluation Checks

- [ ] camera_animation type is pan, direction left_to_right, bounds within 0..144.
- [ ] Cat walk motion has ordered keyframes and remains inside 0..144.
- [ ] Motion direction and pan direction reinforce each other without pushing subject out of frame.
- [ ] fps is 24 and duration_frames is 144.

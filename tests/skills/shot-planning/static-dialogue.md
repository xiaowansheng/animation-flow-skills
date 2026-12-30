---
case_id: shot-planning--static-dialogue
skill: shot-planning
types:
- task
- schema
- quality
- constraint
description: Respect a locked-off camera preference for a two-character dialogue shot.
input:
  storyboard:
    storyboard_id: storyboard_dialogue_001
    aspect_ratio: '16:9'
    fps: 24
    shots:
    - shot_id: shot_029
      scene_id: scene_040
      duration_frames: 60
      shot_type: wide_shot
      camera_angle: eye_level
      composition: Two figures face each other across a rooftop at dusk.
      visual_description: Mira and Tom stand apart on a rooftop as city lights begin to glow.
      character_ids:
      - character_mira
      - character_tom
      environment_id: rooftop_001
      action: They face each other in silence.
      dialogue: null
    - shot_id: shot_030
      scene_id: scene_040
      duration_frames: 120
      shot_type: medium_shot
      camera_angle: eye_level
      composition: A balanced two-shot with Mira left and Tom right, skyline behind.
      visual_description: Mira and Tom talk quietly on the rooftop, holding a folded map between them.
      character_ids:
      - character_mira
      - character_tom
      environment_id: rooftop_001
      action: They discuss which route to take and point at the map.
      dialogue:
      - character_id: character_mira
        text: Which way leads to the harbor?
        type: dialogue
      - character_id: character_tom
        text: Follow the lights.
        type: dialogue
    - shot_id: shot_031
      scene_id: scene_040
      duration_frames: 60
      shot_type: wide_shot
      camera_angle: high_angle
      composition: Mira and Tom walk toward the right edge as the city opens below.
      visual_description: The pair walk off toward the glowing harbor district.
      character_ids:
      - character_mira
      - character_tom
      environment_id: rooftop_001
      action: They walk toward the harbor.
      dialogue: null
  shot_description: shot_030
  visual_style: Warm 2D cartoon
  camera_preferences:
  - locked off
  - static camera
  - eye level
  duration_frames: 120
expected:
  status: completed
  schema: shot.schema.json
  must_include:
  - camera_plan
  - composition
  - continuity
---

# Shot Planning — Locked-Off Two-Shot Dialogue

## Scenario

Plan shot_030, a quiet rooftop conversation between Mira and Tom. The director requests a locked-off camera.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_dialogue_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "shots": [
      {
        "shot_id": "shot_029",
        "scene_id": "scene_040",
        "duration_frames": 60,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "composition": "Two figures face each other across a rooftop at dusk.",
        "visual_description": "Mira and Tom stand apart on a rooftop as city lights begin to glow.",
        "character_ids": [
          "character_mira",
          "character_tom"
        ],
        "environment_id": "rooftop_001",
        "action": "They face each other in silence.",
        "dialogue": null
      },
      {
        "shot_id": "shot_030",
        "scene_id": "scene_040",
        "duration_frames": 120,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "A balanced two-shot with Mira left and Tom right, skyline behind.",
        "visual_description": "Mira and Tom talk quietly on the rooftop, holding a folded map between them.",
        "character_ids": [
          "character_mira",
          "character_tom"
        ],
        "environment_id": "rooftop_001",
        "action": "They discuss which route to take and point at the map.",
        "dialogue": [
          {
            "character_id": "character_mira",
            "text": "Which way leads to the harbor?",
            "type": "dialogue"
          },
          {
            "character_id": "character_tom",
            "text": "Follow the lights.",
            "type": "dialogue"
          }
        ]
      },
      {
        "shot_id": "shot_031",
        "scene_id": "scene_040",
        "duration_frames": 60,
        "shot_type": "wide_shot",
        "camera_angle": "high_angle",
        "composition": "Mira and Tom walk toward the right edge as the city opens below.",
        "visual_description": "The pair walk off toward the glowing harbor district.",
        "character_ids": [
          "character_mira",
          "character_tom"
        ],
        "environment_id": "rooftop_001",
        "action": "They walk toward the harbor.",
        "dialogue": null
      }
    ]
  },
  "shot_description": "shot_030",
  "visual_style": "Warm 2D cartoon",
  "camera_preferences": [
    "locked off",
    "static camera",
    "eye level"
  ],
  "duration_frames": 120
}
```

## Expected Behavior

Return a completed output conforming to `shot.schema.json`.

## Evaluation Checks

- [ ] camera_plan.movement is static and movement_direction is none (locked-off request honored).
- [ ] Composition keeps both characters readable in a balanced two-shot.
- [ ] Continuity links previous_shot shot_029 and next_shot shot_031.
- [ ] Focus target references a valid character (character_mira or character_tom).
- [ ] No extra movement or invented dialogue is added.

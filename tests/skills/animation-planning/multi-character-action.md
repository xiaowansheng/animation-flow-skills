---
case_id: animation-planning--multi-character-action
skill: animation-planning
types:
- task
- schema
- quality
- constraint
- regression
description: Coordinate two overlapping character motions within 120 frames.
input:
  storyboard:
    storyboard_id: storyboard_pass_001
    aspect_ratio: '16:9'
    fps: 24
    shots:
    - shot_id: shot_040
      scene_id: scene_040
      duration_frames: 120
      shot_type: medium_shot
      camera_angle: eye_level
      composition: Mira left, Tom right, passing a wrapped parcel across frame center.
      visual_description: Mira tosses a wrapped parcel to Tom, who catches it and laughs.
      character_ids:
      - character_mira
      - character_tom
      environment_id: workshop_001
      action: Mira throws the parcel; Tom catches it.
      dialogue: null
  shot_plan:
    shot_id: shot_040
    duration_frames: 120
    camera_plan:
      shot_type: medium_shot
      angle: eye_level
      movement: static
      movement_direction: none
      focus_target: character_mira
    composition:
      subject_position: center
      foreground: workbench edge
      midground: Mira and Tom
      background: workshop shelves
    continuity:
      previous_shot: null
      next_shot: null
    generation_description: Two friends toss a parcel in a warm workshop medium shot.
  character_profiles:
  - character_id: character_mira
    name: Mira
    species: Human
  - character_id: character_tom
    name: Tom
    species: Human
  duration_frames: 120
  fps: 24
  motion_style: snappy
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - motions
  - camera_animation
---

# Animation Planning — Two-Character Parcel Pass

## Scenario

Plan shot_040: Mira throws a parcel and Tom catches it over 120 frames at 24 fps with a snappy style.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_pass_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "shots": [
      {
        "shot_id": "shot_040",
        "scene_id": "scene_040",
        "duration_frames": 120,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "Mira left, Tom right, passing a wrapped parcel across frame center.",
        "visual_description": "Mira tosses a wrapped parcel to Tom, who catches it and laughs.",
        "character_ids": [
          "character_mira",
          "character_tom"
        ],
        "environment_id": "workshop_001",
        "action": "Mira throws the parcel; Tom catches it.",
        "dialogue": null
      }
    ]
  },
  "shot_plan": {
    "shot_id": "shot_040",
    "duration_frames": 120,
    "camera_plan": {
      "shot_type": "medium_shot",
      "angle": "eye_level",
      "movement": "static",
      "movement_direction": "none",
      "focus_target": "character_mira"
    },
    "composition": {
      "subject_position": "center",
      "foreground": "workbench edge",
      "midground": "Mira and Tom",
      "background": "workshop shelves"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": null
    },
    "generation_description": "Two friends toss a parcel in a warm workshop medium shot."
  },
  "character_profiles": [
    {
      "character_id": "character_mira",
      "name": "Mira",
      "species": "Human"
    },
    {
      "character_id": "character_tom",
      "name": "Tom",
      "species": "Human"
    }
  ],
  "duration_frames": 120,
  "fps": 24,
  "motion_style": "snappy"
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json`.

## Evaluation Checks

- [ ] Plan contains coordinated motions for both character_mira and character_tom (or a valid prop/secondary motion).
- [ ] Throw and catch timing overlap logically (Mira releases before Tom catches).
- [ ] Every motion and keyframe lies within 0..120 frames; keyframes sorted.
- [ ] Camera stays static within 0..120.

---
case_id: storyboard-generation--dialogue-scene
skill: storyboard-generation
types:
- task
- schema
- quality
- constraint
description: Board a two-character dialogue scene with correct character references.
input:
  script:
    script_id: script_lost_kite
    title: The Lost Kite
    fps: 24
    scenes:
    - scene_id: scene_020
      location: Hilltop
      time_of_day: Windy afternoon
      duration_frames: 168
      action: Mira holds a tangled kite string while Tom points at the kite caught in a tree.
      dialogue:
      - character_id: character_mira
        text: Can you reach it?
        type: dialogue
      - character_id: character_tom
        text: Hold the string tight!
        type: dialogue
      sound_cues:
      - Wind gusts
      - String humming
    - scene_id: scene_021
      location: Tree branch
      time_of_day: Windy afternoon
      duration_frames: 216
      action: Tom climbs to the branch and frees the kite; Mira cheers as it lifts into the sky.
      dialogue:
      - character_id: character_mira
        text: You got it!
        type: dialogue
      sound_cues:
      - Leaves rustling
      - Happy laugh
      - Kite flapping
  visual_style: Warm 2D cartoon
  characters:
  - character_id: character_mira
    name: Mira
  - character_id: character_tom
    name: Tom
  scenes:
  - scene_id: scene_020
    location: Hilltop
    environment_id: hilltop_001
  - scene_id: scene_021
    location: Tree branch
    environment_id: hilltop_001
  aspect_ratio: '16:9'
  fps: 24
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - shots
---

# Storyboard Generation — The Lost Kite (384 frames)

## Scenario

The Lost Kite has Mira and Tom working together to free a kite. Board 16 seconds at 24 fps carrying their dialogue.

## Input (reference)

```json
{
  "script": {
    "script_id": "script_lost_kite",
    "title": "The Lost Kite",
    "fps": 24,
    "scenes": [
      {
        "scene_id": "scene_020",
        "location": "Hilltop",
        "time_of_day": "Windy afternoon",
        "duration_frames": 168,
        "action": "Mira holds a tangled kite string while Tom points at the kite caught in a tree.",
        "dialogue": [
          {
            "character_id": "character_mira",
            "text": "Can you reach it?",
            "type": "dialogue"
          },
          {
            "character_id": "character_tom",
            "text": "Hold the string tight!",
            "type": "dialogue"
          }
        ],
        "sound_cues": [
          "Wind gusts",
          "String humming"
        ]
      },
      {
        "scene_id": "scene_021",
        "location": "Tree branch",
        "time_of_day": "Windy afternoon",
        "duration_frames": 216,
        "action": "Tom climbs to the branch and frees the kite; Mira cheers as it lifts into the sky.",
        "dialogue": [
          {
            "character_id": "character_mira",
            "text": "You got it!",
            "type": "dialogue"
          }
        ],
        "sound_cues": [
          "Leaves rustling",
          "Happy laugh",
          "Kite flapping"
        ]
      }
    ]
  },
  "visual_style": "Warm 2D cartoon",
  "characters": [
    {
      "character_id": "character_mira",
      "name": "Mira"
    },
    {
      "character_id": "character_tom",
      "name": "Tom"
    }
  ],
  "scenes": [
    {
      "scene_id": "scene_020",
      "location": "Hilltop",
      "environment_id": "hilltop_001"
    },
    {
      "scene_id": "scene_021",
      "location": "Tree branch",
      "environment_id": "hilltop_001"
    }
  ],
  "aspect_ratio": "16:9",
  "fps": 24
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json`.

## Evaluation Checks

- [ ] Total duration is 384 frames (7 s + 9 s at 24 fps = 168 + 216).
- [ ] Only valid character IDs character_mira and character_tom appear.
- [ ] Dialogue lines are carried into the appropriate shots (not dropped or duplicated).
- [ ] Coverage uses shot/reverse or two-shot logic preserving eyelines.

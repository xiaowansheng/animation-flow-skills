---
case_id: script-writing--short-format
skill: script-writing
types:
- task
- schema
- quality
- constraint
description: Script a 10-second micro-short with minimal dialogue and scenes.
input:
  story:
    story_id: story_sneeze
    title: The Sneeze
    synopsis: A cat's giant sneeze wakes a sleeping mouse, who offers the cat a tiny piece of cheese.
    acts:
    - act_id: act_001
      name: Beginning
      description: A mouse sleeps beside a cheese wedge while a cat watches.
      duration_frames: 72
    - act_id: act_002
      name: Conflict
      description: The cat sneezes and startles the mouse awake.
      duration_frames: 96
    - act_id: act_003
      name: Resolution
      description: The mouse laughs and shares its cheese.
      duration_frames: 72
    ending: The cat and mouse share a tiny snack.
    character_ids:
    - character_cat_short
    - character_mouse
  characters:
  - character_id: character_cat_short
    name: Cat
  - character_id: character_mouse
    name: Mouse
  duration_frames: 240
  fps: 24
  dialogue_language: en
  target_audience: Children
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - scenes
---

# Script Writing — The Sneeze (10 s, 240 frames)

## Scenario

A cat sneezes and wakes a sleeping mouse; the mouse shares its cheese. Tight 10-second runtime.

## Input (reference)

```json
{
  "story": {
    "story_id": "story_sneeze",
    "title": "The Sneeze",
    "synopsis": "A cat's giant sneeze wakes a sleeping mouse, who offers the cat a tiny piece of cheese.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "A mouse sleeps beside a cheese wedge while a cat watches.",
        "duration_frames": 72
      },
      {
        "act_id": "act_002",
        "name": "Conflict",
        "description": "The cat sneezes and startles the mouse awake.",
        "duration_frames": 96
      },
      {
        "act_id": "act_003",
        "name": "Resolution",
        "description": "The mouse laughs and shares its cheese.",
        "duration_frames": 72
      }
    ],
    "ending": "The cat and mouse share a tiny snack.",
    "character_ids": [
      "character_cat_short",
      "character_mouse"
    ]
  },
  "characters": [
    {
      "character_id": "character_cat_short",
      "name": "Cat"
    },
    {
      "character_id": "character_mouse",
      "name": "Mouse"
    }
  ],
  "duration_frames": 240,
  "fps": 24,
  "dialogue_language": "en",
  "target_audience": "Children"
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json`.

## Evaluation Checks

- [ ] Uses at most 2 scenes for the 10-second runtime.
- [ ] Scene duration_frames sum to 240 frames (10 s @ 24 fps).
- [ ] Dialogue is minimal (at most one short line per scene) or absent.
- [ ] IDs character_cat_short and character_mouse are used correctly if dialogue appears.

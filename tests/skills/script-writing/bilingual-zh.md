---
case_id: script-writing--bilingual-zh
skill: script-writing
types:
- task
- schema
- quality
- constraint
- regression
description: Write all dialogue and narration in Simplified Chinese for a 20-second short.
input:
  story:
    story_id: story_fox
    title: The Lantern Fox
    synopsis: A young fox follows a drifting lantern through a bamboo grove, trades a bright berry for directions, and finds the path home.
    acts:
    - act_id: act_001
      name: Beginning
      description: The fox spots a drifting lantern in the bamboo grove.
      duration_frames: 144
    - act_id: act_002
      name: Conflict
      description: The path splits and the fox trades a bright berry for directions.
      duration_frames: 192
    - act_id: act_003
      name: Resolution
      description: The lantern lights the way home.
      duration_frames: 144
    ending: The fox arrives home with the lantern's glow behind it.
    character_ids:
    - character_fox
  characters:
  - character_id: character_fox
    name: 小狐狸
  duration_frames: 480
  fps: 24
  dialogue_language: zh-CN
  target_audience: Children 5-8
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - fps
  - scenes
  - dialogue_language
---

# Script Writing — The Lantern Fox (zh-CN, 20 s, 480 frames)

## Scenario

A young fox trades a glowing lantern for help finding its way home. Dialogue must be in Simplified Chinese.

## Input (reference)

```json
{
  "story": {
    "story_id": "story_fox",
    "title": "The Lantern Fox",
    "synopsis": "A young fox follows a drifting lantern through a bamboo grove, trades a bright berry for directions, and finds the path home.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "The fox spots a drifting lantern in the bamboo grove.",
        "duration_frames": 144
      },
      {
        "act_id": "act_002",
        "name": "Conflict",
        "description": "The path splits and the fox trades a bright berry for directions.",
        "duration_frames": 192
      },
      {
        "act_id": "act_003",
        "name": "Resolution",
        "description": "The lantern lights the way home.",
        "duration_frames": 144
      }
    ],
    "ending": "The fox arrives home with the lantern's glow behind it.",
    "character_ids": [
      "character_fox"
    ]
  },
  "characters": [
    {
      "character_id": "character_fox",
      "name": "小狐狸"
    }
  ],
  "duration_frames": 480,
  "fps": 24,
  "dialogue_language": "zh-CN",
  "target_audience": "Children 5-8"
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json`.

## Evaluation Checks

- [ ] dialogue_language is zh-CN and all dialogue/narration text is in Simplified Chinese.
- [ ] Character ID character_fox is used consistently.
- [ ] Scene duration_frames sum to 480 frames (20 s @ 24 fps).
- [ ] Scene count is compact (2-4 scenes) for the runtime.

---
case_id: script-writing--silent-action
skill: script-writing
types:
- task
- schema
- quality
- constraint
description: Write a dialogue-free script carried by visible action and sound cues.
input:
  story:
    story_id: story_seed
    title: The Sidewalk Garden
    synopsis: A seed wedged in a sidewalk crack survives footsteps and rain, then opens into a small flower that stops a child in her tracks.
    acts:
    - act_id: act_001
      name: Beginning
      description: Rainwater gathers around a seed in a sidewalk crack.
      duration_frames: 120
    - act_id: act_002
      name: Conflict
      description: Footsteps shake the crack and the seed nearly washes away.
      duration_frames: 120
    - act_id: act_003
      name: Resolution
      description: Morning sun reaches the sprout and a child pauses to protect it.
      duration_frames: 120
    ending: A single bright flower opens through the concrete.
    character_ids: []
  duration_frames: 360
  fps: 24
  dialogue_language: en
  target_audience: General family
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - scenes
---

# Script Writing — The Sidewalk Garden (15 s, 360 frames)

## Scenario

A seed grows through a crack in a city sidewalk over one rainy day. The scene must be told without spoken dialogue.

## Input (reference)

```json
{
  "story": {
    "story_id": "story_seed",
    "title": "The Sidewalk Garden",
    "synopsis": "A seed wedged in a sidewalk crack survives footsteps and rain, then opens into a small flower that stops a child in her tracks.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "Rainwater gathers around a seed in a sidewalk crack.",
        "duration_frames": 120
      },
      {
        "act_id": "act_002",
        "name": "Conflict",
        "description": "Footsteps shake the crack and the seed nearly washes away.",
        "duration_frames": 120
      },
      {
        "act_id": "act_003",
        "name": "Resolution",
        "description": "Morning sun reaches the sprout and a child pauses to protect it.",
        "duration_frames": 120
      }
    ],
    "ending": "A single bright flower opens through the concrete.",
    "character_ids": []
  },
  "duration_frames": 360,
  "fps": 24,
  "dialogue_language": "en",
  "target_audience": "General family"
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json`.

## Evaluation Checks

- [ ] Dialogue arrays are empty; story is carried by action and sound cues.
- [ ] Scenes describe visible weather, motion and consequences.
- [ ] Scene duration_frames sum to 360 frames (15 s @ 24 fps).
- [ ] Sound cues carry rain, footsteps and growth.

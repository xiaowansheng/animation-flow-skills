---
case_id: story-writing--wordless-robot
skill: story-writing
types:
- task
- schema
- quality
- constraint
description: Write a visual, wordless story where action carries the conflict.
input:
  idea:
    idea_id: idea_seedling
    title: The Last Seedling
    logline: A small garden robot races the afternoon sun to save the last seedling in a dry yard.
    theme: Care and perseverance
    genre: Sci-fi fable
    target_audience: Children 6-10
    tone: Tender and hopeful
    visual_style: Warm stylized 3D
    duration_seconds: 30
    main_characters:
    - Garden Robot
    story_conflict: The heat is drying the soil faster than the robot can carry water.
    story_goal: Keep the last seedling alive until evening.
    creative_direction: Clear physical actions, readable shadows and a glowing green sprout motif.
  genre: Sci-fi fable
  characters:
  - character_id: character_robot
    name: Garden Robot
  duration_seconds: 30
  tone: Tender and hopeful
  visual_style: Warm stylized 3D
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - synopsis
  - acts
  - ending
---

# Story Writing — The Last Seedling (30 s)

## Scenario

A garden robot tries to protect one seedling during a heatwave. The story should work without dialogue.

## Input (reference)

```json
{
  "idea": {
    "idea_id": "idea_seedling",
    "title": "The Last Seedling",
    "logline": "A small garden robot races the afternoon sun to save the last seedling in a dry yard.",
    "theme": "Care and perseverance",
    "genre": "Sci-fi fable",
    "target_audience": "Children 6-10",
    "tone": "Tender and hopeful",
    "visual_style": "Warm stylized 3D",
    "duration_seconds": 30,
    "main_characters": [
      "Garden Robot"
    ],
    "story_conflict": "The heat is drying the soil faster than the robot can carry water.",
    "story_goal": "Keep the last seedling alive until evening.",
    "creative_direction": "Clear physical actions, readable shadows and a glowing green sprout motif."
  },
  "genre": "Sci-fi fable",
  "characters": [
    {
      "character_id": "character_robot",
      "name": "Garden Robot"
    }
  ],
  "duration_seconds": 30,
  "tone": "Tender and hopeful",
  "visual_style": "Warm stylized 3D"
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json`.

## Evaluation Checks

- [ ] Conflict and turn are carried by visible actions and consequences.
- [ ] No plot point depends on spoken dialogue.
- [ ] Act `duration_frames` sum to 720 frames (30 s @ 24 fps).
- [ ] Ending resolves the seedling goal.

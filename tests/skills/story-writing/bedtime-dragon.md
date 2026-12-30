---
case_id: story-writing--bedtime-dragon
skill: story-writing
types:
- task
- schema
- quality
- constraint
- regression
description: Write a soothing 45-second bedtime story for ages 3-6.
input:
  idea:
    idea_id: idea_dragon
    title: The Sleepy Dragon
    logline: A sleepless little dragon tries to help the moon settle so the whole valley can sleep.
    theme: Bedtime calm and gratitude
    genre: Bedtime fantasy
    target_audience: Children 3-6
    tone: Soft and soothing
    visual_style: Pastel storybook 2D
    duration_seconds: 45
    main_characters:
    - Little Dragon
    - Moon
    story_conflict: The dragon cannot fall asleep because the moon's cloud blanket keeps slipping away.
    story_goal: Help the moon settle so the whole valley can sleep.
    creative_direction: Slow, rounded visuals with soft night colors and gentle repetition.
  genre: Bedtime fantasy
  characters:
  - character_id: character_dragon
    name: Little Dragon
  - character_id: character_moon
    name: Moon
  duration_seconds: 45
  tone: Soft and soothing
  visual_style: Pastel storybook 2D
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - synopsis
  - acts
  - ending
---

# Story Writing — The Sleepy Dragon (45 s)

## Scenario

A sleepless little dragon tries to settle the moon so the valley can sleep. Tone must be soft and soothing with no frightening events.

## Input (reference)

```json
{
  "idea": {
    "idea_id": "idea_dragon",
    "title": "The Sleepy Dragon",
    "logline": "A sleepless little dragon tries to help the moon settle so the whole valley can sleep.",
    "theme": "Bedtime calm and gratitude",
    "genre": "Bedtime fantasy",
    "target_audience": "Children 3-6",
    "tone": "Soft and soothing",
    "visual_style": "Pastel storybook 2D",
    "duration_seconds": 45,
    "main_characters": [
      "Little Dragon",
      "Moon"
    ],
    "story_conflict": "The dragon cannot fall asleep because the moon's cloud blanket keeps slipping away.",
    "story_goal": "Help the moon settle so the whole valley can sleep.",
    "creative_direction": "Slow, rounded visuals with soft night colors and gentle repetition."
  },
  "genre": "Bedtime fantasy",
  "characters": [
    {
      "character_id": "character_dragon",
      "name": "Little Dragon"
    },
    {
      "character_id": "character_moon",
      "name": "Moon"
    }
  ],
  "duration_seconds": 45,
  "tone": "Soft and soothing",
  "visual_style": "Pastel storybook 2D"
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json`.

## Evaluation Checks

- [ ] Act `duration_frames` sum to 1080 frames (45 s @ 24 fps).
- [ ] Content is calm and age-appropriate for ages 3-6 (no peril or loud scares).
- [ ] Story has clear setup, gentle complication and comforting resolution.
- [ ] Character IDs character_dragon and character_moon are retained.

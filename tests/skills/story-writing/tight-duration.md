---
case_id: story-writing--tight-duration
skill: story-writing
types:
- task
- schema
- quality
- constraint
description: Fit a complete story arc into a very tight 12-second runtime.
input:
  idea:
    idea_id: idea_duck
    title: The Duckling's Shortcut
    logline: A hatchling duck uses a chain of lily pads to cross a pond to its mother.
    theme: Courage in small steps
    genre: Animal adventure
    target_audience: Children 3-6
    tone: Light and encouraging
    visual_style: Soft vector 2D
    duration_seconds: 12
    main_characters:
    - Duckling
    - Mother Duck
    story_conflict: The lily pads sink and wobble with every hop.
    story_goal: Reach Mother Duck on the far bank.
    creative_direction: Simple bouncing rhythm with lily-pad hops.
  characters:
  - character_id: character_duckling
    name: Duckling
  - character_id: character_mother_duck
    name: Mother Duck
  duration_seconds: 12
  tone: Light and encouraging
  visual_style: Soft vector 2D
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - acts
  - ending
---

# Story Writing — The Duckling's Shortcut (12 s)

## Scenario

A hatchling duck crosses a pond to reach its mother. With only 12 seconds, the story must stay compact.

## Input (reference)

```json
{
  "idea": {
    "idea_id": "idea_duck",
    "title": "The Duckling's Shortcut",
    "logline": "A hatchling duck uses a chain of lily pads to cross a pond to its mother.",
    "theme": "Courage in small steps",
    "genre": "Animal adventure",
    "target_audience": "Children 3-6",
    "tone": "Light and encouraging",
    "visual_style": "Soft vector 2D",
    "duration_seconds": 12,
    "main_characters": [
      "Duckling",
      "Mother Duck"
    ],
    "story_conflict": "The lily pads sink and wobble with every hop.",
    "story_goal": "Reach Mother Duck on the far bank.",
    "creative_direction": "Simple bouncing rhythm with lily-pad hops."
  },
  "characters": [
    {
      "character_id": "character_duckling",
      "name": "Duckling"
    },
    {
      "character_id": "character_mother_duck",
      "name": "Mother Duck"
    }
  ],
  "duration_seconds": 12,
  "tone": "Light and encouraging",
  "visual_style": "Soft vector 2D"
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json`.

## Evaluation Checks

- [ ] Uses only 2-3 compact acts (no subplot overload).
- [ ] Positive act `duration_frames` sum to 288 frames (12 s @ 24 fps).
- [ ] Goal and obstacle are immediately clear.
- [ ] Ending provides a resolved final beat.

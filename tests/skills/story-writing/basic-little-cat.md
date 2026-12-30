---
case_id: story-writing--basic-little-cat
skill: story-writing
types:
- task
- schema
- quality
- regression
description: Expand the cat idea into a three-act 30-second story.
input:
  idea:
    schema_version: 1.0.0
    idea_id: idea_001
    title: The Little Cat
    logline: A little cat searches for a friend in a forest.
    theme: Friendship
    genre: Adventure
    target_audience: Children
    tone: Warm and playful
    visual_style: 2D cartoon
    duration_seconds: 30
    main_characters:
    - character_cat
    story_conflict: The cat gets lost in a forest.
    story_goal: Find a new friend.
    creative_direction: A warm story about friendship.
  genre: Adventure
  characters:
  - character_id: character_cat
    name: Little Cat
  duration_seconds: 30
  tone: Warm and playful
  visual_style: 2D cartoon
expected:
  status: completed
  schema: story.schema.json
  must_include:
  - story_id
  - title
  - synopsis
  - acts
  - ending
  expected_output: expected-output.json
---

# Story Writing — The Little Cat (30 s)

## Scenario

The validated idea is about a little cat searching for a friend in a forest; target runtime is 30 seconds.

## Input (reference)

```json
{
  "idea": {
    "schema_version": "1.0.0",
    "idea_id": "idea_001",
    "title": "The Little Cat",
    "logline": "A little cat searches for a friend in a forest.",
    "theme": "Friendship",
    "genre": "Adventure",
    "target_audience": "Children",
    "tone": "Warm and playful",
    "visual_style": "2D cartoon",
    "duration_seconds": 30,
    "main_characters": [
      "character_cat"
    ],
    "story_conflict": "The cat gets lost in a forest.",
    "story_goal": "Find a new friend.",
    "creative_direction": "A warm story about friendship."
  },
  "genre": "Adventure",
  "characters": [
    {
      "character_id": "character_cat",
      "name": "Little Cat"
    }
  ],
  "duration_seconds": 30,
  "tone": "Warm and playful",
  "visual_style": "2D cartoon"
}
```

## Expected Behavior

Return a completed output conforming to `story.schema.json`.

## Evaluation Checks

- [ ] Acts form a clear Beginning / Conflict / Resolution structure.
- [ ] Act `duration_frames` are positive integers and sum to 720 frames (30 s @ 24 fps).
- [ ] Protagonist goal and escalating conflict are explicit.
- [ ] Ending resolves the friendship theme.
- [ ] Output validates against story.schema.json and matches the primary example.

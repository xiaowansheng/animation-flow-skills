---
case_id: script-writing--basic-little-cat
skill: script-writing
types:
- task
- schema
- quality
- regression
description: Convert the three-act cat story into three timed scenes with frame durations.
input:
  story:
    schema_version: 1.0.0
    story_id: story_001
    title: The Little Cat
    synopsis: A curious little cat follows a butterfly into a forest and loses sight of the path home. As the woods grow dark and strange, the cat braves shadows and loneliness until a warm clearing and a tiny lost bird show that friendship is closer than it thought.
    acts:
    - act_id: act_001
      name: Beginning
      description: The cat follows a butterfly past the forest edge and realizes the path home has disappeared behind the trees.
      duration_frames: 192
    - act_id: act_002
      name: Conflict
      description: Alone among shifting shadows, the cat tries to retrace its steps, braves a dark hollow and calls out with no answer.
      duration_frames: 336
    - act_id: act_003
      name: Resolution
      description: The cat reaches a sunlit clearing, hears a tiny chirp and helps a little bird, and the two become friends.
      duration_frames: 192
    ending: The cat finds friendship in the sunlit clearing.
    character_ids:
    - character_cat
  characters:
  - character_id: character_cat
    name: Little Cat
  duration_frames: 720
  fps: 24
  dialogue_language: en
  target_audience: Children
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - script_id
  - title
  - fps
  - scenes
  expected_output: expected-output.json
---

# Script Writing — The Little Cat (30 s, 720 frames)

## Scenario

Convert the validated 30-second story into a scene-by-scene script for storyboarding at 24 fps.

## Input (reference)

```json
{
  "story": {
    "schema_version": "1.0.0",
    "story_id": "story_001",
    "title": "The Little Cat",
    "synopsis": "A curious little cat follows a butterfly into a forest and loses sight of the path home. As the woods grow dark and strange, the cat braves shadows and loneliness until a warm clearing and a tiny lost bird show that friendship is closer than it thought.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "The cat follows a butterfly past the forest edge and realizes the path home has disappeared behind the trees.",
        "duration_frames": 192
      },
      {
        "act_id": "act_002",
        "name": "Conflict",
        "description": "Alone among shifting shadows, the cat tries to retrace its steps, braves a dark hollow and calls out with no answer.",
        "duration_frames": 336
      },
      {
        "act_id": "act_003",
        "name": "Resolution",
        "description": "The cat reaches a sunlit clearing, hears a tiny chirp and helps a little bird, and the two become friends.",
        "duration_frames": 192
      }
    ],
    "ending": "The cat finds friendship in the sunlit clearing.",
    "character_ids": [
      "character_cat"
    ]
  },
  "characters": [
    {
      "character_id": "character_cat",
      "name": "Little Cat"
    }
  ],
  "duration_frames": 720,
  "fps": 24,
  "dialogue_language": "en",
  "target_audience": "Children"
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json`.

## Evaluation Checks

- [ ] Scenes cover beginning, conflict and resolution in order.
- [ ] Scene duration_frames are positive integers and sum to 720 frames (30 s @ 24 fps).
- [ ] fps is 24 and matches the input/project.
- [ ] Action is visible, present tense and filmable.
- [ ] Dialogue uses valid character_cat ID and can be spoken in time.
- [ ] Output validates against script.schema.json and matches the primary example.

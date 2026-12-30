---
case_id: scene-design--basic-forest
skill: scene-design
types:
- task
- schema
- quality
- regression
description: Design the forest environment for The Little Cat.
input:
  scene_description: An enchanted forest where a small cat searches for a friend.
  story_context: The Little Cat, a warm 30-second 2D animation for children.
  visual_style: 2D cartoon
  time_of_day: day
  environment_type: forest
  character_requirements:
  - Need a clear walking path for a small cat
  aspect_ratio: '16:9'
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - scene_id
  - name
  - environment_type
  - time_of_day
  - layout
  - lighting
  - color_palette
  - character_placement
  expected_output: expected-output.json
---

# Scene Design — Enchanted Forest

## Scenario

Design the enchanted forest scene where the little cat searches for a friend, with a clear walking path in 16:9.

## Input (reference)

```json
{
  "scene_description": "An enchanted forest where a small cat searches for a friend.",
  "story_context": "The Little Cat, a warm 30-second 2D animation for children.",
  "visual_style": "2D cartoon",
  "time_of_day": "day",
  "environment_type": "forest",
  "character_requirements": [
    "Need a clear walking path for a small cat"
  ],
  "aspect_ratio": "16:9"
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json`.

## Evaluation Checks

- [ ] scene_id is forest_001 and environment_type is forest.
- [ ] Layout separates foreground grass/flowers, midground trees/path and background distant trees/sky.
- [ ] Lighting is soft daylight from top_left.
- [ ] Palette uses valid hex values and center_path gives the cat room to move.
- [ ] Output validates against scene.schema.json and matches the primary example.

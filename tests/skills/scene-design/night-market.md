---
case_id: scene-design--night-market
skill: scene-design
types:
- task
- schema
- quality
- constraint
- regression
description: Design a night market with motivated warm lantern lighting and a clear movement corridor.
input:
  scene_description: A bustling night market alley lit by paper lanterns, with food stalls and wet cobblestones.
  story_context: A stray dog searches for its owner during a lantern festival.
  visual_style: Warm painterly 2D
  time_of_day: night
  environment_type: urban market
  character_requirements:
  - Space for a small dog to weave between stalls
  - Clear central alley
  aspect_ratio: '16:9'
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - layout
  - lighting
  - color_palette
  - character_placement
---

# Scene Design — Lantern Night Market

## Scenario

A stray dog weaves through a bustling festival night market looking for its owner. Build a night scene with clear central path.

## Input (reference)

```json
{
  "scene_description": "A bustling night market alley lit by paper lanterns, with food stalls and wet cobblestones.",
  "story_context": "A stray dog searches for its owner during a lantern festival.",
  "visual_style": "Warm painterly 2D",
  "time_of_day": "night",
  "environment_type": "urban market",
  "character_requirements": [
    "Space for a small dog to weave between stalls",
    "Clear central alley"
  ],
  "aspect_ratio": "16:9"
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json`.

## Evaluation Checks

- [ ] Night lighting is motivated by lanterns/stalls; route and stalls form readable layers.
- [ ] Palette uses warm lantern accents against cool night shadows with valid hex values.
- [ ] character_placement includes a clear central alley for the dog.
- [ ] Foreground/midground/background elements do not block the action corridor.

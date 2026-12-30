---
case_id: scene-design--vertical-layout
skill: scene-design
types:
- task
- schema
- quality
- constraint
description: Design a 9:16 vertical environment with stacked depth.
input:
  scene_description: A narrow lantern-lined stone stairway climbs a steep cliff toward a mountain shrine at sunset.
  story_context: Vertical short film about a girl climbing to make a wish.
  visual_style: Ink-and-wash 2D
  time_of_day: dusk
  environment_type: mountain shrine
  character_requirements:
  - Vertical climbing path for one small character
  aspect_ratio: '9:16'
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - aspect_ratio
  - layout
  - lighting
  - color_palette
  - character_placement
---

# Scene Design — Vertical Cliff Shrine

## Scenario

A vertical short shows a girl climbing a narrow lantern-lined stairway up a cliff toward a mountain shrine at sunset.

## Input (reference)

```json
{
  "scene_description": "A narrow lantern-lined stone stairway climbs a steep cliff toward a mountain shrine at sunset.",
  "story_context": "Vertical short film about a girl climbing to make a wish.",
  "visual_style": "Ink-and-wash 2D",
  "time_of_day": "dusk",
  "environment_type": "mountain shrine",
  "character_requirements": [
    "Vertical climbing path for one small character"
  ],
  "aspect_ratio": "9:16"
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json`.

## Evaluation Checks

- [ ] Stores aspect_ratio 9:16.
- [ ] Composition is vertical: stacked foreground stairs, midground lantern path, background shrine/sky.
- [ ] Lighting is warm dusk lantern light with a stated direction.
- [ ] Palette uses valid warm sunset colors and provides a navigable vertical path.

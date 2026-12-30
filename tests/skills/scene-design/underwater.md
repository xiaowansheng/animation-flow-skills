---
case_id: scene-design--underwater
skill: scene-design
types:
- task
- schema
- quality
- constraint
description: Design an underwater environment with depth layers and swim paths.
input:
  scene_description: A coral reef palace with towering kelp, drifting jellyfish and sunbeams slanting from the surface.
  story_context: A young turtle delivers a message to the reef queen in a 2.39:1 short.
  visual_style: Storybook 2D
  time_of_day: morning
  environment_type: underwater
  character_requirements:
  - Swim lanes for a turtle
  - Open central current
  aspect_ratio: 2.39:1
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - layout
  - lighting
  - color_palette
  - character_placement
---

# Scene Design — Coral Reef Palace

## Scenario

A young turtle delivers a message to the reef queen. Design a coral reef palace with towering kelp and surface light shafts.

## Input (reference)

```json
{
  "scene_description": "A coral reef palace with towering kelp, drifting jellyfish and sunbeams slanting from the surface.",
  "story_context": "A young turtle delivers a message to the reef queen in a 2.39:1 short.",
  "visual_style": "Storybook 2D",
  "time_of_day": "morning",
  "environment_type": "underwater",
  "character_requirements": [
    "Swim lanes for a turtle",
    "Open central current"
  ],
  "aspect_ratio": "2.39:1"
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json`.

## Evaluation Checks

- [ ] Lighting reflects underwater sunbeams and depth falloff.
- [ ] Palette uses teal/blue depth with coral accent colors (valid hex values).
- [ ] Layout provides swim lanes and open central current for the turtle.
- [ ] Wide 2.39:1 ratio is considered in horizontal layer design.

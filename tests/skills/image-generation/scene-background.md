---
case_id: image-generation--scene-background
skill: image-generation
types:
- task
- schema
- quality
- regression
description: Create a 16:9 scene background brief with no characters and a clear path.
input:
  image_purpose: scene_background
  visual_description: Enchanted forest clearing with a winding center path, tall old trees, distant hills and soft shafts of daylight.
  visual_style: 2D cartoon
  reference_images:
  - asset_forest_001
  scene_constraints:
  - warm green and gold palette
  - daylight from top left
  - clear center path
  - no characters
  aspect_ratio: '16:9'
  quality_requirements:
  - no characters
  - leave central path clear
  - layered foreground/midground/background
expected:
  status: completed
  schema: image-generation.schema.json
  must_include:
  - prompt
  - negative_constraints
  - aspect_ratio
  - reference_assets
---

# Image Generation — Enchanted Forest Background

## Scenario

Generate the enchanted forest background for the 2D short, leaving the center path clear for character animation.

## Input (reference)

```json
{
  "image_purpose": "scene_background",
  "visual_description": "Enchanted forest clearing with a winding center path, tall old trees, distant hills and soft shafts of daylight.",
  "visual_style": "2D cartoon",
  "reference_images": [
    "asset_forest_001"
  ],
  "scene_constraints": [
    "warm green and gold palette",
    "daylight from top left",
    "clear center path",
    "no characters"
  ],
  "aspect_ratio": "16:9",
  "quality_requirements": [
    "no characters",
    "leave central path clear",
    "layered foreground/midground/background"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json`.

## Evaluation Checks

- [ ] Prompt reflects the forest layout, daylight, palette and empty stage.
- [ ] Negative constraints include no characters / keep path clear.
- [ ] aspect_ratio is 16:9 and reference asset_forest_001 is used.
- [ ] No model names or API-specific parameters appear.

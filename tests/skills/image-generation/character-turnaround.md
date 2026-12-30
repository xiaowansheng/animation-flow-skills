---
case_id: image-generation--character-turnaround
skill: image-generation
types:
- task
- schema
- quality
- constraint
description: Create a multi-view turnaround brief in 16:9 with strong identity constraints.
input:
  image_purpose: character_turnaround
  visual_description: 'Character turnaround sheet of Little Cat: front, side and back views arranged left to right, consistent proportions, plain neutral background.'
  visual_style: 2D cartoon
  reference_images:
  - asset_cat_001
  character_constraints:
  - orange fur
  - white chest marking
  - green eyes
  - small red scarf
  - small round body
  aspect_ratio: '16:9'
  quality_requirements:
  - consistent proportions across views
  - full body visible in each view
  - plain neutral background
expected:
  status: completed
  schema: image-generation.schema.json
  must_include:
  - prompt
  - negative_constraints
  - aspect_ratio
---

# Image Generation — Character Turnaround Sheet

## Scenario

Generate a front/side/back turnaround sheet for Little Cat on a neutral background, preserving all identity anchors.

## Input (reference)

```json
{
  "image_purpose": "character_turnaround",
  "visual_description": "Character turnaround sheet of Little Cat: front, side and back views arranged left to right, consistent proportions, plain neutral background.",
  "visual_style": "2D cartoon",
  "reference_images": [
    "asset_cat_001"
  ],
  "character_constraints": [
    "orange fur",
    "white chest marking",
    "green eyes",
    "small red scarf",
    "small round body"
  ],
  "aspect_ratio": "16:9",
  "quality_requirements": [
    "consistent proportions across views",
    "full body visible in each view",
    "plain neutral background"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json`.

## Evaluation Checks

- [ ] Prompt names front, side and back views plus consistent proportions.
- [ ] All identity anchors from character_constraints appear in prompt/negative constraints.
- [ ] aspect_ratio is 16:9 for the sheet layout.
- [ ] Negative constraints block color/accessory drift; no model-specific flags.

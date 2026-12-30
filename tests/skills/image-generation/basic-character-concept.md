---
case_id: image-generation--basic-character-concept
skill: image-generation
types:
- task
- schema
- quality
- regression
description: Create a model-independent character concept image brief and accept the result.
input:
  image_purpose: character_design
  visual_description: A cute small round orange cat with a white chest, green eyes and a small red scarf, front three-quarter view, plain neutral background.
  visual_style: 2D cartoon
  reference_images: []
  character_constraints:
  - orange fur
  - white chest
  - green eyes
  - red scarf
  - small round body
  scene_constraints:
  - plain neutral background
  aspect_ratio: '1:1'
  quality_requirements:
  - readable silhouette
  - clean 2D model sheet look
expected:
  status: completed
  schema: image-generation.schema.json
  must_include:
  - generation_id
  - image_purpose
  - prompt
  - prompt_components
  - negative_constraints
  - aspect_ratio
  - result
  - quality_check
  expected_output: expected-output.json
---

# Image Generation — Little Cat Concept

## Scenario

Generate a 1:1 character concept image of Little Cat for the 2D cartoon short.

## Input (reference)

```json
{
  "image_purpose": "character_design",
  "visual_description": "A cute small round orange cat with a white chest, green eyes and a small red scarf, front three-quarter view, plain neutral background.",
  "visual_style": "2D cartoon",
  "reference_images": [],
  "character_constraints": [
    "orange fur",
    "white chest",
    "green eyes",
    "red scarf",
    "small round body"
  ],
  "scene_constraints": [
    "plain neutral background"
  ],
  "aspect_ratio": "1:1",
  "quality_requirements": [
    "readable silhouette",
    "clean 2D model sheet look"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json`.

## Evaluation Checks

- [ ] Prompt describes the orange cat, white chest, green eyes, red scarf, style and framing without model-specific syntax.
- [ ] prompt_components includes all nine required dimensions: subject, action, environment, composition, camera, lighting, style, constraints, references.
- [ ] Negative constraints prevent fur color drift and scarf removal.
- [ ] aspect_ratio is 1:1 and reference_assets resolves (empty allowed).
- [ ] Result asset and quality_check follow schema; primary example validates.

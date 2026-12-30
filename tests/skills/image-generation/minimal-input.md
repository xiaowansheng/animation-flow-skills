---
case_id: image-generation--minimal-input
skill: image-generation
types:
- task
- schema
- quality
- input
description: image-generation with minimal required input only.
input:
  image_purpose: prop_design
  visual_description: A small brass lantern with a glass window.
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
  - reference_assets
  - result
  - quality_check
---

# Minimal Input — Purpose and Description Only

## Scenario

visual_style, reference_images, character/scene constraints, aspect_ratio and quality_requirements are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "image_purpose": "prop_design",
  "visual_description": "A small brass lantern with a glass window."
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] visual_style, reference_images, character/scene constraints, aspect_ratio and quality_requirements are omitted.
- [ ] Uses default style/aspect defaults and populates all nine prompt_components dimensions.
- [ ] Output validates against image-generation.schema.json.

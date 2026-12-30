---
case_id: image-generation--missing-optional
skill: image-generation
types:
- task
- schema
- quality
- input
description: image-generation with some optional parameters omitted.
input:
  image_purpose: scene_background
  visual_description: A snowy mountain village at sunrise.
  aspect_ratio: '16:9'
expected:
  status: completed
  schema: image-generation.schema.json
  must_include:
  - generation_id
  - prompt
  - prompt_components
  - aspect_ratio
---

# Missing Optional Parameters — Aspect Ratio Only

## Scenario

Supplies aspect_ratio 16:9; omits style, references, constraints and quality_requirements. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "image_purpose": "scene_background",
  "visual_description": "A snowy mountain village at sunrise.",
  "aspect_ratio": "16:9"
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies aspect_ratio 16:9; omits style, references, constraints and quality_requirements.
- [ ] Infers style/quality defaults and includes all nine prompt_components.
- [ ] Output validates against image-generation.schema.json.

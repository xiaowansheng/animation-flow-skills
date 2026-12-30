---
case_id: scene-design--minimal-input
skill: scene-design
types:
- task
- schema
- quality
- input
description: scene-design with minimal required input only.
input:
  scene_description: A quiet moonlit pond.
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - scene_id
  - name
  - environment_type
  - visual_style
  - layout
  - lighting
  - color_palette
  - character_placement
---

# Minimal Input — Description Only

## Scenario

All optional inputs (story_context, visual_style, time_of_day, environment_type, character_requirements, aspect_ratio) are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "scene_description": "A quiet moonlit pond."
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] All optional inputs (story_context, visual_style, time_of_day, environment_type, character_requirements, aspect_ratio) are omitted.
- [ ] Infers environment type, time of day, style, aspect ratio and a layered layout.
- [ ] Output validates against scene.schema.json.

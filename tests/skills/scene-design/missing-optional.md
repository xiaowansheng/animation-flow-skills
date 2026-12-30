---
case_id: scene-design--missing-optional
skill: scene-design
types:
- task
- schema
- quality
- input
description: scene-design with some optional parameters omitted.
input:
  scene_description: A busy train station.
  time_of_day: dawn
expected:
  status: completed
  schema: scene.schema.json
  must_include:
  - layout
  - lighting
  - color_palette
  - character_placement
---

# Missing Optional Parameters — Time of Day Only

## Scenario

Supplies scene_description + time_of_day; omits visual_style, story_context, environment_type, character_requirements and aspect_ratio. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "scene_description": "A busy train station.",
  "time_of_day": "dawn"
}
```

## Expected Behavior

Return a completed output conforming to `scene.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies scene_description + time_of_day; omits visual_style, story_context, environment_type, character_requirements and aspect_ratio.
- [ ] Infers style/environment and designs foreground/midground/background layers.
- [ ] Output validates against scene.schema.json.

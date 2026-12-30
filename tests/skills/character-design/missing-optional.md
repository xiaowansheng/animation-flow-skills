---
case_id: character-design--missing-optional
skill: character-design
types:
- task
- schema
- quality
- input
description: character-design with some optional parameters omitted.
input:
  character_description: A friendly lighthouse cat.
  visual_style: 2D cartoon
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - character_id
  - name
  - appearance
  - color_palette
  - design_views
  - expressions
---

# Missing Optional Parameters — Style Only

## Scenario

Supplies character_description + visual_style; omits personality, story_context, species, costume and references. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "character_description": "A friendly lighthouse cat.",
  "visual_style": "2D cartoon"
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies character_description + visual_style; omits personality, story_context, species, costume and references.
- [ ] Infers cat species, traits and costume from the description.
- [ ] Output validates against character.schema.json.

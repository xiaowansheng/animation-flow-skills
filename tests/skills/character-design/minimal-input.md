---
case_id: character-design--minimal-input
skill: character-design
types:
- task
- schema
- quality
- input
description: character-design with minimal required input only.
input:
  character_description: A small round blue bird.
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - character_id
  - name
  - visual_style
  - appearance
  - identity_constraints
  - reference_assets
---

# Minimal Input — Description Only

## Scenario

All optional inputs (personality, story_context, visual_style, species, costume, references) are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "character_description": "A small round blue bird."
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] All optional inputs (personality, story_context, visual_style, species, costume, references) are omitted.
- [ ] Infers species, personality, style, palette, views and expressions with sensible defaults.
- [ ] Output includes identity_constraints/reference_assets and validates against character.schema.json.

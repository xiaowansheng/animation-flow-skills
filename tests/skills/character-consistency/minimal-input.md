---
case_id: character-consistency--minimal-input
skill: character-consistency
types:
- task
- schema
- quality
- input
description: character-consistency with minimal required input only.
input:
  character_profile:
    schema_version: 1.0.0
    character_id: character_bird
    name: Little Bird
    visual_style: 2D cartoon
    appearance:
      body_shape: small and round
      main_color: blue
      eye_color: black
    identity_constraints:
    - blue feathers
    - small round body
    reference_assets:
    - asset_bird_001
  target_shot: 'shot_001: the bird stands on a garden branch'
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - character_id
  - identity_constraints
  - consistency_checks
  - generation_constraints
---

# Minimal Input — Profile and Target Shot Only

## Scenario

reference_images, target_pose, target_expression and target_costume are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "character_profile": {
    "schema_version": "1.0.0",
    "character_id": "character_bird",
    "name": "Little Bird",
    "visual_style": "2D cartoon",
    "appearance": {
      "body_shape": "small and round",
      "main_color": "blue",
      "eye_color": "black"
    },
    "identity_constraints": [
      "blue feathers",
      "small round body"
    ],
    "reference_assets": [
      "asset_bird_001"
    ]
  },
  "target_shot": "shot_001: the bird stands on a garden branch"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] reference_images, target_pose, target_expression and target_costume are omitted.
- [ ] Derives identity anchors from the canonical profile (blue feathers, small round body, black eyes).
- [ ] Output validates against character-consistency.schema.json.

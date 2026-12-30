---
case_id: character-consistency--missing-optional
skill: character-consistency
types:
- task
- schema
- quality
- input
description: character-consistency with some optional parameters omitted.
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
  target_shot: 'shot_002: the bird hops toward a berry'
  target_pose: hopping
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - identity_constraints
  - consistency_checks
  - generation_constraints
---

# Missing Optional Parameters — Partial Target Info

## Scenario

Omits reference_images, target_expression and target_costume while supplying target_pose. The skill must still produce a complete, schema-valid output.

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
  "target_shot": "shot_002: the bird hops toward a berry",
  "target_pose": "hopping"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Omits reference_images, target_expression and target_costume while supplying target_pose.
- [ ] Treats hopping as allowed variation and still locks identity anchors.
- [ ] Output validates against character-consistency.schema.json.

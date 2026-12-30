---
case_id: character-consistency--consistent-cat
skill: character-consistency
types:
- task
- schema
- quality
- regression
description: Extract identity anchors and constraints for shot_001.
input:
  character_profile:
    schema_version: 1.0.0
    character_id: character_cat
    name: Little Cat
    role: Protagonist
    species: Cat
    age: Young kitten
    personality:
    - Curious
    - Friendly
    - Brave
    appearance:
      body_shape: Small and round
      fur_color: Orange
      eye_color: Green
      distinctive_features:
      - White chest
      - Small red scarf
      main_color: orange
    color_palette:
    - '#F4A340'
    - '#FFFFFF'
    - '#D94B40'
    design_views:
    - front
    - side
    - back
    expressions:
    - happy
    - sad
    - surprised
    - angry
    visual_style: 2D cartoon
    identity_constraints:
    - Small round body
    - Orange fur
    - Green eyes
    - White chest
    - Small red scarf
    reference_assets:
    - asset_cat_001
  reference_images:
  - asset_cat_001
  target_shot: 'shot_001: the cat bounds through tall grass chasing a butterfly'
  target_pose: bounding
  target_expression: curious
  target_costume: red scarf
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - character_id
  - identity_constraints
  - consistency_checks
  - generation_constraints
  expected_output: expected-output.json
---

# Character Consistency — Little Cat in shot_001

## Scenario

Apply the canonical Little Cat profile to shot_001 where the cat bounds through tall grass chasing a butterfly.

## Input (reference)

```json
{
  "character_profile": {
    "schema_version": "1.0.0",
    "character_id": "character_cat",
    "name": "Little Cat",
    "role": "Protagonist",
    "species": "Cat",
    "age": "Young kitten",
    "personality": [
      "Curious",
      "Friendly",
      "Brave"
    ],
    "appearance": {
      "body_shape": "Small and round",
      "fur_color": "Orange",
      "eye_color": "Green",
      "distinctive_features": [
        "White chest",
        "Small red scarf"
      ],
      "main_color": "orange"
    },
    "color_palette": [
      "#F4A340",
      "#FFFFFF",
      "#D94B40"
    ],
    "design_views": [
      "front",
      "side",
      "back"
    ],
    "expressions": [
      "happy",
      "sad",
      "surprised",
      "angry"
    ],
    "visual_style": "2D cartoon",
    "identity_constraints": [
      "Small round body",
      "Orange fur",
      "Green eyes",
      "White chest",
      "Small red scarf"
    ],
    "reference_assets": [
      "asset_cat_001"
    ]
  },
  "reference_images": [
    "asset_cat_001"
  ],
  "target_shot": "shot_001: the cat bounds through tall grass chasing a butterfly",
  "target_pose": "bounding",
  "target_expression": "curious",
  "target_costume": "red scarf"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json`.

## Evaluation Checks

- [ ] character_id is character_cat and identity_constraints include orange fur, green eyes, small round body and red scarf.
- [ ] Priority checks mark identity anchors high; case matches primary example.
- [ ] Allowed expression/pose variation (curious, bounding) is not flagged as drift.
- [ ] Generation constraints are concrete and testable.

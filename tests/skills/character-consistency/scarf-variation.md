---
case_id: character-consistency--scarf-variation
skill: character-consistency
types:
- task
- schema
- quality
- constraint
- regression
description: Accept a story-justified accessory placement variation without flagging identity drift.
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
  target_shot: 'shot_006: the cat shares a warm moment with the little bird in the sunlit clearing'
  target_pose: sitting
  target_expression: happy
  target_costume: red scarf still around the neck, one end flipped behind the shoulder after running
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - identity_constraints
  - consistency_checks
  - generation_constraints
---

# Character Consistency — Justified Scarf Variation

## Scenario

In shot_006, after running through the forest, the cat's red scarf has one end flipped behind its shoulder while the scarf remains present.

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
  "target_shot": "shot_006: the cat shares a warm moment with the little bird in the sunlit clearing",
  "target_pose": "sitting",
  "target_expression": "happy",
  "target_costume": "red scarf still around the neck, one end flipped behind the shoulder after running"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json`.

## Evaluation Checks

- [ ] Red scarf remains an identity anchor and must still be present.
- [ ] Placement variation is treated as allowed if justified, not as a missing accessory.
- [ ] Happy expression and sitting pose are not flagged as errors.
- [ ] Constraints still forbid removing the scarf or changing fur/eye colors.

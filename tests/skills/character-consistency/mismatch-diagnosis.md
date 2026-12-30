---
case_id: character-consistency--mismatch-diagnosis
skill: character-consistency
types:
- task
- schema
- quality
- constraint
description: Detect true identity mismatches and produce corrections.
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
  target_shot: The cat is now a tall blue cat with no scarf sitting alone in a dark clearing
  target_pose: sitting
  target_expression: sad
  target_costume: none
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - identity_constraints
  - consistency_checks
  - mismatches
  - correction_suggestions
  - generation_constraints
---

# Character Consistency — Diagnose Blue Cat Drift

## Scenario

A draft target shot describes Little Cat as tall and blue with no scarf. The consistency skill must catch the drift.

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
  "target_shot": "The cat is now a tall blue cat with no scarf sitting alone in a dark clearing",
  "target_pose": "sitting",
  "target_expression": "sad",
  "target_costume": "none"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json`.

## Evaluation Checks

- [ ] Flags fur color drift (blue vs orange), body shape drift (tall vs small and round), and missing red scarf.
- [ ] Treats sad expression as allowed emotional variation, not identity error.
- [ ] mismatches entries include attribute, description and actionable suggestion.
- [ ] generation_constraints restate the canonical anchors.

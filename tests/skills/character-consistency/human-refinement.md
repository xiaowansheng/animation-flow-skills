---
case_id: character-consistency--human-refinement
skill: character-consistency
types:
- task
- schema
- quality
- constraint
description: Maintain human identity anchors through a new pose and expression.
input:
  character_profile:
    character_id: character_keeper
    name: Elder Keeper
    role: Mentor
    species: Human
    age: 70s
    personality:
    - Patient
    - Stubborn
    - Kind
    appearance:
      body_shape: Tall and slightly stooped
      skin_color: warm tan
      hair_color: silver
      eye_color: storm gray
      distinctive_features:
      - long silver braid
      - weathered yellow raincoat
    color_palette:
    - '#E4B23C'
    - '#7A8C99'
    - '#F2EFE6'
    design_views:
    - front
    - side
    - back
    expressions:
    - calm
    - determined
    - surprised
    - smiling
    visual_style: Hand-drawn 2D
  reference_images:
  - asset_keeper_turnaround_001
  target_shot: close-up at the lighthouse rail as the storm breaks; the keeper grips the rail and looks toward the sea
  target_pose: leaning forward on the rail
  target_expression: determined
  target_costume: yellow raincoat with hood down, silver braid visible
expected:
  status: completed
  schema: character-consistency.schema.json
  must_include:
  - identity_constraints
  - consistency_checks
  - generation_constraints
---

# Character Consistency — Elder Keeper Close-Up

## Scenario

Apply the Elder Keeper profile to a close-up where the keeper leans on the lighthouse rail, determined.

## Input (reference)

```json
{
  "character_profile": {
    "character_id": "character_keeper",
    "name": "Elder Keeper",
    "role": "Mentor",
    "species": "Human",
    "age": "70s",
    "personality": [
      "Patient",
      "Stubborn",
      "Kind"
    ],
    "appearance": {
      "body_shape": "Tall and slightly stooped",
      "skin_color": "warm tan",
      "hair_color": "silver",
      "eye_color": "storm gray",
      "distinctive_features": [
        "long silver braid",
        "weathered yellow raincoat"
      ]
    },
    "color_palette": [
      "#E4B23C",
      "#7A8C99",
      "#F2EFE6"
    ],
    "design_views": [
      "front",
      "side",
      "back"
    ],
    "expressions": [
      "calm",
      "determined",
      "surprised",
      "smiling"
    ],
    "visual_style": "Hand-drawn 2D"
  },
  "reference_images": [
    "asset_keeper_turnaround_001"
  ],
  "target_shot": "close-up at the lighthouse rail as the storm breaks; the keeper grips the rail and looks toward the sea",
  "target_pose": "leaning forward on the rail",
  "target_expression": "determined",
  "target_costume": "yellow raincoat with hood down, silver braid visible"
}
```

## Expected Behavior

Return a completed output conforming to `character-consistency.schema.json`.

## Evaluation Checks

- [ ] Locks skin tone, silver hair/braid, storm-gray eyes and yellow raincoat.
- [ ] Determined expression and leaning pose are allowed variation.
- [ ] Age cues (silver braid, weathered face) are preserved as identity anchors.
- [ ] No fur-specific constraints are invented for a human character.

---
case_id: character-design--basic-character
skill: character-design
types:
- task
- schema
- quality
- regression
description: Design the protagonist Little Cat for the 2D short.
input:
  character_description: A young, small orange cat with a white chest and a small red scarf.
  personality:
  - Curious
  - Friendly
  - Brave
  story_context: A 30-second 2D animation about a cat searching for a friend in a forest.
  visual_style: 2D cartoon
  species: Cat
  costume_preferences:
  - small red scarf
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - character_id
  - name
  - role
  - species
  - personality
  - appearance
  - color_palette
  - design_views
  - expressions
  - identity_constraints
  - reference_assets
  - visual_style
  expected_output: expected-output.json
---

# Character Design — Little Cat

## Scenario

Design the little orange cat protagonist with a white chest and small red scarf for a warm children's 2D cartoon.

## Input (reference)

```json
{
  "character_description": "A young, small orange cat with a white chest and a small red scarf.",
  "personality": [
    "Curious",
    "Friendly",
    "Brave"
  ],
  "story_context": "A 30-second 2D animation about a cat searching for a friend in a forest.",
  "visual_style": "2D cartoon",
  "species": "Cat",
  "costume_preferences": [
    "small red scarf"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json`.

## Evaluation Checks

- [ ] character_id is stable (character_cat) and name is Little Cat.
- [ ] Appearance includes small round body shape, orange fur, green eyes, white chest and red scarf.
- [ ] Palette uses valid hex values (#F4A340, #FFFFFF, #D94B40).
- [ ] Includes front/side/back views and core expressions.
- [ ] Output validates against character.schema.json and matches the primary example.

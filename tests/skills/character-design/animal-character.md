---
case_id: character-design--animal-character
skill: character-design
types:
- task
- schema
- quality
- constraint
description: Design an animal sidekick with costume accessories that animate cleanly.
input:
  character_description: A red panda inventor with oversized round goggles pushed up on its forehead and a leather tool belt.
  personality:
  - Inventive
  - Energetic
  - Clumsy
  story_context: Comic sidekick in a 45-second workshop adventure.
  visual_style: Stylized 3D cartoon
  species: Red panda
  costume_preferences:
  - round goggles
  - tool belt
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - appearance
  - color_palette
  - design_views
  - expressions
---

# Character Design — Red Panda Inventor

## Scenario

Design an energetic red panda inventor with oversized goggles and a tool belt for a stylized 3D comedy short.

## Input (reference)

```json
{
  "character_description": "A red panda inventor with oversized round goggles pushed up on its forehead and a leather tool belt.",
  "personality": [
    "Inventive",
    "Energetic",
    "Clumsy"
  ],
  "story_context": "Comic sidekick in a 45-second workshop adventure.",
  "visual_style": "Stylized 3D cartoon",
  "species": "Red panda",
  "costume_preferences": [
    "round goggles",
    "tool belt"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json`.

## Evaluation Checks

- [ ] Retains red panda identity: russet fur, ringed tail, round ears.
- [ ] Goggles and tool belt are clearly placed and simple enough to animate.
- [ ] Palette uses valid hex swatches and separates accessory accents.
- [ ] Expressions and views support comic acting.
- [ ] Output validates against character.schema.json.

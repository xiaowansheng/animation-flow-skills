---
case_id: character-design--human-character
skill: character-design
types:
- task
- schema
- quality
- constraint
description: Design an elderly human mentor using skin/hair/eye descriptors rather than fur fields.
input:
  character_description: An elderly lighthouse keeper in their 70s with a weathered yellow raincoat and a long silver braid.
  personality:
  - Patient
  - Stubborn
  - Kind
  story_context: Mentor character in a stormy seaside short who teaches a young apprentice to tend the lamp.
  visual_style: Hand-drawn 2D
  species: Human
  costume_preferences:
  - weathered yellow raincoat
  - silver braid
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - appearance
  - color_palette
  - design_views
  - expressions
---

# Character Design — Lighthouse Keeper

## Scenario

Design a 70s lighthouse keeper with a weathered yellow raincoat and a silver braid for a hand-drawn seaside short.

## Input (reference)

```json
{
  "character_description": "An elderly lighthouse keeper in their 70s with a weathered yellow raincoat and a long silver braid.",
  "personality": [
    "Patient",
    "Stubborn",
    "Kind"
  ],
  "story_context": "Mentor character in a stormy seaside short who teaches a young apprentice to tend the lamp.",
  "visual_style": "Hand-drawn 2D",
  "species": "Human",
  "costume_preferences": [
    "weathered yellow raincoat",
    "silver braid"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json`.

## Evaluation Checks

- [ ] Uses human-appropriate appearance fields (skin_color/hair_color/eye_color) rather than cat-specific fur fields.
- [ ] Age is visible through posture, face lines, silver hair and braid.
- [ ] Silhouette reads through yellow raincoat and braid.
- [ ] Palette uses valid hex values and suits the seaside setting.
- [ ] Output validates against character.schema.json.

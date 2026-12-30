---
case_id: character-design--fantasy-character
skill: character-design
types:
- task
- schema
- quality
- constraint
- regression
description: Design a non-human fantasy guide with a clear material and silhouette.
input:
  character_description: An ancient yet small, round moss-covered forest spirit with a tiny glowing mushroom lantern and two leaf antennae.
  personality:
  - Gentle
  - Shy
  - Protective
  story_context: A guide character in a children's fantasy short who lights the path for lost travelers.
  visual_style: Painterly 2D
  species: Forest spirit
  costume_preferences:
  - mushroom lantern
  - leaf cape
expected:
  status: completed
  schema: character.schema.json
  must_include:
  - appearance
  - color_palette
  - design_views
  - expressions
---

# Character Design — Moss Forest Spirit

## Scenario

Create a gentle moss-covered forest spirit guide with a mushroom lantern and leaf antennae for a painterly fantasy short.

## Input (reference)

```json
{
  "character_description": "An ancient yet small, round moss-covered forest spirit with a tiny glowing mushroom lantern and two leaf antennae.",
  "personality": [
    "Gentle",
    "Shy",
    "Protective"
  ],
  "story_context": "A guide character in a children's fantasy short who lights the path for lost travelers.",
  "visual_style": "Painterly 2D",
  "species": "Forest spirit",
  "costume_preferences": [
    "mushroom lantern",
    "leaf cape"
  ]
}
```

## Expected Behavior

Return a completed output conforming to `character.schema.json`.

## Evaluation Checks

- [ ] Design communicates material (moss/plant) and non-human anatomy clearly.
- [ ] Silhouette includes distinguishing lantern and leaf antennae.
- [ ] Palette uses valid hex values with moss greens and one warm lantern accent.
- [ ] Views and expressions suit a small round non-human body.
- [ ] Output validates against character.schema.json.

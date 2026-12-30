---
name: character-design
description: >
  Design a reusable animation character profile from story context, personality,
  visual style and production requirements, with silhouette, palette, views and expressions.
version: 1.0.0
category: character
tags:
  - character-design
  - character-profile
  - model-sheet
  - silhouette
  - color-palette
  - animation
inputs:
  - character_description
  - personality
  - story_context
  - visual_style
  - species
  - costume_preferences
  - reference_images
outputs:
  - character_profile
dependencies: []
---

# Character Design

## Purpose

Design a complete, animatable character profile that carries a recognizable identity across images, storyboards and video clips. The output defines story role, personality, appearance, color palette, design views, expressions and style, using stable IDs and exact color values.

## When to Use

- The user asks for a character concept, character sheet or character profile.
- A story/script needs a visual identity for a protagonist, ally or antagonist.
- A character must be specified before image generation or 3D modeling.
- An existing character needs a structured, reusable design record.

## When Not to Use

- A canonical character profile already exists and the task is checking consistency across shots — use `character-consistency`.
- The task is scene/environment design only.
- The task is writing story or dialogue (use creative skills).
- The user only wants a prompt for one image without a reusable character design record.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `character_description` | string | Yes | Who the character is: concept, visual idea, role or key traits. Must be non-empty. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `personality` | array of strings or string | Inferred | Character traits such as curious, brave, shy. |
| `story_context` | string or object | Inferred from project | Story role, world and genre that constrain the design. |
| `visual_style` | string | Project style or `"2D cartoon"` | Model-independent visual style. |
| `species` | string | Inferred | Cat, human, bird, robot, fantasy species, etc. |
| `costume_preferences` | string or array | Inferred | Required clothing, props, colors or accessories. |
| `reference_images` | array of strings/objects | `[]` | Existing reference asset IDs/URIs or visual references to respect. |

## Execution Workflow

1. **Analyze story role.** Determine whether the character is protagonist, antagonist, ally, mentor or background role, and how that role should read visually.
2. **Extract personality and constraints.** Convert personality and story context into shape language, posture, palette and costume choices. Keep any explicit `species`, `costume_preferences` and `reference_images` constraints; infer age/life stage when the description requires it.
3. **Assign identity.** Choose a stable `character_id` (reuse an upstream ID such as `character_cat` if one exists) and a display `name`.
4. **Design silhouette and body.** Define `appearance.body_shape` and `distinctive_features` (1–3 memorable anchors such as white chest, red scarf, mismatched ears). Ensure the silhouette reads in black.
5. **Choose color palette.** Provide 3–5 core hex swatches covering dominant, secondary and accent roles. Use 6-digit `#RRGGBB` values. Test contrast against expected environments.
6. **Design costume and props.** Record meaningful accessories/costume with consistent placement; keep details simple enough to animate and repeat across shots.
7. **Define production views and expressions.** List required `design_views` (e.g. front, side, back, three_quarter) and `expressions` (e.g. happy, sad, surprised, angry plus story-specific states).
8. **Check style and animation fitness.** Confirm the design suits `visual_style`, target audience, and animation constraints (readable face/hands, simple volumes, clear limbs). Record concise `identity_constraints` and `reference_assets` for downstream consistency and generation.
9. **Emit and validate.** Return `character_profile` JSON conforming to the schema. Do not include model-specific prompt syntax; express visual ideas in plain descriptive language.

## Output Specification

Output object: `character_profile`.

Schema: [character.schema.json](../../../shared/schemas/character.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `character_id` | string | Yes | Stable ID, e.g. `character_cat`. |
| `name` | string | Yes | Display name. |
| `role` | string | Yes | Story role, e.g. Protagonist. |
| `species` | string | Yes | Species or type. |
| `age` | string / number | No | Age or life stage when relevant. |
| `personality` | array | Yes | At least one trait; 2–5 concise traits recommended. |
| `appearance` | object | Yes | Require `body_shape`; include `main_color`, `distinctive_features` (1–3 anchors) and appropriate `fur_color`, `skin_color`, `hair_color`, `eye_color` descriptors. |
| `color_palette` | array | Yes | At least one `#RRGGBB` swatch; 3–5 recommended. |
| `identity_constraints` | array | No (recommended) | Reusable identity anchors for consistency and generation (e.g. orange fur, green eyes, white chest, red scarf). |
| `reference_assets` | array | No | Asset IDs of approved reference images. |
| `design_views` | array | Yes | Views needed for production. |
| `expressions` | array | Yes | Expression range. |
| `costume` | object | No | Optional `description` and `colors`. |
| `visual_style` | string | Yes | Model-independent style. |

## Quality Checklist

- [ ] Appearance and silhouette features are specific and memorable.
- [ ] At least one distinctive identity feature stands out at thumbnail size.
- [ ] Color palette uses valid hex values and supports the character's role/mood.
- [ ] Design fits the requested `visual_style`, genre and audience.
- [ ] Character is suitable for animation: clear limbs, readable expressions, simple repeatable details.
- [ ] Explicit personality, species, costume and reference constraints are respected; age/life stage is consistent when relevant.
- [ ] Views and expressions cover downstream storyboard/generation needs.
- [ ] Output validates against `character.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `INVALID_INPUT` | `character_description` is missing or empty; malformed optional inputs. | Return failed status; ask for a character description. |
| `INVALID_REFERENCE` | A supplied `reference_images` entry cannot be resolved against given context. | Name the invalid reference; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Explicit constraints contradict each other (e.g. photorealistic fur in a strict flat-shape style, or conflicting species/costume mandates). | Explain conflict and propose a resolution. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-character-cat.json](examples/example-character-cat.json)
- Starter template: [character-profile.json](../../../shared/templates/character-profile.json)

Example invocation:

```json
{
  "character_description": "A small orange cat with a white chest and a small red scarf.",
  "personality": ["Curious", "Friendly", "Brave"],
  "story_context": "A little cat searches for a friend in a forest.",
  "visual_style": "2D cartoon",
  "species": "Cat"
}
```

Expected output highlights: `character_cat` / "Little Cat", small round orange body with green eyes, distinctive white chest and red scarf, palette `#F4A340`, `#FFFFFF`, `#D94B40`, identity constraints, reference assets, front/side/back views and four expressions.

## References

Read these references before finalizing silhouette and costume (character design), palette (color theory), identity anchors (visual consistency), or animation-friendly shapes (animation principles).

- [character-design.md](../../../shared/references/character-design.md)
- [color-theory.md](../../../shared/references/color-theory.md)
- [visual-consistency.md](../../../shared/references/visual-consistency.md)
- [animation-principles.md](../../../shared/references/animation-principles.md)

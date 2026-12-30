---
name: scene-design
description: >
  Design an animation environment with spatial layers, lighting, atmosphere, color
  palette, character placement and aspect-ratio aware composition.
version: 1.0.0
category: scene
tags:
  - scene-design
  - environment
  - background
  - lighting
  - layout
  - animation
inputs:
  - scene_description
  - story_context
  - visual_style
  - time_of_day
  - environment_type
  - character_requirements
  - aspect_ratio
outputs:
  - scene_profile
dependencies: []
---

# Scene Design

## Purpose

Design an animation scene/environment that supports the story and gives characters readable space to act. The output specifies environment type, time of day, atmosphere, layered layout (foreground/midground/background), lighting, color palette, character placement and optional aspect ratio.

## When to Use

- The user asks for a background, location, set or environment design.
- A storyboard shot needs a consistent environment design or key art brief.
- A scene needs spatial layout, lighting and color planning before image generation.
- An existing scene must be documented as a reusable project reference.

## When Not to Use

- The task is character design — use `character-design`.
- The task is final image generation or prompt-only output — use `image-generation` with this scene profile.
- The task is writing story or script.
- The task is shot-by-shot camera planning — use `shot-planning`.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `scene_description` | string | Yes | Scene/location concept, mood, key elements or purpose. Must be non-empty. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `story_context` | string or object | Not provided | Story/script context defining the scene's narrative function. |
| `visual_style` | string | Project style or `"2D cartoon"` | Model-independent visual style. |
| `time_of_day` | string | Inferred from description | e.g. day, dawn, dusk, night, golden hour. |
| `environment_type` | string | Inferred | e.g. forest, urban, underwater, interior, desert, space. |
| `character_requirements` | array/object/string | Not provided | Character scale, activity areas or movement needs the layout must support. |
| `aspect_ratio` | string | Project ratio or `"16:9"` | Target frame ratio, e.g. 16:9, 9:16, 1:1. |

## Execution Workflow

1. **Analyze story function.** State what the scene must make the audience feel and what actions it must support (wander, confront, hide, celebrate, etc.).
2. **Define environment identity.** Choose `scene_id` (stable, e.g. `forest_001`; reuse upstream environment IDs when present), `name`, `environment_type`, `time_of_day`, `visual_style` and `atmosphere`.
3. **Design spatial layout.**
   - `foreground`: framing/parallax elements that do not block the subject.
   - `midground`: clear playable stage and landmarks where action occurs.
   - `background`: horizon, depth, scale and atmosphere elements.
4. **Plan character space.** Set `character_placement` zones (entry, action, exit, rest) with enough scale cues and clear paths. Verify layout supports `character_requirements`.
5. **Design lighting.** Choose motivated `lighting.type` and `lighting.direction` (e.g. soft_daylight from top_left; lantern_warm from right). Lighting must support time of day and mood.
6. **Define color palette.** Provide 3–5 core hex colors (`#RRGGBB`) matching atmosphere and story beat; remember how characters will separate from the background.
7. **Adapt to aspect ratio.** For 16:9 emphasize horizontal depth and leading space; for 9:16 design vertical layers and keep key action in the central vertical band; for 1:1 use balanced diagonal or centered layers.
8. **Check continuity and readability.** Preserve landmarks for repeat shots, avoid clutter in action zones, and keep value structure readable in grayscale.
9. **Emit and validate.** Return the `scene_profile` JSON object conforming to the schema.

## Output Specification

Output object: `scene_profile`.

Schema: [scene.schema.json](../../../shared/schemas/scene.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `scene_id` | string | Yes | Stable environment ID. |
| `name` | string | Yes | Human-readable location name. |
| `environment_type` | string | Yes | Category such as forest, urban, underwater. |
| `time_of_day` | string | Yes | Time/lighting period. |
| `visual_style` | string | Yes | Model-independent style. |
| `atmosphere` | string | Yes | Mood and sensory quality. |
| `aspect_ratio` | string | No | `width:height` digits form. |
| `layout` | object | Yes | `foreground`, `midground`, `background` arrays of elements. |
| `lighting` | object | Yes | `type` and `direction`. |
| `color_palette` | array | Yes | At least one `#RRGGBB` swatch; 3–5 recommended. |
| `character_placement` | array | Yes | At least one named placement zone/path. |

## Quality Checklist

- [ ] The scene fits the story background, tone and visual style.
- [ ] Foreground, midground and background are clearly separated.
- [ ] Layout leaves readable, navigable space for characters and camera action.
- [ ] Lighting type and direction support time of day and mood.
- [ ] Palette is coherent, uses valid hex values and separates from characters.
- [ ] Landmarks are stable enough for continuity across shots.
- [ ] Aspect ratio composition is considered.
- [ ] Output validates against `scene.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `INVALID_INPUT` | `scene_description` is missing/empty, or optional fields have invalid types/values. | Return failed status; request a scene description. |
| `INVALID_REFERENCE` | `character_requirements` references a character or asset ID not present in context. | Name the invalid reference; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Explicit requirements conflict (e.g. pitch-black night with bright noon sunlight direction, or impossible space for the required action). | Explain conflict and propose a consistent design. |
| `MISSING_CONTEXT` | A scene depends on an upstream ID/context that was referenced but not supplied. | Request the missing upstream context. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-scene-forest.json](examples/example-scene-forest.json)
- Starter template: [scene-profile.json](../../../shared/templates/scene-profile.json)

Example invocation:

```json
{
  "scene_description": "An enchanted forest where a small cat searches for a friend.",
  "story_context": "The Little Cat, a warm 30-second 2D animation for children.",
  "visual_style": "2D cartoon",
  "time_of_day": "day",
  "environment_type": "forest",
  "aspect_ratio": "16:9"
}
```

Expected output highlights: `forest_001` / "Enchanted Forest", soft daylight from top-left, layered grass/trees/distant forest, warm green-and-gold palette, center path for character movement.

## References

Read these references when planning layered space (environment design), mood palette (color theory), framing paths (cinematography), or continuity landmarks (visual consistency).

- [environment-design.md](../../../shared/references/environment-design.md)
- [color-theory.md](../../../shared/references/color-theory.md)
- [cinematography.md](../../../shared/references/cinematography.md)
- [visual-consistency.md](../../../shared/references/visual-consistency.md)

---
name: image-generation
description: >
  Convert character, scene, prop and storyboard designs into a model-independent image
  generation brief with references, negative constraints, aspect ratio and result acceptance.
version: 1.0.0
category: production
tags:
  - image-generation
  - prompt
  - reference-assets
  - quality-check
  - animation
inputs:
  - image_purpose
  - visual_description
  - visual_style
  - reference_images
  - character_constraints
  - scene_constraints
  - aspect_ratio
  - quality_requirements
  - result_metadata
outputs:
  - image_generation
dependencies: []
---

# Image Generation

## Purpose

Turn creative and visual designs into an executable image generation task and check the returned asset. This skill defines the model-independent brief (purpose, prompt, negative constraints, references, aspect ratio, quality requirements), delegates actual image synthesis to an external capability, and records the resulting asset and acceptance report. It does not implement model inference.

## When to Use

Supported task types:

- Character concept art (`character_concept`, `character_design`)
- Character turnaround / model sheets (`character_turnaround`)
- Character expression sheets (`character_expression_sheet`)
- Scene backgrounds / key art (`scene_background`)
- Prop design (`prop_design`)
- Storyboard frames (`storyboard_frame`)
- Image editing (`image_edit`)
- Image outpainting / extension (`image_outpaint`)

Use when a character, scene, prop, storyboard frame or asset revision needs a generation brief and acceptance check.

## When Not to Use

- The user only wants character or scene design data without an image task — use `character-design` / `scene-design`.
- The task is video generation — use `video-generation`.
- The task is model implementation, training or API hosting.
- The task is final film review/export.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `image_purpose` | string | Yes | Goal/task type, e.g. character_design, character_turnaround, scene_background, storyboard_frame. |
| `visual_description` | string | Yes | What the image must show: subject, action/pose, setting, framing and mood. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `visual_style` | string | Project style | Model-independent visual style, e.g. 2D cartoon, watercolor, stop-motion look. |
| `reference_images` | array of strings/objects | `[]` | Reference asset IDs/URIs (character profile, scene design, prior approved shot). |
| `character_constraints` | array/object | From character profile | Identity anchors and negative constraints (colors, silhouette, accessories). |
| `scene_constraints` | array/object | From scene profile | Layout, lighting direction, palette, landmarks. |
| `aspect_ratio` | string | `"1:1"` for sheets, `"16:9"` for scenes/frames | Output ratio in `width:height` digits. |
| `quality_requirements` | array/object/string | Standard acceptance | Extra requirements: consistency, background transparency, resolution, no text, etc. |
| `result_metadata` | object | None | Returned asset metadata/observations for result acceptance (`asset_id`, `file_uri`, `status`, `observed_issues`), when available. |

## Execution Workflow

1. **Define the image goal.** Clarify `image_purpose`, view/pose requirements, subject count and intended use (turnaround, expression sheet, background, storyboard frame, edit).
2. **Read related project settings.** Gather visual description, visual style, reference assets, character identity constraints and scene constraints.
3. **Organize the visual subject.** Separate primary subject, action/pose/expression, environment/background, framing and lighting.
4. **Compose the model-independent prompt.** Populate `prompt_components` and weave them into `prompt` using all nine required dimensions from the prompt standard:
   - **Subject**: who/what is shown, including defining identity features;
   - **Action**: pose, expression or action being depicted;
   - **Environment**: setting, background and props;
   - **Composition**: framing, subject placement, scale and focal emphasis;
   - **Camera**: angle, shot size and lens feel (model-independent);
   - **Lighting**: light quality, direction and mood;
   - **Style**: visual style consistent with the project;
   - **Constraints**: identity, layout, palette and negative requirements;
   - **References**: reference asset IDs/descriptions that must be respected.
   Avoid duplicate descriptions, conflicting constraints, unnecessary style-word stacking, missing identity anchors and invented plot. Express aspect ratio in `aspect_ratio`, never as vendor-specific prompt flags; keep the prompt free of model names, API parameters and seed syntax.
5. **Define negative constraints.** List concrete failure modes to avoid, especially identity drift and missing props (e.g. "Do not change the orange fur color", "Do not remove the red scarf"). Include scene/layout prohibitions if needed.
6. **Resolve references.** Validate `reference_images`/`reference_assets` against available project assets. Invalid references are errors, not invented IDs.
7. **Declare generation task.** Set `generation_id`, `aspect_ratio`, and the expected output reference (`result.asset_id`, `result.file_uri`). When the external capability has not yet returned an asset, use `result.status: "pending"` and reflect pending acceptance in `quality_check`.
8. **Accept the result.** After external generation returns (using `result_metadata` or an external probe when supplied):
   - verify file exists/readable (via supplied metadata or probe);
   - check subject matches `visual_description`;
   - verify character/scene constraints, composition, aspect ratio and style;
   - check for unacceptable artifacts.
   Set `quality_check.passed` and list any issues with severity, category and actionable suggestion.
9. **Record traceability.** Output the `image_generation` JSON object conforming to the schema; asset references and metadata allow downstream skills to reuse the asset.

## Output Specification

Output object: `image_generation`.

Schema: [image-generation.schema.json](../../../shared/schemas/image-generation.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `generation_id` | string | Yes | Stable task ID, e.g. `image_gen_001`. |
| `image_purpose` | string | Yes | Purpose / supported task type. |
| `prompt` | string | Yes | Model-independent positive description covering the nine prompt components. |
| `prompt_components` | object | No (recommended) | Structured components: `subject`, `action`, `environment`, `composition`, `camera`, `lighting`, `style`, `constraints`, `references`. |
| `negative_constraints` | array | Yes | Concrete things to avoid; may be empty but recommended. |
| `aspect_ratio` | string | Yes | `width:height` digits. |
| `reference_assets` | array | Yes | Valid asset IDs/URIs or empty. |
| `result` | object | Yes | `asset_id`, `file_uri`, `status` (pending / completed / failed / needs_review). |
| `quality_check` | object | Yes | `passed` boolean and `issues` array; each issue may include severity, category, description, suggestion. |

## Quality Checklist

- [ ] Prompt matches the intended image purpose and description.
- [ ] Prompt covers subject, action, environment, composition, camera, lighting, style, constraints and references without duplicates or conflicts.
- [ ] Character and scene constraints are reflected in positive and negative constraints.
- [ ] Composition, framing and aspect ratio fit the intended use.
- [ ] All reference assets resolve; no invented asset IDs.
- [ ] Returned file is readable and result status is accurate.
- [ ] Quality check honestly records passed/failed status and issues.
- [ ] Output is traceable and contains no model-proprietary syntax.
- [ ] Output validates against `image-generation.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `INVALID_INPUT` | `image_purpose` or `visual_description` missing/empty; invalid aspect ratio. | Return failed status with field details. |
| `MISSING_CONTEXT` | Required character/scene context was referenced but not supplied. | Request the missing context. |
| `INVALID_REFERENCE` | A reference image/asset ID cannot be resolved. | Name the invalid reference; set `recoverable: true`. |
| `GENERATION_FAILED` | External generation fails or produces no asset. | Return failed status; include cause/retry guidance. |
| `CONSTRAINT_CONFLICT` | Requested visual, identity or layout constraints contradict each other. | Explain the conflict and propose a consistent brief before generation. |
| `QUALITY_FAILED` | Returned asset is unreadable or critically violates the brief. | Report failure and issues; suggest regeneration. |
| `UNSUPPORTED_CAPABILITY` | Requested capability (e.g. required outpainting/edit mode, aspect ratio, transparency) is unsupported by the chosen backend. | Explain the limitation and request capability support or change approach. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-image-generation-cat.json](examples/example-image-generation-cat.json)
- Starter template: [image-generation-template.json](../../../shared/templates/image-generation-template.json)

Example invocation:

```json
{
  "image_purpose": "character_design",
  "visual_description": "A cute small round orange cat with a white chest, green eyes and a small red scarf, front three-quarter view.",
  "visual_style": "2D cartoon",
  "character_constraints": ["orange fur", "green eyes", "white chest", "red scarf"],
  "aspect_ratio": "1:1",
  "quality_requirements": ["plain background", "readable silhouette"]
}
```

Expected output highlights: a model-independent character prompt with two negative constraints, 1:1 ratio, completed asset `asset_cat_001` at `assets/cat.png`, and `quality_check.passed: true`.

## References

Read these references when describing character identity (character design), environment layout (environment design), palette (color theory), or consistency constraints (visual consistency).

- [character-design.md](../../../shared/references/character-design.md)
- [environment-design.md](../../../shared/references/environment-design.md)
- [color-theory.md](../../../shared/references/color-theory.md)
- [visual-consistency.md](../../../shared/references/visual-consistency.md)

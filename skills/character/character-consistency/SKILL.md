---
name: character-consistency
description: >
  Extract canonical character identity anchors and produce prioritized consistency
  constraints and correction guidance for a target shot, image or video generation task.
version: 1.0.0
category: character
tags:
  - character-consistency
  - identity
  - constraints
  - continuity
  - animation
inputs:
  - character_profile
  - reference_images
  - target_shot
  - target_pose
  - target_expression
  - target_costume
outputs:
  - consistency_constraints
dependencies:
  - character-design
---

# Character Consistency

## Purpose

Keep the same character visually recognizable across different images, storyboards and video clips. This skill reads the canonical character profile, extracts identity anchors, compares the target shot's pose, expression and costume, separates allowed animation variation from true identity drift, and outputs concrete generation constraints and corrections.

## When to Use

- A character profile exists and needs to be applied to a target shot, image or clip.
- Image/video generation needs character lock constraints and negative constraints.
- A generated result shows potential identity drift and needs structured diagnosis.
- Multiple shots need consistent identity across a sequence.

## When Not to Use

- No character profile exists yet — use `character-design` first.
- The task is creating the original character design concept.
- The task is scene/environment design only.
- The user wants an entirely new character or deliberate redesign (that is a new `character-design` task).

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `character_profile` | object | Yes | Canonical profile matching `character.schema.json`. Must contain identity-defining appearance/palette information. |
| `target_shot` | object or string | Yes | Target shot description, storyboard shot object, generated result description, or generation brief to check. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `reference_images` | array of strings/objects | `[]` | Reference asset IDs/URIs for the character (turnaround, expression sheet, prior approved shot). |
| `target_pose` | string | From target shot | Pose or action in the target. |
| `target_expression` | string | From target shot | Expression in the target. |
| `target_costume` | string | From target shot | Costume/accessory state in the target; record any story justification for change. |

## Execution Workflow

1. **Read the canonical profile.** Extract: species, body shape, core colors (fur/skin/hair/eye), color palette, distinctive features, signature accessories, costume defaults and visual style.
2. **Build `identity_constraints`.** Normalize anchors to concise values (e.g. `body_shape: "small_and_round"`, `fur_color: "orange"`, `eye_color: "green"`, `accessories: ["red_scarf"]`). Include every high-priority anchor that makes the character recognizable.
3. **Read the target.** Extract how the character is currently described or intended in `target_shot`, `target_pose`, `target_expression` and `target_costume`.
4. **Classify differences.**
   - Allowed variation: pose, expression, camera angle, squash/stretch, lighting tint, temporary dirt/wetness when story-justified.
   - Identity drift: wrong species/body shape, changed core color, missing or altered signature accessory without story reason, erased distinctive feature, costume replaced without justification.
5. **Prioritize checks.** Create `consistency_checks` covering all core anchors; mark color/silhouette/signature accessory as `high` priority. Record status (`pass`, `warning`, `fail`, `needs_review`) when a target is evaluated.
6. **Write generation constraints.** Use concrete, testable positive constraints ("Preserve the orange fur color", "Keep the red scarf around the neck") and, where needed, negative constraints ("Do not change fur color to gray").
7. **Diagnose mismatches.** For each true mismatch add `mismatches` with attribute, description and actionable suggestion; summarize in `correction_suggestions`. Do not flag permitted pose/expression changes as errors.
8. **Validate and emit.** Return the `consistency_constraints` JSON object conforming to the schema.

## Output Specification

Output object: `consistency_constraints`.

Schema: [character-consistency.schema.json](../../../shared/schemas/character-consistency.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `character_id` | string | Yes | Must match `character_profile.character_id`. |
| `target_summary` | object | No | Shot/pose/expression/costume being constrained. |
| `identity_constraints` | object | Yes | Non-empty map of canonical identity anchors. |
| `consistency_checks` | array | Yes | Each item: `attribute`, `expected`, `priority` (high/medium/low), optional `status`, `notes`. |
| `generation_constraints` | array | Yes | Concrete positive/negative constraints for image/video generation. |
| `mismatches` | array | No | True inconsistency findings with `attribute`, `description`, `suggestion`. |
| `correction_suggestions` | array | No | Prioritized fix list. |

## Quality Checklist

- [ ] Core identity features stay consistent across all constraints.
- [ ] Different poses and expressions are allowed and not mislabeled as identity errors.
- [ ] Costume/accessory changes require explicit story justification; otherwise flagged.
- [ ] Constraints are concrete, testable and model-independent.
- [ ] `character_id` matches the profile; all references resolve.
- [ ] Prioritization distinguishes high-priority anchors from secondary details.
- [ ] Output validates against `character-consistency.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `character_profile` or `target_shot` is missing, or profile has no usable identity anchors. | Return failed status and request the missing context. |
| `INVALID_REFERENCE` | A reference image/asset or target shot ID cannot be resolved, or profile ID is missing. | Name the invalid reference; set `recoverable: true`. |
| `INVALID_INPUT` | Malformed profile fields or invalid priority values. | Return field-level details. |
| `CONSTRAINT_CONFLICT` | Explicit user instruction demands a permanent identity change that contradicts the canonical profile without a redesign decision. | Explain the conflict; suggest either approving a redesign via `character-design` or keeping anchors. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-consistency-cat.json](examples/example-consistency-cat.json)
- Starter template: [character-consistency-template.json](../../../shared/templates/character-consistency-template.json)

Example invocation:

```json
{
  "character_profile": {"character_id": "character_cat", "appearance": {"body_shape": "Small and round", "fur_color": "Orange", "eye_color": "Green", "distinctive_features": ["White chest", "Small red scarf"]}},
  "target_shot": "shot_001: the cat walks cautiously through the forest",
  "target_pose": "walking",
  "target_expression": "curious"
}
```

Expected output highlights: identity constraints for orange fur, green eyes, small round body and red scarf; high-priority checks; constraints that preserve identity while allowing curious/walking variation.

## References

Read these references when defining identity anchors (visual consistency), checking silhouette and features (character design), or judging palette holds (color theory).

- [visual-consistency.md](../../../shared/references/visual-consistency.md)
- [character-design.md](../../../shared/references/character-design.md)
- [color-theory.md](../../../shared/references/color-theory.md)

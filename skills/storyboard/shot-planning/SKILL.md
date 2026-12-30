---
name: shot-planning
description: >
  Turn a storyboard shot into a professional, model-independent shot plan with
  camera framing, movement, composition layers, continuity and generation description.
version: 1.0.0
category: storyboard
tags:
  - shot-planning
  - camera
  - composition
  - continuity
  - animation
inputs:
  - storyboard
  - shot_description
  - visual_style
  - camera_preferences
  - duration_frames
outputs:
  - shot_plan
dependencies:
  - storyboard-generation
---

# Shot Planning

## Purpose

Plan a single shot from a storyboard in professional camera and composition terms. The plan defines camera framing, angle, motivated movement, subject position, foreground/midground/background layers, continuity links and a model-independent generation description. It never invents plot events absent from the storyboard.

## When to Use

- A storyboard exists and one shot needs detailed camera/composition planning.
- Image or video generation needs a precise, model-independent shot brief.
- A shot's camera movement, focus target or continuity must be defined.
- Multiple shots need consistent spatial continuity led by explicit previous/next links.

## When Not to Use

- No storyboard exists — use `storyboard-generation` first.
- The task is breaking a script into shots — that is `storyboard-generation`.
- The task is frame-level character keyframe timing — use `animation-planning`.
- The task is final image/video prompt execution or rendering.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `storyboard` | object | Yes | Storyboard matching `storyboard.schema.json`. |
| `shot_description` | string or object | Yes | Target shot selector/description: a `shot_id`, or description that uniquely identifies a shot in the storyboard. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `visual_style` | string | From project/storyboard | Model-independent visual style. |
| `camera_preferences` | object or array of strings | Inferred from narrative need | Preferred shot size, angle, movement, lens feel or constraints (e.g. locked-off, no 360 orbit). |
| `duration_frames` | integer | Storyboard shot duration | Planning window in frames. Must be positive; if inconsistent with storyboard, flag a conflict. |

## Execution Workflow

1. **Locate the target shot.** Resolve `shot_description` against the storyboard (by `shot_id` if given, otherwise unique match). If no shot matches, return `INVALID_REFERENCE`.
2. **Read the shot context.** Extract scene, duration, action, characters, environment and dialogue. Read adjacent shots to understand previous/next continuity.
3. **State narrative purpose.** Summarize what the shot must communicate; this guides every camera decision.
4. **Choose framing and angle.** Determine `shot_type` and `angle`. Honor explicit `camera_preferences` when they do not break story clarity or continuity; if they conflict, return `CONSTRAINT_CONFLICT` or explain the nearest feasible option.
5. **Plan camera movement.** Select movement and direction with a reason: `static` (direction `none`) for observation/hold, slow pan for reveal/connection, push-in for realization, pull-out for context/isolation, tracking for journey. Choose `focus_target` from valid character, environment or prop.
6. **Design composition layers.** Specify `subject_position`, `foreground`, `midground` and `background`. Maintain leading/looking room and readable value separation.
7. **Record continuity.** Set `previous_shot` and `next_shot` to adjacent storyboard shot IDs or `null` at the sequence ends. Note screen direction and eyeline consistency in the description when relevant.
8. **Write generation description.** Combine style, subject, action, framing, camera movement, lighting and mood into one concrete paragraph. Keep it model-independent and free of new plot events.
9. **Validate.** Check schema, references and duration consistency.

## Output Specification

Output object: `shot_plan`.

Schema: [shot.schema.json](../../../shared/schemas/shot.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `shot_id` | string | Yes | Must match the storyboard shot ID. |
| `duration_frames` | integer | No | Positive; include for traceability. |
| `narrative_purpose` | string | No | What the shot accomplishes. |
| `camera_plan` | object | Yes | `shot_type`, `angle`, `movement`, `movement_direction`, `focus_target`. |
| `composition` | object | Yes | `subject_position`, `foreground`, `midground`, `background`. |
| `continuity` | object | Yes | `previous_shot` and `next_shot` (`string` or `null`). |
| `generation_description` | string | Yes | Model-independent visual brief. |

Rules:

- `focus_target` and `character_ids` references must use IDs from the storyboard/project.
- Camera movement must be motivated; use `static` + `none` when no move is justified.
- `generation_description` describes only content present in the storyboard shot and its action.
- Previous/next links must reference valid storyboard shots or be `null` at the ends.

## Quality Checklist

- [ ] Camera movement has a clear narrative purpose; no decorative motion.
- [ ] Shot size, angle and composition support the beat and subject position is readable.
- [ ] Spatial continuity with adjacent shots is preserved (axis, direction, eyeline).
- [ ] No new key plot events or characters are introduced.
- [ ] `focus_target` and continuity shot IDs resolve within the storyboard.
- [ ] Duration respects the storyboard shot window.
- [ ] `generation_description` is concrete, visual and model-independent.
- [ ] Output validates against `shot.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `storyboard` or `shot_description` is missing. | Return failed status and request the missing input. |
| `INVALID_REFERENCE` | Target shot cannot be found, or continuity/focus references an unknown ID. | Name the invalid ID/shot and set `recoverable: true`. |
| `INVALID_INPUT` | Non-positive `duration_frames`, malformed camera preferences. | Return field-level details. |
| `CONSTRAINT_CONFLICT` | Camera preference conflicts with storyboard continuity, duration or story clarity. | Explain the conflict and offer a feasible alternative. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-shot-plan.json](examples/example-shot-plan.json)
- Starter template: [shot-template.json](../../../shared/templates/shot-template.json)

Example invocation:

```json
{
  "storyboard": {"storyboard_id": "storyboard_001", "shots": [{"shot_id": "shot_001"}]},
  "shot_description": "shot_001",
  "visual_style": "2D cartoon",
  "camera_preferences": ["slow pan", "eye level"],
  "duration_frames": 96
}
```

Expected output highlights: a 96-frame eye-level wide shot with a motivated slow pan left-to-right, foreground grass / midground cat / background forest, and no added plot events.

## References

Read these references when selecting camera and composition (cinematography), staging story beats (visual storytelling), or testing whether motion is motivated (animation principles).

- [cinematography.md](../../../shared/references/cinematography.md)
- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)
- [animation-principles.md](../../../shared/references/animation-principles.md)

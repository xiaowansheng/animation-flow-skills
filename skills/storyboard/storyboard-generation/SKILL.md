---
name: storyboard-generation
description: >
  Convert a scene-by-scene script into a structured storyboard of timed shots with
  framing, composition, character and environment references, action and dialogue.
version: 1.0.0
category: storyboard
tags:
  - storyboard
  - shots
  - framing
  - continuity
  - animation
inputs:
  - script
  - visual_style
  - characters
  - scenes
  - aspect_ratio
  - fps
outputs:
  - storyboard
dependencies:
  - script-writing
---

# Storyboard Generation

## Purpose

Convert an animation script into a structured storyboard. Each shot records its scene, duration in frames, framing, camera angle, composition, visual description, characters, environment, action and dialogue so later shot planning and image/video generation can work from one stable visual plan.

## When to Use

- A script with scenes, durations and action exists.
- The user needs a shot list, storyboard data or visual coverage plan.
- Scene action must be split into shots with concrete framing and continuity.
- A downstream step needs stable `shot_id`, `scene_id`, `character_ids` and `environment_id` references.

## When Not to Use

- No script or scene breakdown exists yet — use `script-writing` first.
- A storyboard already exists and only one shot needs detailed camera planning — use `shot-planning`.
- The user asks for final rendered images or video.
- The task is only character or scene concept design.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `script` | object | Yes | Script object matching `script.schema.json`, with ordered `scenes` and `duration_frames`. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `visual_style` | string | From project/script | Model-independent style, e.g. 2D cartoon. |
| `characters` | array of objects | Derived from script IDs | Character profiles or references. Validates `character_ids`. |
| `scenes` | array of objects | Derived from script locations | Scene/environment references. Map each location to a stable `environment_id`. |
| `aspect_ratio` | string | `"16:9"` | Output frame ratio, e.g. `16:9`, `9:16`, `1:1`, `2.39:1`. |
| `fps` | integer | `script.fps` or project FPS or `24` | Frame rate recorded in the storyboard and used for timing checks. |

## Execution Workflow

1. **Parse the script.** Keep scene order and `scene_id` values. If the script has no scenes or no positive durations, return an error.
2. **Set technical parameters.** Resolve `fps` (from input, `script.fps`, project FPS, or default 24) and `aspect_ratio` (default 16:9). Each scene's frame budget comes from its `duration_frames` (or legacy `duration_seconds × fps` when present).
3. **Identify action beats.** Within each scene, list beats where subject, action, viewpoint, location or time changes. Aim for shots roughly 2–8 seconds long at 24 fps; very short inserts can be 1–2 seconds, long slow beats can be longer.
4. **Assign shots.** Give each shot a unique ordered `shot_id` (`shot_001`, …) and its parent `scene_id`. Allocate integer `duration_frames` per shot so each scene's shots sum to that scene's frame budget.
5. **Design each shot.**
   - Choose `shot_type` (e.g. wide_shot, medium_shot, close_up) and `camera_angle`.
   - Write `composition`: subject position, foreground/midground/background or focal emphasis.
   - Write `visual_description` in present tense: what is actually seen.
   - Set `character_ids` only for characters visible/implied in the shot; `[]` if none.
   - Use a stable `environment_id` for each location (e.g. `forest_001`).
   - Record the visible `action` and carry `dialogue` from the script (or `null`).
6. **Maintain continuity.** Preserve screen direction and eyelines across adjacent shots; avoid unmotivated 180° flips; vary shot sizes to support the beat. For vertical/tall ratios, favor stacked depth and central action; for wide ratios, use horizontal leading space.
7. **Validate references.** Every `scene_id` must exist in the script; every `character_id` must be known; every `environment_id` must remain consistent for the same location.
8. **Validate duration math.** Sum of all shot `duration_frames` must equal the sum of script scene `duration_frames` (or rounded legacy durations in frames) and the project duration.
9. **Emit and validate.** Return the `storyboard` JSON object conforming to the schema.

## Output Specification

Output object: `storyboard`.

Schema: [storyboard.schema.json](../../../shared/schemas/storyboard.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `storyboard_id` | string | Yes | Stable ID, e.g. `storyboard_001`. |
| `aspect_ratio` | string | Yes | `width:height` digits form. |
| `fps` | integer | No | Target FPS; include for traceability. |
| `total_duration_frames` | integer | No | Sum of all shot durations. |
| `shots` | array | Yes | At least one shot, in playback order. |
| `shots[].shot_id` | string | Yes | Unique stable ID. |
| `shots[].scene_id` | string | Yes | Existing script scene ID. |
| `shots[].duration_frames` | integer | Yes | Positive integer frames. |
| `shots[].shot_type` | string | Yes | e.g. wide_shot, medium_shot, close_up. |
| `shots[].camera_angle` | string | Yes | e.g. eye_level, high_angle, low_angle. |
| `shots[].composition` | string | Yes | Subject placement and visual focus. |
| `shots[].visual_description` | string | Yes | Visible content in present tense. |
| `shots[].character_ids` | array | Yes | May be empty. |
| `shots[].environment_id` | string | Yes | Stable environment ID. |
| `shots[].action` | string | Yes | Action performed in the shot. |
| `shots[].dialogue` | string / array / object / null | Yes | Carried script dialogue, or null. |

## Quality Checklist

- [ ] Every script scene and story beat is represented in order.
- [ ] Shot durations are positive integers and sum to the total frame budget.
- [ ] Compositions are readable and identify subject placement.
- [ ] Shot variety and transitions serve the story; continuity is maintained.
- [ ] All `scene_id`, `character_id` and `environment_id` references are valid and consistent.
- [ ] Shot duration matches action complexity (no crowded action in a 1-second wide shot unless intentional).
- [ ] No key plot event is invented beyond the script.
- [ ] Output validates against `storyboard.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `script` is missing or has no usable scenes/action. | Return failed status and request a valid script. |
| `INVALID_INPUT` | Non-positive duration, invalid FPS/aspect ratio, or malformed fields. | Return failed status with field details. |
| `INVALID_REFERENCE` | A `scene_id`, `character_id` or `environment_id` does not resolve to provided context. | Name the invalid reference; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Required coverage cannot fit the requested duration or aspect ratio constraints. | Explain the conflict and suggest fewer beats, longer runtime or different framing. |
| `SCHEMA_ERROR` | Output fails schema validation. | Fix before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-storyboard.json](examples/example-storyboard.json)
- Starter template: [storyboard-template.json](../../../shared/templates/storyboard-template.json) and [storyboard-template.md](../../../shared/templates/storyboard-template.md)

Example invocation:

```json
{
  "script": {"script_id": "script_001", "title": "The Little Cat", "scenes": [{"scene_id": "scene_001"}]},
  "visual_style": "2D cartoon",
  "aspect_ratio": "16:9",
  "fps": 24
}
```

Expected output highlights: `fps: 24`, six shots across three scenes — 96 + 96 + 144 + 192 + 96 + 96 = 720 frames (30 s @ 24 fps), with consistent characters and environment IDs.

## References

Read these references when designing shot coverage and continuity (cinematography), visual beats (visual storytelling), or frame budgets (animation timing).

- [cinematography.md](../../../shared/references/cinematography.md)
- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)

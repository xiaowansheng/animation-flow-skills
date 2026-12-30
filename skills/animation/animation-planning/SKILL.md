---
name: animation-planning
description: >
  Convert a storyboard shot and shot plan into a frame-accurate animation plan with
  character motions, ordered keyframes, interpolation and camera animation timing.
version: 1.0.0
category: animation
tags:
  - animation-planning
  - keyframes
  - timing
  - motion
  - camera-animation
  - animation
inputs:
  - storyboard
  - shot_plan
  - character_profiles
  - scene_design
  - duration_frames
  - fps
  - motion_style
outputs:
  - animation_plan
dependencies:
  - storyboard-generation
  - shot-planning
---

# Animation Planning

## Purpose

Translate a static shot into an executable animation plan. The plan defines each character motion, its start/end frames, ordered key poses, interpolation type and camera animation timing, all in integer frames at the target FPS.

## When to Use

- A storyboard shot and its shot plan exist and need motion/keyframe planning.
- The user asks for animation timing, walk cycles, action beats or camera movement schedules.
- A video generation task needs precise motion requirements.
- Multiple characters or motions must be coordinated within a shot duration.

## When Not to Use

- No storyboard or shot plan exists — use `storyboard-generation` / `shot-planning` first.
- The task is only storyboard layout or static shot framing.
- The task is final video generation/rendering — use `video-generation`.
- The task is review of an already generated clip — use `video-review-and-export`.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `storyboard` | object | Yes | Storyboard matching `storyboard.schema.json`; provides target shot and shot duration/fps. |
| `shot_plan` | object | Yes | Shot plan matching `shot.schema.json`; provides camera movement, framing and focus. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `character_profiles` | array/object | Derived from storyboard | Character profiles/IDs used to validate `character_id` and constrain motion by body design. |
| `scene_design` | object | None | Scene profile for environment constraints (paths, obstacles, lighting). |
| `duration_frames` | integer | Storyboard shot duration | Shot duration in frames. Must match storyboard shot unless explicitly overriding with approval; conflicts return `CONSTRAINT_CONFLICT`. |
| `fps` | integer | Storyboard/project FPS or `24` | Frames per second for timing checks. |
| `motion_style` | string | `"natural"` | Motion character, e.g. natural, snappy, floaty, heavy, limited. |

## Execution Workflow

1. **Resolve the shot.** Match `shot_plan.shot_id` to the storyboard shot. If either is missing or the shot is unknown, return `MISSING_CONTEXT` or `INVALID_REFERENCE`.
2. **Resolve timing.** Determine `fps` (project/storyboard default 24) and `duration_frames` from the storyboard shot (or explicit input). Validate positive integers. If explicit `duration_frames` conflicts with the shot duration, return `CONSTRAINT_CONFLICT` unless the override is explicitly approved, then record it.
3. **Analyze action.** Read shot action, character IDs and camera plan. Identify the motion subject(s), action phases (anticipation → action → follow-through/settle) and any environment/camera motion.
4. **Plan character motions.** For each motion define:
   - stable `motion_id`, valid `character_id`, descriptive `action`;
   - `start_frame` and `end_frame` inside `0..duration_frames` (allow overlap for multi-character actions);
   - key poses at integer frames in ascending order, including start and end poses; add anticipation/settle keys where needed (or property/value tracks when animating a numeric property such as `position.x`);
   - deliberate `interpolation` (e.g. smooth/ease_in_out for natural movement, linear for constant mechanical motion, step for held poses, spring/overshoot for impact).
5. **Plan secondary motion.** Where useful, add follow-through keys for tails, ears, scarf, hair or props, either as extra keyframes/poses or a separate motion for another character.
6. **Plan camera animation.** Convert `shot_plan.camera_plan` movement into `camera_animation`: `type`, `start_frame`, `end_frame`, `direction`. Use `static` + `none` (or 0..duration) when no move is justified. Keep camera movement from obscuring the subject; finish before the final frame when a settle hold is needed.
7. **Check temporal integrity.**
   - `fps` and `duration_frames` are positive integers;
   - every motion satisfies `0 ≤ start_frame < end_frame ≤ duration_frames`;
   - keyframes are sorted by `frame`, unique or non-decreasing, and within motion bounds;
   - camera bounds stay within `0..duration_frames`;
   - motions cover the story action without unintended dead time.
8. **Check continuity and fit.** Ensure motion agrees with shot composition, scene space and character design; avoid actions the body cannot physically perform within the duration.
9. **Emit and validate.** Return the `animation_plan` JSON object conforming to the schema.

## Output Specification

Output object: `animation_plan`.

Schema: [animation.schema.json](../../../shared/schemas/animation.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `animation_id` | string | Yes | Stable ID, e.g. `animation_001`. |
| `shot_id` | string | Yes | Must match the planned shot. |
| `fps` | integer | Yes | Positive integer. |
| `duration_frames` | integer | Yes | Positive integer; matches shot. |
| `motions` | array | Yes | May be empty only for a fully static shot; normally ≥ 1. |
| `motions[].motion_id` | string | Yes | Unique within plan. |
| `motions[].character_id` | string | Yes | Valid character ID. |
| `motions[].action` | string | Yes (pose tracks) | Action description for pose-based animation. |
| `motions[].start_frame` / `end_frame` | integer | Yes (pose tracks) | Within 0..duration; start < end. |
| `motions[].property` | string | Yes (property tracks) | Animatable property, e.g. `position.x` (protocol §7.7). |
| `motions[].keyframes` | array | Yes | Pose tracks: `{"frame", "pose"}`; property tracks: `{"frame", "value"}`. Integer ascending frames. |
| `motions[].interpolation` | string | Yes | linear, ease, ease_in, ease_out, ease_in_out, smooth, step, bezier, spring. |
| `camera_animation` | object | Yes (recommended) | `type`, `start_frame`, `end_frame`, `direction`. Optional in the schema only for property-track protocol records. |

Supports both pose-based keyframes (story action timing) and property/value tracks (numeric track animation such as `position.x`), while keeping all frame values as integers.

## Quality Checklist

- [ ] Actions match the story situation and character personality/design.
- [ ] All frame ranges are valid and within shot duration.
- [ ] Keyframes are ordered correctly and cover start/middle/end poses.
- [ ] Transitions/easing suit the motion style and weight.
- [ ] Camera movement supports composition and does not fight the subject action.
- [ ] Total duration matches the storyboard shot and FPS target.
- [ ] Multi-character actions are coordinated without impossible collisions.
- [ ] Output validates against `animation.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `storyboard` or `shot_plan` is missing, or no usable shot data exists. | Return failed status; request missing input. |
| `INVALID_REFERENCE` | `shot_id` is not in the storyboard, or a motion `character_id` is unknown. | Name the invalid reference; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Explicit duration/FPS conflicts with storyboard, or required action cannot fit shot duration. | Explain conflict; propose adjusted timing/duration. |
| `INVALID_INPUT` | Non-integer/negative frames, unsorted keyframes, malformed fields. | Return field-level details. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-animation-plan.json](examples/example-animation-plan.json)
- Starter template: [animation-plan.json](../../../shared/templates/animation-plan.json)

Example invocation:

```json
{
  "storyboard": {"storyboard_id": "storyboard_001", "fps": 24, "shots": [{"shot_id": "shot_001", "duration_frames": 96}]},
  "shot_plan": {"shot_id": "shot_001", "camera_plan": {"movement": "slow_pan", "movement_direction": "left_to_right"}},
  "character_profiles": [{"character_id": "character_cat"}],
  "duration_frames": 96,
  "fps": 24,
  "motion_style": "natural"
}
```

Expected output highlights: a 96-frame plan at 24 FPS with a 72-frame smooth walk motion (standing → left_step → right_step → standing) and a 0–96 left-to-right pan.

## References

Read these references when designing motion and follow-through (animation principles), frame timing/easing (animation timing), camera movement (cinematography), or action readability (visual storytelling).

- [animation-principles.md](../../../shared/references/animation-principles.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)
- [cinematography.md](../../../shared/references/cinematography.md)
- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)

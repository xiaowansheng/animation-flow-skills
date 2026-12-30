---
name: video-generation
description: >
  Convert shot plans, animation plans and character/scene references into a model-independent
  video generation task with motion requirements, capability checks and result acceptance.
version: 1.0.0
category: production
tags:
  - video-generation
  - prompt
  - motion
  - reference-assets
  - capability-check
  - animation
inputs:
  - shot_plan
  - animation_plan
  - character_references
  - scene_references
  - start_frame
  - end_frame
  - duration_frames
  - fps
  - aspect_ratio
  - backend_capabilities
outputs:
  - video_generation
dependencies:
  - shot-planning
  - animation-planning
---

# Video Generation

## Purpose

Turn shot, animation, character and scene plans into an executable video generation task and check the returned clip. The skill composes a model-independent prompt, declares motion requirements, timing, aspect ratio, reference assets and required backend capabilities, then records the generated video asset and quality check. It does not implement video model inference.

## When to Use

- A `shot-planning` result and `animation-planning` result are ready and need a video generation brief.
- The user asks for a shot clip, animated sequence or video prompt from planned shots.
- Generated video must be accepted against storyboard/animation requirements.
- A workflow needs start/end frame conditioning or reference-image requirements expressed independently of a model vendor.

## When Not to Use

- No shot or animation plan exists — use `storyboard-generation`, `shot-planning` and `animation-planning` first.
- The task is still image generation — use `image-generation`.
- The task is reviewing an existing video and defining export — use `video-review-and-export`.
- The task is implementing model inference or a render service.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `shot_plan` | object | Yes | Shot plan matching `shot.schema.json` (camera, composition, continuity, generation description). |
| `animation_plan` | object | Yes | Animation plan matching `animation.schema.json` for the same shot. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `character_references` | array/object | From project | Character profile/asset references, including consistent `character_id` and asset IDs. |
| `scene_references` | array/object | From project | Scene profile/reference assets and `environment_id`. |
| `start_frame` | string/object | None | Start-frame image asset reference (ID/URI/object) when conditioning is supported. |
| `end_frame` | string/object | None | End-frame image asset reference when supported. |
| `duration_frames` | integer | `animation_plan.duration_frames` | Clip duration in frames; must be positive. |
| `fps` | integer | `animation_plan.fps` | Target frame rate. |
| `aspect_ratio` | string | Project/storyboard ratio | Output ratio, e.g. `16:9`, `9:16`, `1:1`. |
| `backend_capabilities` | array/object | Not specified | Capabilities of the external video backend (duration limits, reference images, first/last frame, motion control, resolution, fps). |

## Execution Workflow

1. **Read the shot plan.** Extract framing, angle, camera movement, composition layers, continuity and generation description. Validate `shot_plan.shot_id` is non-empty.
2. **Read the animation plan.** Extract `fps`, `duration_frames`, character motions/keyframes and camera animation. If `animation_plan.shot_id` differs from `shot_plan.shot_id`, return `CONSTRAINT_CONFLICT` (or `INVALID_REFERENCE` if the shot does not exist).
3. **Resolve technical parameters.** Confirm positive integer `duration_frames`, `fps` and valid `aspect_ratio`. If explicit inputs conflict with the animation plan, return `CONSTRAINT_CONFLICT`. Check every motion/camera frame range stays within `duration_frames`.
4. **Check references.** Resolve `character_references`, `scene_references`, `start_frame` and `end_frame` to asset IDs/URIs. If any reference is unresolved, return `INVALID_REFERENCE`. Keep character identity anchors available for prompt/constraints.
5. **Check capabilities before promising output.** Compare requirements against `backend_capabilities` when provided: duration, fps, resolution, aspect ratio, reference-image count, first/last-frame support, motion control. Do not assume every model supports the same features. If a required capability is unsupported, return `UNSUPPORTED_CAPABILITY` with the specific gap.
6. **Compose the video prompt.** Populate `prompt_components` and weave them into `prompt` using all nine prompt dimensions:
   - **Subject**: characters/objects with identity anchors;
   - **Action**: action progression from the animation plan;
   - **Environment**: setting, scene landmarks and props;
   - **Composition**: framing, subject placement and continuity;
   - **Camera**: shot size/angle/movement from the shot plan;
   - **Lighting**: quality, direction and mood;
   - **Style**: visual style consistent with the project;
   - **Constraints**: identity, motion, timing and negative requirements;
   - **References**: reference asset IDs and frame assets.
   Avoid duplicates, conflicting constraints, style-word stacking, missing identity anchors and invented plot; no vendor flags or parameter syntax.
7. **Write motion requirements.** List concrete checks derived from the animation plan, e.g. "Natural walking motion", "Stable character appearance", "Smooth camera movement left to right", "Preserve red scarf throughout".
8. **Assemble the task.** Set `video_generation_id`, `shot_id`, `reference_assets` (character/scene/start/end references), `duration_frames`, `fps`, `aspect_ratio`, optional `start_frame_asset`/`end_frame_asset`, `capability_requirements`, and expected/returned `result`.
9. **Record result and accept.** After external generation: verify file/status, duration, fps, aspect ratio, adherence to shot description, character identity stability, motion matching the animation plan and absence of unacceptable corruption. Set `quality_check` and issues.
10. **Emit and validate.** Return the `video_generation` JSON object conforming to the schema.

## Output Specification

Output object: `video_generation`.

Schema: [video-generation.schema.json](../../../shared/schemas/video-generation.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `video_generation_id` | string | Yes | Stable task ID, e.g. `video_gen_001`. |
| `shot_id` | string | Yes | Must match shot plan and animation plan. |
| `prompt` | string | Yes | Model-independent video description covering the nine prompt components. |
| `prompt_components` | object | No (recommended) | Structured components: `subject`, `action`, `environment`, `composition`, `camera`, `lighting`, `style`, `constraints`, `references`. |
| `reference_assets` | array | Yes | Asset IDs/URIs used as references. |
| `duration_frames` | integer | Yes | Positive integer. |
| `fps` | integer | Yes | Positive integer. |
| `aspect_ratio` | string | Yes | `width:height` digits. |
| `motion_requirements` | array | Yes | At least one concrete motion/consistency requirement. |
| `start_frame_asset` / `end_frame_asset` | string | No | Present when first/last frame conditioning is used. |
| `capability_requirements` | array | No | Required backend capabilities (duration, refs, control). |
| `result` | object | Yes | `asset_id`, `file_uri`, `status`. |
| `quality_check` | object | No | `passed` boolean, `issues` array. |

## Quality Checklist

- [ ] Video brief matches shot description and animation plan.
- [ ] Prompt covers subject, action, environment, composition, camera, lighting, style, constraints and references without duplicates or conflicts.
- [ ] Character identity constraints are included and stable.
- [ ] Motion requirements match the animation plan; timing/fps/aspect match inputs.
- [ ] Reference assets resolve and are listed.
- [ ] Backend capabilities are checked; no unsupported assumption is made.
- [ ] Result duration, aspect ratio and file status are verified.
- [ ] No severe visual corruption or unacceptable generation error is accepted.
- [ ] Output validates against `video-generation.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `shot_plan` or `animation_plan` missing, or no usable shot data. | Return failed status and request missing input. |
| `INVALID_REFERENCE` | Unknown `shot_id`, character/scene reference or frame asset. | Name invalid reference; set `recoverable: true`. |
| `INVALID_INPUT` | Non-positive duration/fps, malformed aspect ratio, invalid types. | Return field-level details. |
| `CONSTRAINT_CONFLICT` | Shot/animation shot IDs disagree; explicit duration/fps conflicts with plans; motions exceed clip bounds; prompt constraints contradict each other. | Explain conflict and propose corrected timing or constraints. |
| `UNSUPPORTED_CAPABILITY` | Backend cannot satisfy required refs, first/last frame, duration, fps, resolution or aspect ratio. | State exact missing capability and suggested fallback (split shot, change ratio, different backend). |
| `GENERATION_FAILED` | External generation fails or returns no video. | Return failure with cause/retry guidance. |
| `QUALITY_FAILED` | Returned video is unreadable or critically violates brief. | Record issues and request regeneration. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-video-generation-shot-001.json](examples/example-video-generation-shot-001.json)
- Starter template: [video-generation-template.json](../../../shared/templates/video-generation-template.json)

Example invocation:

```json
{
  "shot_plan": {"shot_id": "shot_001", "camera_plan": {"movement": "slow_pan", "movement_direction": "left_to_right"}},
  "animation_plan": {"shot_id": "shot_001", "duration_frames": 96, "fps": 24, "motions": [{"action": "walking"}]},
  "character_references": ["asset_cat_001"],
  "scene_references": ["asset_forest_001"],
  "duration_frames": 96,
  "fps": 24,
  "aspect_ratio": "16:9"
}
```

Expected output highlights: a 96-frame, 24 fps, 16:9 shot brief for `shot_001` with character and forest references, three motion requirements, completed asset `video_001` at `assets/shot_001.mp4` and passing quality check.

## References

Read these references when describing camera motion (cinematography), frame timing (animation timing), identity stability (visual consistency), or weight and motion (animation principles).

- [cinematography.md](../../../shared/references/cinematography.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)
- [visual-consistency.md](../../../shared/references/visual-consistency.md)
- [animation-principles.md](../../../shared/references/animation-principles.md)

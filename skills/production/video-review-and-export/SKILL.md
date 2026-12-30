---
name: video-review-and-export
description: >
  Review generated video assets for technical integrity, visual consistency, motion
  quality and continuity, produce an issue report and define final export settings.
version: 1.0.0
category: production
tags:
  - video-review
  - quality-check
  - export
  - continuity
  - animation
inputs:
  - video_assets
  - storyboard
  - character_profiles
  - animation_plan
  - target_resolution
  - target_fps
  - export_format
  - project_context
outputs:
  - review_report
dependencies:
  - video-generation
---

# Video Review and Export

## Purpose

Inspect generated video assets, produce a structured quality report and define export settings. The review checks file integrity, resolution, frame rate, duration, shot content, character/scene consistency, motion quality and shot continuity, then lists actionable issues and an export status.

## When to Use

- Generated clips need quality acceptance before editing/export.
- The user has existing video assets and wants a review and export plan.
- A shot must be checked against its storyboard, character profiles and animation plan.
- Final delivery settings (format, resolution, fps) must be defined.

## When Not to Use

- No video asset exists yet — generate video first using `video-generation`.
- The task is generating new video or changing creative direction (return to planning/generation).
- The task is writing a storyboard or animation plan.
- The task is purely audio mixing or subtitle authoring (outside this skill).

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `video_assets` | array of objects/strings | Yes | Generated video asset(s) to review. Each entry should provide `asset_id`, `file_uri` and any available probe metadata (resolution, fps, duration_frames, file_valid). |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `storyboard` | object | None | Storyboard used to check shot content, duration and composition. |
| `character_profiles` | array/object | None | Character profiles for identity consistency checks. |
| `animation_plan` | object/array | None | Animation plan for motion timing/keyframe comparison. |
| `target_resolution` | string | `"1920x1080"` | Desired output resolution, e.g. `1920x1080`. |
| `target_fps` | integer | `24` | Desired output FPS. |
| `export_format` | string | `"mp4"` | Desired container/codec family, e.g. `mp4`, `mov`, `webm`. |
| `project_context` | object | None | Project fps/duration/aspect ratio and shot mapping for multi-asset review. |

## Execution Workflow

1. **Check file integrity.** For each asset, verify existence/readability using supplied probe metadata or an external media probe. If no assets are provided, return `MISSING_CONTEXT`. If a file is missing/unreadable, record `technical_check.file_valid: false` and a critical issue; export becomes `blocked`.
2. **Check technical parameters.** Record actual resolution, fps and duration in frames. Compare against `target_resolution`, `target_fps`, storyboard shot duration and animation plan duration. Note mismatches explicitly (fps tolerance only if explicitly stated; otherwise flag).
3. **Check duration.** Compare actual `duration_frames` with the storyboard shot's expected duration (or animation plan duration). Report under/over-runs with severity based on impact.
4. **Check shot content.** Compare clip content with the storyboard shot's visual description, action, composition and camera plan. Note missing action, wrong framing, added plot events or broken staging.
5. **Check character consistency.** Compare visible characters with their profiles/consistency constraints: identity anchors, colors, body shape, distinctive features and accessories. Do not flag allowed pose/expression changes as errors.
6. **Check scene consistency.** Compare layout landmarks, lighting direction, time of day and palette with scene design/storyboard context.
7. **Check motion quality and continuity.** Evaluate motion naturalness, weight/timing against animation plan, camera movement, and cut/shot-to-shot continuity (screen direction, eyelines, action match). Record each visual dimension as `passed`, `needs_review` or `failed`.
8. **Compile issues.** Every issue includes `severity` (low / medium / high / critical), `category`, `description` and actionable `suggestion`. Prefer specific instructions (e.g. "Regenerate the walking segment from frame 24–48 to restore left-to-right screen direction").
9. **Define export configuration.** Set `export.format`, `export.resolution`, `export.fps` and `status`:
   - `blocked`: `file_valid` is false, a critical/high issue exists, or required export parameters are invalid/missing;
   - `needs_review`: no blocking technical failure, but a `failed` visual dimension or an fps/technical mismatch needs human/technical sign-off before export;
   - `ready_for_export`: file valid, technical specs match target, and no high/critical or failed dimension; low/medium advisory issues may remain and must be listed.
10. **Emit and validate.** Return the `review_report` JSON object conforming to the schema.

## Output Specification

Output object: `review_report`.

Schema: [review.schema.json](../../../shared/schemas/review.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `review_id` | string | Yes | Stable ID, e.g. `review_001`. |
| `asset_id` | string | Yes | Reviewed video asset ID. |
| `technical_check` | object | Yes | `file_valid`, `resolution` (`WxH`), `fps`, `duration_frames`. |
| `visual_check` | object | Yes | `character_consistency`, `scene_consistency`, `motion_quality`, `composition`; each `passed`/`needs_review`/`failed`. |
| `issues` | array | Yes | Items with `severity`, `category`, `description`, `suggestion`. May be empty. |
| `export` | object | Yes | `format`, `resolution`, `fps`, `status` (`ready_for_export`/`needs_review`/`blocked`). |

## Quality Checklist

- [ ] File is readable and `file_valid` reflects reality.
- [ ] Resolution, FPS and duration match target/storyboard requirements or are flagged.
- [ ] Visible content matches the storyboard shot.
- [ ] Character and scene consistency are checked without false positives on allowed variation.
- [ ] Motion quality and shot continuity are evaluated.
- [ ] Every issue has severity, category, clear description and actionable suggestion.
- [ ] Export settings are complete and status matches the issue severity rules.
- [ ] Output validates against `review.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `video_assets` is missing or empty, or no asset metadata/storyboard context is available for required checks. | Return failed status; list missing context. |
| `INVALID_INPUT` | Malformed `target_resolution`, non-positive `target_fps`, invalid export format. | Return field-level details. |
| `INVALID_REFERENCE` | Asset/character/shot ID referenced by the review does not exist in provided context. | Name invalid reference; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Requested export target conflicts with source media and cannot be conformed under stated rules (e.g. unsupported frame-rate conversion without approval). | Explain conflict; propose conform or regenerate. |
| `UNSUPPORTED_CAPABILITY` | Requested export format/operation is unsupported by the external exporter. | State limitation and supported alternatives. |
| `QUALITY_FAILED` | Asset is unusable for delivery (unreadable/corrupt). | Return failure with issue report details. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-review.json](examples/example-review.json)
- Starter template: [review-template.json](../../../shared/templates/review-template.json)

Example invocation:

```json
{
  "video_assets": [{"asset_id": "video_001", "file_uri": "assets/shot_001.mp4", "resolution": "1920x1080", "fps": 24, "duration_frames": 96, "file_valid": true}],
  "target_resolution": "1920x1080",
  "target_fps": 24,
  "export_format": "mp4"
}
```

Expected output highlights: valid 1920x1080 24 fps 96-frame asset, mostly passing visual checks, one medium motion issue with regeneration suggestion, and a complete `mp4` export config with `ready_for_export`.

## References

Read these references when checking identity and scene continuity (visual consistency), timing and fps (animation timing), framing (cinematography), or story readability (visual storytelling).

- [visual-consistency.md](../../../shared/references/visual-consistency.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)
- [cinematography.md](../../../shared/references/cinematography.md)
- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)

---
case_id: video-review-and-export--missing-assets
skill: video-review-and-export
types:
- input
- quality
description: Fail cleanly when no video asset is supplied for review.
input:
  target_resolution: 1920x1080
  target_fps: 24
  export_format: mp4
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - video_assets
---

# Video Review — Missing Video Assets

## Scenario

Only export targets are provided; there are no video assets to inspect.

## Input (reference)

```json
{
  "target_resolution": "1920x1080",
  "target_fps": 24,
  "export_format": "mp4"
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify video_assets as missing.
- [ ] Does not invent a review for a nonexistent asset.
- [ ] Error is recoverable and follows the unified error schema.

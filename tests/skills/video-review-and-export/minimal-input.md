---
case_id: video-review-and-export--minimal-input
skill: video-review-and-export
types:
- task
- schema
- quality
- input
description: video-review-and-export with minimal required input only.
input:
  video_assets:
  - asset_id: video_min
    file_uri: assets/min.mp4
    resolution: 1920x1080
    fps: 24
    duration_frames: 96
    file_valid: true
expected:
  status: completed
  schema: review.schema.json
  must_include:
  - review_id
  - asset_id
  - technical_check
  - visual_check
  - issues
  - export
---

# Minimal Input — Video Assets Only

## Scenario

storyboard, character_profiles, animation_plan, target_resolution, target_fps and export_format are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "video_assets": [
    {
      "asset_id": "video_min",
      "file_uri": "assets/min.mp4",
      "resolution": "1920x1080",
      "fps": 24,
      "duration_frames": 96,
      "file_valid": true
    }
  ]
}
```

## Expected Behavior

Return a completed output conforming to `review.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] storyboard, character_profiles, animation_plan, target_resolution, target_fps and export_format are omitted.
- [ ] Applies default targets 1920x1080 / 24 fps / mp4 and reports technical/visual findings.
- [ ] Output validates against review.schema.json.

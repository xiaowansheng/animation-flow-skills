---
case_id: video-review-and-export--missing-optional
skill: video-review-and-export
types:
- task
- schema
- quality
- input
description: video-review-and-export with some optional parameters omitted.
input:
  video_assets:
  - asset_id: video_min2
    file_uri: assets/min2.mp4
    resolution: 1280x720
    fps: 24
    duration_frames: 72
    file_valid: true
  target_resolution: 1920x1080
expected:
  status: completed
  schema: review.schema.json
  must_include:
  - technical_check
  - issues
  - export
---

# Missing Optional Parameters — Target Resolution Only

## Scenario

Supplies target_resolution only; omits storyboard, characters, animation plan, target_fps and export_format. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "video_assets": [
    {
      "asset_id": "video_min2",
      "file_uri": "assets/min2.mp4",
      "resolution": "1280x720",
      "fps": 24,
      "duration_frames": 72,
      "file_valid": true
    }
  ],
  "target_resolution": "1920x1080"
}
```

## Expected Behavior

Return a completed output conforming to `review.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies target_resolution only; omits storyboard, characters, animation plan, target_fps and export_format.
- [ ] Defaults target_fps to 24 and export_format to mp4; flags the 1280x720 resolution mismatch.
- [ ] Output validates against review.schema.json.

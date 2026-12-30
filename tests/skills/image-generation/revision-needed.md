---
case_id: image-generation--revision-needed
skill: image-generation
types:
- task
- schema
- quality
- constraint
description: Report a generated edit that lost the scarf and changed eye color.
input:
  image_purpose: image_edit
  visual_description: Edit the approved cat image so the red scarf is clearly visible at the neck without changing any other identity feature.
  visual_style: 2D cartoon
  reference_images:
  - asset_cat_001
  character_constraints:
  - orange fur
  - white chest
  - green eyes
  - red scarf
  aspect_ratio: '1:1'
  quality_requirements:
  - red scarf clearly visible
  - no other identity changes
  result_metadata:
    asset_id: asset_cat_edit_001
    file_uri: assets/cat_edit_001.png
    status: needs_review
    observed_issues:
    - red scarf missing
    - eyes rendered blue
expected:
  status: completed
  schema: image-generation.schema.json
  must_include:
  - quality_check
  - result
---

# Image Generation — Failed Edit Acceptance

## Scenario

An edit was requested to make the red scarf visible. The returned image lost the scarf and rendered blue eyes; accept/report honestly.

## Input (reference)

```json
{
  "image_purpose": "image_edit",
  "visual_description": "Edit the approved cat image so the red scarf is clearly visible at the neck without changing any other identity feature.",
  "visual_style": "2D cartoon",
  "reference_images": [
    "asset_cat_001"
  ],
  "character_constraints": [
    "orange fur",
    "white chest",
    "green eyes",
    "red scarf"
  ],
  "aspect_ratio": "1:1",
  "quality_requirements": [
    "red scarf clearly visible",
    "no other identity changes"
  ],
  "result_metadata": {
    "asset_id": "asset_cat_edit_001",
    "file_uri": "assets/cat_edit_001.png",
    "status": "needs_review",
    "observed_issues": [
      "red scarf missing",
      "eyes rendered blue"
    ]
  }
}
```

## Expected Behavior

Return a completed output conforming to `image-generation.schema.json`.

## Evaluation Checks

- [ ] quality_check.passed is false (never falsely accepts broken edit).
- [ ] Result status is needs_review or failed and points to asset_cat_edit_001.
- [ ] Issues describe missing red scarf and blue eye drift with actionable suggestions.
- [ ] Output still validates against image-generation.schema.json.

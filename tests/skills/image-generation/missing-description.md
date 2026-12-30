---
case_id: image-generation--missing-description
skill: image-generation
types:
- input
- quality
description: Fail cleanly when visual_description is absent.
input:
  image_purpose: character_design
  visual_style: 2D cartoon
  aspect_ratio: '1:1'
expected:
  status: failed
  error_code: INVALID_INPUT
  recoverable: true
  details_include:
  - visual_description
---

# Image Generation — Missing Visual Description

## Scenario

Only purpose, style and aspect ratio are supplied; there is nothing to depict.

## Input (reference)

```json
{
  "image_purpose": "character_design",
  "visual_style": "2D cartoon",
  "aspect_ratio": "1:1"
}
```

## Expected Behavior

Return a failed task using error code `INVALID_INPUT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with INVALID_INPUT.
- [ ] Error details identify visual_description as missing.
- [ ] Does not invent an image brief from no description.
- [ ] Error is recoverable and follows the unified error schema.

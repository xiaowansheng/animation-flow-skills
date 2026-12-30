---
case_id: scene-design--missing-description
skill: scene-design
types:
- input
- quality
description: Fail cleanly when scene_description is absent.
input:
  visual_style: 2D cartoon
  time_of_day: night
expected:
  status: failed
  error_code: INVALID_INPUT
  recoverable: true
  details_include:
  - scene_description
---

# Scene Design — Missing Description

## Scenario

Only style and time of day are provided; no scene description exists.

## Input (reference)

```json
{
  "visual_style": "2D cartoon",
  "time_of_day": "night"
}
```

## Expected Behavior

Return a failed task using error code `INVALID_INPUT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with INVALID_INPUT.
- [ ] Error details identify scene_description as missing.
- [ ] Does not fabricate an environment without a description.
- [ ] Error is recoverable and follows the unified error schema.

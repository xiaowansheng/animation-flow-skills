---
case_id: storyboard-generation--missing-script
skill: storyboard-generation
types:
- input
- quality
description: Fail cleanly when no script is provided.
input:
  visual_style: 2D cartoon
  aspect_ratio: '16:9'
  fps: 24
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - script
---

# Storyboard Generation — Missing Script

## Scenario

Only style, ratio and fps are supplied.

## Input (reference)

```json
{
  "visual_style": "2D cartoon",
  "aspect_ratio": "16:9",
  "fps": 24
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify script as missing.
- [ ] Does not fabricate scenes or shots.
- [ ] Error is recoverable and uses the unified error schema.

---
case_id: script-writing--missing-story
skill: script-writing
types:
- input
- quality
description: Fail cleanly when the story input is absent.
input:
  duration_frames: 720
  fps: 24
  dialogue_language: en
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - story
---

# Script Writing — Missing Story

## Scenario

Only duration and language are provided; there is no story structure to script.

## Input (reference)

```json
{
  "duration_frames": 720,
  "fps": 24,
  "dialogue_language": "en"
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify story as missing.
- [ ] Does not invent a story or script.
- [ ] Error is recoverable and follows the unified error schema.

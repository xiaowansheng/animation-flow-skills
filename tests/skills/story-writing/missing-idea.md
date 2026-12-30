---
case_id: story-writing--missing-idea
skill: story-writing
types:
- input
- quality
description: Fail cleanly when no idea object is supplied.
input:
  duration_seconds: 30
  tone: Warm and playful
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - idea
---

# Story Writing — Missing Idea Context

## Scenario

The request provides a duration and tone but no idea or concept.

## Input (reference)

```json
{
  "duration_seconds": 30,
  "tone": "Warm and playful"
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify idea as missing.
- [ ] Does not fabricate a story from an empty premise.
- [ ] Error is recoverable and follows the unified error schema.

---
case_id: idea-development--incomplete-input
skill: idea-development
types:
- input
- quality
description: Reject a request that has tone and duration but no user_idea.
input:
  duration_seconds: 30
  tone: Warm and playful
expected:
  status: failed
  error_code: INVALID_INPUT
  recoverable: true
  details_include:
  - user_idea
---

# Idea Development — Missing Core Idea

## Scenario

The input supplies duration and tone only; the essential user_idea is absent.

## Input (reference)

```json
{
  "duration_seconds": 30,
  "tone": "Warm and playful"
}
```

## Expected Behavior

Return a failed task using error code `INVALID_INPUT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with INVALID_INPUT.
- [ ] Error details identify user_idea as missing.
- [ ] Does not invent or fabricate a replacement premise.
- [ ] Error is recoverable and uses the unified error shape.

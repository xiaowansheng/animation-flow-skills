---
case_id: character-consistency--missing-profile
skill: character-consistency
types:
- input
- quality
description: Fail cleanly when no character profile is supplied.
input:
  target_shot: 'shot_001: cat walks through the forest'
  target_pose: walking
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - character_profile
---

# Character Consistency — Missing Profile

## Scenario

A target pose and shot are given but the canonical character profile is absent.

## Input (reference)

```json
{
  "target_shot": "shot_001: cat walks through the forest",
  "target_pose": "walking"
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify character_profile as missing.
- [ ] Does not invent identity anchors without a canonical profile.
- [ ] Error is recoverable and follows the unified error schema.

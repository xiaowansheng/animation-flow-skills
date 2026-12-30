---
case_id: character-design--incomplete-input
skill: character-design
types:
- input
- quality
description: Fail cleanly when character_description is absent.
input:
  personality:
  - Brave
  visual_style: 2D cartoon
expected:
  status: failed
  error_code: INVALID_INPUT
  recoverable: true
  details_include:
  - character_description
---

# Character Design — Missing Description

## Scenario

Only personality and style are given; there is no character description to design from.

## Input (reference)

```json
{
  "personality": [
    "Brave"
  ],
  "visual_style": "2D cartoon"
}
```

## Expected Behavior

Return a failed task using error code `INVALID_INPUT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with INVALID_INPUT.
- [ ] Error details identify character_description as missing.
- [ ] Does not invent a character profile from thin air.
- [ ] Error is recoverable and follows the unified error schema.

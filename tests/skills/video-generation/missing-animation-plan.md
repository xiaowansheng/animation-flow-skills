---
case_id: video-generation--missing-animation-plan
skill: video-generation
types:
- input
- quality
description: Fail cleanly when animation_plan is absent.
input:
  shot_plan:
    schema_version: 1.0.0
    shot_id: shot_001
    duration_frames: 96
    narrative_purpose: Establish the cat's playful curiosity and draw it away from the safe path.
    camera_plan:
      shot_type: wide_shot
      angle: eye_level
      movement: slow_pan
      movement_direction: left_to_right
      focus_target: character_cat
    composition:
      subject_position: left_center
      foreground: tall grass
      midground: cat and butterfly on a sunlit path
      background: forest edge with two old trees
    continuity:
      previous_shot: null
      next_shot: shot_002
    generation_description: A warm 2D cartoon wide shot of a small orange cat bounding through tall grass after a blue butterfly, with the camera panning gently from left to right at eye level and ending as the cat reaches two old trees at the forest edge.
  character_references:
  - asset_cat_001
  duration_frames: 96
  fps: 24
  aspect_ratio: '16:9'
expected:
  status: failed
  error_code: MISSING_CONTEXT
  recoverable: true
  details_include:
  - animation_plan
---

# Video Generation — Missing Animation Plan

## Scenario

A shot plan is provided but the animation plan required for motion timing is missing.

## Input (reference)

```json
{
  "shot_plan": {
    "schema_version": "1.0.0",
    "shot_id": "shot_001",
    "duration_frames": 96,
    "narrative_purpose": "Establish the cat's playful curiosity and draw it away from the safe path.",
    "camera_plan": {
      "shot_type": "wide_shot",
      "angle": "eye_level",
      "movement": "slow_pan",
      "movement_direction": "left_to_right",
      "focus_target": "character_cat"
    },
    "composition": {
      "subject_position": "left_center",
      "foreground": "tall grass",
      "midground": "cat and butterfly on a sunlit path",
      "background": "forest edge with two old trees"
    },
    "continuity": {
      "previous_shot": null,
      "next_shot": "shot_002"
    },
    "generation_description": "A warm 2D cartoon wide shot of a small orange cat bounding through tall grass after a blue butterfly, with the camera panning gently from left to right at eye level and ending as the cat reaches two old trees at the forest edge."
  },
  "character_references": [
    "asset_cat_001"
  ],
  "duration_frames": 96,
  "fps": 24,
  "aspect_ratio": "16:9"
}
```

## Expected Behavior

Return a failed task using error code `MISSING_CONTEXT` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with MISSING_CONTEXT.
- [ ] Error details identify animation_plan as missing.
- [ ] Does not invent motion timing without the animation plan.
- [ ] Error is recoverable and follows the unified error schema.

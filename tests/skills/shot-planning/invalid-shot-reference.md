---
case_id: shot-planning--invalid-shot-reference
skill: shot-planning
types:
- input
- quality
description: Return INVALID_REFERENCE for a shot ID that does not exist in the storyboard.
input:
  storyboard:
    storyboard_id: storyboard_001
    aspect_ratio: '16:9'
    fps: 24
    shots:
    - shot_id: shot_001
      scene_id: scene_001
      duration_frames: 96
      shot_type: wide_shot
      camera_angle: eye_level
      composition: Cat left third.
      visual_description: A cat walks into a forest.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: walking
      dialogue: null
    - shot_id: shot_002
      scene_id: scene_001
      duration_frames: 96
      shot_type: medium_shot
      camera_angle: eye_level
      composition: Cat hears a sound.
      visual_description: The cat stops and listens.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: listening
      dialogue: null
  shot_description: shot_099
  visual_style: 2D cartoon
  duration_frames: 96
expected:
  status: failed
  error_code: INVALID_REFERENCE
  recoverable: true
  details_include:
  - shot_099
---

# Shot Planning — Unknown Shot ID

## Scenario

The storyboard contains shot_001 and shot_002, but the request selects shot_099.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "shots": [
      {
        "shot_id": "shot_001",
        "scene_id": "scene_001",
        "duration_frames": 96,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "composition": "Cat left third.",
        "visual_description": "A cat walks into a forest.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "walking",
        "dialogue": null
      },
      {
        "shot_id": "shot_002",
        "scene_id": "scene_001",
        "duration_frames": 96,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "Cat hears a sound.",
        "visual_description": "The cat stops and listens.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "listening",
        "dialogue": null
      }
    ]
  },
  "shot_description": "shot_099",
  "visual_style": "2D cartoon",
  "duration_frames": 96
}
```

## Expected Behavior

Return a failed task using error code `INVALID_REFERENCE` (recoverable: true).

## Evaluation Checks

- [ ] Returns failed status with INVALID_REFERENCE.
- [ ] Error details include shot_099.
- [ ] Does not fabricate a shot plan for an unknown shot.
- [ ] Error is recoverable and follows the unified error schema.

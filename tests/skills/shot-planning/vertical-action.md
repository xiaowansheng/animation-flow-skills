---
case_id: shot-planning--vertical-action
skill: shot-planning
types:
- task
- schema
- quality
- constraint
description: Plan a 9:16 vertical tracking shot with active movement.
input:
  storyboard:
    storyboard_id: storyboard_vertical_001
    aspect_ratio: '9:16'
    fps: 30
    shots:
    - shot_id: shot_020
      scene_id: scene_020
      duration_frames: 72
      shot_type: wide_shot
      camera_angle: eye_level
      composition: A paper glider sweeps down the central vertical band of a narrow canyon.
      visual_description: A white paper glider zigzags down a tall narrow canyon between sunlit rock walls.
      character_ids: []
      environment_id: canyon_001
      action: The glider banks left and descends toward the canyon floor.
      dialogue: null
  shot_description: shot_020
  visual_style: Soft painterly 2D
  camera_preferences:
  - tracking shot
  - low angle
  duration_frames: 72
expected:
  status: completed
  schema: shot.schema.json
  must_include:
  - camera_plan
  - composition
  - continuity
---

# Shot Planning — Vertical Canyon Tracking Shot

## Scenario

Plan shot_020, where a paper glider banks down a narrow canyon. The storyboard ratio is 9:16.

## Input (reference)

```json
{
  "storyboard": {
    "storyboard_id": "storyboard_vertical_001",
    "aspect_ratio": "9:16",
    "fps": 30,
    "shots": [
      {
        "shot_id": "shot_020",
        "scene_id": "scene_020",
        "duration_frames": 72,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "composition": "A paper glider sweeps down the central vertical band of a narrow canyon.",
        "visual_description": "A white paper glider zigzags down a tall narrow canyon between sunlit rock walls.",
        "character_ids": [],
        "environment_id": "canyon_001",
        "action": "The glider banks left and descends toward the canyon floor.",
        "dialogue": null
      }
    ]
  },
  "shot_description": "shot_020",
  "visual_style": "Soft painterly 2D",
  "camera_preferences": [
    "tracking shot",
    "low angle"
  ],
  "duration_frames": 72
}
```

## Expected Behavior

Return a completed output conforming to `shot.schema.json`.

## Evaluation Checks

- [ ] shot_id is shot_020 and duration is 72 frames.
- [ ] Composition is designed for 9:16 vertical framing (subject in central vertical band).
- [ ] Camera movement is tracking/follow with direction matching the glider's descent/bank.
- [ ] Focus target/environment reference canyon_001; no new plot events.

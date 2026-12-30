---
case_id: storyboard-generation--vertical-short
skill: storyboard-generation
types:
- task
- schema
- quality
- constraint
- regression
description: Board a 15-second vertical short at 30 fps with tall framing.
input:
  script:
    script_id: script_moon_moth
    title: Moon Moth
    fps: 30
    scenes:
    - scene_id: scene_010
      location: Bedroom window
      time_of_day: Night
      duration_frames: 180
      action: A pale moth taps against a bedroom window while a child watches from bed.
      dialogue: []
      sound_cues:
      - Soft wing taps
      - Night crickets
    - scene_id: scene_011
      location: Balcony
      time_of_day: Moonlit night
      duration_frames: 270
      action: The moth finds a balcony lamp and the child opens the curtain to let moonlight in; the moth glows and circles the lamp.
      dialogue: []
      sound_cues:
      - Glass door slide
      - Gentle chimes
  visual_style: Soft painterly 2D
  characters: []
  scenes:
  - scene_id: scene_010
    location: Bedroom window
    environment_id: bedroom_night_001
  - scene_id: scene_011
    location: Balcony
    environment_id: balcony_night_001
  aspect_ratio: '9:16'
  fps: 30
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - aspect_ratio
  - shots
---

# Storyboard Generation — Moon Moth (9:16, 30 fps, 450 frames)

## Scenario

Convert Moon Moth (6 s + 9 s scenes) into a 9:16 vertical storyboard at 30 fps.

## Input (reference)

```json
{
  "script": {
    "script_id": "script_moon_moth",
    "title": "Moon Moth",
    "fps": 30,
    "scenes": [
      {
        "scene_id": "scene_010",
        "location": "Bedroom window",
        "time_of_day": "Night",
        "duration_frames": 180,
        "action": "A pale moth taps against a bedroom window while a child watches from bed.",
        "dialogue": [],
        "sound_cues": [
          "Soft wing taps",
          "Night crickets"
        ]
      },
      {
        "scene_id": "scene_011",
        "location": "Balcony",
        "time_of_day": "Moonlit night",
        "duration_frames": 270,
        "action": "The moth finds a balcony lamp and the child opens the curtain to let moonlight in; the moth glows and circles the lamp.",
        "dialogue": [],
        "sound_cues": [
          "Glass door slide",
          "Gentle chimes"
        ]
      }
    ]
  },
  "visual_style": "Soft painterly 2D",
  "characters": [],
  "scenes": [
    {
      "scene_id": "scene_010",
      "location": "Bedroom window",
      "environment_id": "bedroom_night_001"
    },
    {
      "scene_id": "scene_011",
      "location": "Balcony",
      "environment_id": "balcony_night_001"
    }
  ],
  "aspect_ratio": "9:16",
  "fps": 30
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json`.

## Evaluation Checks

- [ ] aspect_ratio is 9:16 and fps is 30.
- [ ] Shot durations sum to 450 frames (180 + 270).
- [ ] Compositions are planned for vertical framing (central vertical action band, stacked depth).
- [ ] Environment IDs stay consistent per location.

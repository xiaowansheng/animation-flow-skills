---
case_id: storyboard-generation--single-shot-constraint
skill: storyboard-generation
types:
- task
- schema
- quality
- constraint
description: Respect a hard single-continuous-shot requirement for an 8-second scene.
input:
  script:
    script_id: script_lighthouse
    title: The Lighthouse Lamp
    fps: 24
    scenes:
    - scene_id: scene_030
      location: Lighthouse lamp room
      time_of_day: Storm dusk
      duration_frames: 192
      purpose: 'Single continuous take: no cuts; the lamp dims and relights as the keeper shields the flame.'
      action: The lighthouse lamp flickers in the storm. A gloved hand cups the glass, and the beam blazes back across the waves.
      dialogue: []
      sound_cues:
      - Rain on glass
      - Lamp hiss
      - Distant foghorn
  visual_style: Atmospheric 2D
  characters: []
  scenes:
  - scene_id: scene_030
    location: Lighthouse lamp room
    environment_id: lamp_room_001
  aspect_ratio: '16:9'
  fps: 24
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - shots
---

# Storyboard Generation — The Lighthouse Lamp (single shot, 192 frames)

## Scenario

The Lighthouse Lamp scene explicitly requires one continuous take with no cuts.

## Input (reference)

```json
{
  "script": {
    "script_id": "script_lighthouse",
    "title": "The Lighthouse Lamp",
    "fps": 24,
    "scenes": [
      {
        "scene_id": "scene_030",
        "location": "Lighthouse lamp room",
        "time_of_day": "Storm dusk",
        "duration_frames": 192,
        "purpose": "Single continuous take: no cuts; the lamp dims and relights as the keeper shields the flame.",
        "action": "The lighthouse lamp flickers in the storm. A gloved hand cups the glass, and the beam blazes back across the waves.",
        "dialogue": [],
        "sound_cues": [
          "Rain on glass",
          "Lamp hiss",
          "Distant foghorn"
        ]
      }
    ]
  },
  "visual_style": "Atmospheric 2D",
  "characters": [],
  "scenes": [
    {
      "scene_id": "scene_030",
      "location": "Lighthouse lamp room",
      "environment_id": "lamp_room_001"
    }
  ],
  "aspect_ratio": "16:9",
  "fps": 24
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json`.

## Evaluation Checks

- [ ] Produces exactly one shot with shot_id shot_001 and duration_frames 192.
- [ ] Scene ID is scene_030 and environment_id is lamp_room_001.
- [ ] Action stays within the script (lamp flicker -> shielding -> beam relights).
- [ ] No extra cut or second shot is introduced.

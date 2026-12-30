---
case_id: storyboard-generation--basic-little-cat
skill: storyboard-generation
types:
- task
- schema
- quality
- regression
description: Convert the 30-second cat script into six shots totaling 720 frames.
input:
  script:
    schema_version: 1.0.0
    script_id: script_001
    title: The Little Cat
    dialogue_language: en
    scenes:
    - scene_id: scene_001
      location: Forest edge
      time_of_day: Day
      purpose: Introduce the cat and pull it away from the safe path.
      action: A small orange cat bounds after a blue butterfly through tall grass. The butterfly slips between two old trees. The cat stops at the forest edge, looks back and realizes the path is gone.
      dialogue:
      - character_id: character_cat
        text: Where is everyone?
        type: dialogue
      sound_cues:
      - Playful woodland ambience
      - Soft wing flutter
      - Leaves rustling in the breeze
      transition: cut
      duration_frames: 192
    - scene_id: scene_002
      location: Deep forest
      time_of_day: Filtered daylight
      purpose: Escalate loneliness and fear, then reveal a sign of friendship.
      action: The cat climbs twisting roots. Shadows stretch across the path. A twig snaps and the cat spins around, then curls up with its tail close. A soft two-note chirp drifts through the trees. The cat lifts its ears.
      dialogue:
      - character_id: character_cat
        text: Hello? Is someone there?
        type: dialogue
      sound_cues:
      - Low hollow forest wind
      - Sharp twig snap
      - Distant two-note chirp
      transition: whip pan into light
      duration_frames: 336
    - scene_id: scene_003
      location: Sunny clearing
      time_of_day: Afternoon
      purpose: Resolve the search with a warm, visible friendship beat.
      action: The cat pushes through ferns into a golden clearing. A small blue bird with a leaf tangled around one wing chirps from a low branch. The cat gently tugs the leaf free. The bird hops onto the cat's head, and they trot off together.
      dialogue:
      - character_id: character_cat
        text: Found you!
        type: dialogue
      sound_cues:
      - Warm strings swell
      - Bright bird chirp
      - Gentle evening breeze
      transition: fade out
      duration_frames: 192
    fps: 24
  visual_style: 2D cartoon
  characters:
  - character_id: character_cat
    name: Little Cat
  scenes:
  - scene_id: scene_001
    location: Forest edge
    environment_id: forest_001
  - scene_id: scene_002
    location: Deep forest
    environment_id: forest_001
  - scene_id: scene_003
    location: Sunny clearing
    environment_id: forest_001
  aspect_ratio: '16:9'
  fps: 24
expected:
  status: completed
  schema: storyboard.schema.json
  must_include:
  - storyboard_id
  - aspect_ratio
  - shots
  expected_output: expected-output.json
---

# Storyboard Generation — The Little Cat (720 frames)

## Scenario

Board the three-scene Little Cat script at 24 fps in 16:9.

## Input (reference)

```json
{
  "script": {
    "schema_version": "1.0.0",
    "script_id": "script_001",
    "title": "The Little Cat",
    "dialogue_language": "en",
    "scenes": [
      {
        "scene_id": "scene_001",
        "location": "Forest edge",
        "time_of_day": "Day",
        "purpose": "Introduce the cat and pull it away from the safe path.",
        "action": "A small orange cat bounds after a blue butterfly through tall grass. The butterfly slips between two old trees. The cat stops at the forest edge, looks back and realizes the path is gone.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Where is everyone?",
            "type": "dialogue"
          }
        ],
        "sound_cues": [
          "Playful woodland ambience",
          "Soft wing flutter",
          "Leaves rustling in the breeze"
        ],
        "transition": "cut",
        "duration_frames": 192
      },
      {
        "scene_id": "scene_002",
        "location": "Deep forest",
        "time_of_day": "Filtered daylight",
        "purpose": "Escalate loneliness and fear, then reveal a sign of friendship.",
        "action": "The cat climbs twisting roots. Shadows stretch across the path. A twig snaps and the cat spins around, then curls up with its tail close. A soft two-note chirp drifts through the trees. The cat lifts its ears.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Hello? Is someone there?",
            "type": "dialogue"
          }
        ],
        "sound_cues": [
          "Low hollow forest wind",
          "Sharp twig snap",
          "Distant two-note chirp"
        ],
        "transition": "whip pan into light",
        "duration_frames": 336
      },
      {
        "scene_id": "scene_003",
        "location": "Sunny clearing",
        "time_of_day": "Afternoon",
        "purpose": "Resolve the search with a warm, visible friendship beat.",
        "action": "The cat pushes through ferns into a golden clearing. A small blue bird with a leaf tangled around one wing chirps from a low branch. The cat gently tugs the leaf free. The bird hops onto the cat's head, and they trot off together.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Found you!",
            "type": "dialogue"
          }
        ],
        "sound_cues": [
          "Warm strings swell",
          "Bright bird chirp",
          "Gentle evening breeze"
        ],
        "transition": "fade out",
        "duration_frames": 192
      }
    ],
    "fps": 24
  },
  "visual_style": "2D cartoon",
  "characters": [
    {
      "character_id": "character_cat",
      "name": "Little Cat"
    }
  ],
  "scenes": [
    {
      "scene_id": "scene_001",
      "location": "Forest edge",
      "environment_id": "forest_001"
    },
    {
      "scene_id": "scene_002",
      "location": "Deep forest",
      "environment_id": "forest_001"
    },
    {
      "scene_id": "scene_003",
      "location": "Sunny clearing",
      "environment_id": "forest_001"
    }
  ],
  "aspect_ratio": "16:9",
  "fps": 24
}
```

## Expected Behavior

Return a completed output conforming to `storyboard.schema.json`.

## Evaluation Checks

- [ ] Total shot duration equals 720 frames (30 s x 24 fps).
- [ ] All scene IDs match the script and appear in order.
- [ ] Each shot has framing, angle, composition, description, character IDs, environment ID, action and dialogue.
- [ ] Character IDs reference character_cat only.
- [ ] Output validates against storyboard.schema.json and matches the primary example.

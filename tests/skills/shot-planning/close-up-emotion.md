---
case_id: shot-planning--close-up-emotion
skill: shot-planning
types:
- task
- schema
- quality
- constraint
- regression
description: Plan an emotional close-up push-in for shot_004.
input:
  storyboard:
    schema_version: 1.0.0
    storyboard_id: storyboard_001
    aspect_ratio: '16:9'
    fps: 24
    total_duration_frames: 720
    shots:
    - shot_id: shot_001
      scene_id: scene_001
      duration_frames: 96
      shot_type: wide_shot
      camera_angle: eye_level
      composition: The cat is positioned in the left third, with the butterfly leading the eye toward two old trees on the right.
      visual_description: A small orange cat bounds through tall grass at the forest edge, chasing a blue butterfly toward two old trees.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat runs after the butterfly and stops at the treeline.
      dialogue: null
    - shot_id: shot_002
      scene_id: scene_001
      duration_frames: 96
      shot_type: medium_shot
      camera_angle: eye_level
      composition: The cat is centered low in frame, framed by dark tree trunks, with the vanishing path filling the background.
      visual_description: The cat looks back over its shoulder and discovers the path home has disappeared behind dense trees.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat stops, looks back and speaks.
      dialogue:
      - character_id: character_cat
        text: Where is everyone?
        type: dialogue
    - shot_id: shot_003
      scene_id: scene_002
      duration_frames: 144
      shot_type: wide_shot
      camera_angle: high_angle
      composition: The cat is small at lower center while twisting roots lead diagonally through the frame and long shadows close in from the left.
      visual_description: The cat climbs over twisting roots in a shadowy forest as long shadows stretch across the path.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat climbs roots and searches for a way forward.
      dialogue: null
    - shot_id: shot_004
      scene_id: scene_002
      duration_frames: 192
      shot_type: medium_shot
      camera_angle: eye_level
      composition: The cat curls at the left third, a dark hollow sits on the right, and a faint warm glimmer shows deep in the background.
      visual_description: A twig snaps; the cat spins around, curls up, then lifts its ears as a soft distant chirp drifts through the trees.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat reacts to a twig snap, curls up, hears a chirp and looks up.
      dialogue:
      - character_id: character_cat
        text: Hello? Is someone there?
        type: dialogue
    - shot_id: shot_005
      scene_id: scene_003
      duration_frames: 96
      shot_type: wide_shot
      camera_angle: low_angle
      composition: The cat stands at center framed by ferns, golden light opens behind, and a small blue bird perches on a low branch to the right.
      visual_description: The cat pushes through ferns into a golden clearing and discovers a small blue bird on a low branch.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat enters the clearing and approaches the bird.
      dialogue: null
    - shot_id: shot_006
      scene_id: scene_003
      duration_frames: 96
      shot_type: medium_shot
      camera_angle: eye_level
      composition: The cat and bird share a centered two-shot in warm light with soft blurred trees behind.
      visual_description: The cat frees a leaf from the bird's wing; the bird hops onto the cat's head and they trot away together.
      character_ids:
      - character_cat
      environment_id: forest_001
      action: The cat frees the bird; the bird hops onto the cat's head; they leave together.
      dialogue:
      - character_id: character_cat
        text: Found you!
        type: dialogue
  shot_description: shot_004
  visual_style: 2D cartoon
  camera_preferences:
  - close-up
  - slow push-in
  - eye level
  duration_frames: 192
expected:
  status: completed
  schema: shot.schema.json
  must_include:
  - shot_id
  - camera_plan
  - composition
  - continuity
  - generation_description
---

# Shot Planning — Close-Up Reaction

## Scenario

The cat hears a distant chirp and lifts its ears. Plan shot_004 as an intimate close-up with a slow push-in.

## Input (reference)

```json
{
  "storyboard": {
    "schema_version": "1.0.0",
    "storyboard_id": "storyboard_001",
    "aspect_ratio": "16:9",
    "fps": 24,
    "total_duration_frames": 720,
    "shots": [
      {
        "shot_id": "shot_001",
        "scene_id": "scene_001",
        "duration_frames": 96,
        "shot_type": "wide_shot",
        "camera_angle": "eye_level",
        "composition": "The cat is positioned in the left third, with the butterfly leading the eye toward two old trees on the right.",
        "visual_description": "A small orange cat bounds through tall grass at the forest edge, chasing a blue butterfly toward two old trees.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat runs after the butterfly and stops at the treeline.",
        "dialogue": null
      },
      {
        "shot_id": "shot_002",
        "scene_id": "scene_001",
        "duration_frames": 96,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "The cat is centered low in frame, framed by dark tree trunks, with the vanishing path filling the background.",
        "visual_description": "The cat looks back over its shoulder and discovers the path home has disappeared behind dense trees.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat stops, looks back and speaks.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Where is everyone?",
            "type": "dialogue"
          }
        ]
      },
      {
        "shot_id": "shot_003",
        "scene_id": "scene_002",
        "duration_frames": 144,
        "shot_type": "wide_shot",
        "camera_angle": "high_angle",
        "composition": "The cat is small at lower center while twisting roots lead diagonally through the frame and long shadows close in from the left.",
        "visual_description": "The cat climbs over twisting roots in a shadowy forest as long shadows stretch across the path.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat climbs roots and searches for a way forward.",
        "dialogue": null
      },
      {
        "shot_id": "shot_004",
        "scene_id": "scene_002",
        "duration_frames": 192,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "The cat curls at the left third, a dark hollow sits on the right, and a faint warm glimmer shows deep in the background.",
        "visual_description": "A twig snaps; the cat spins around, curls up, then lifts its ears as a soft distant chirp drifts through the trees.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat reacts to a twig snap, curls up, hears a chirp and looks up.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Hello? Is someone there?",
            "type": "dialogue"
          }
        ]
      },
      {
        "shot_id": "shot_005",
        "scene_id": "scene_003",
        "duration_frames": 96,
        "shot_type": "wide_shot",
        "camera_angle": "low_angle",
        "composition": "The cat stands at center framed by ferns, golden light opens behind, and a small blue bird perches on a low branch to the right.",
        "visual_description": "The cat pushes through ferns into a golden clearing and discovers a small blue bird on a low branch.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat enters the clearing and approaches the bird.",
        "dialogue": null
      },
      {
        "shot_id": "shot_006",
        "scene_id": "scene_003",
        "duration_frames": 96,
        "shot_type": "medium_shot",
        "camera_angle": "eye_level",
        "composition": "The cat and bird share a centered two-shot in warm light with soft blurred trees behind.",
        "visual_description": "The cat frees a leaf from the bird's wing; the bird hops onto the cat's head and they trot away together.",
        "character_ids": [
          "character_cat"
        ],
        "environment_id": "forest_001",
        "action": "The cat frees the bird; the bird hops onto the cat's head; they leave together.",
        "dialogue": [
          {
            "character_id": "character_cat",
            "text": "Found you!",
            "type": "dialogue"
          }
        ]
      }
    ]
  },
  "shot_description": "shot_004",
  "visual_style": "2D cartoon",
  "camera_preferences": [
    "close-up",
    "slow push-in",
    "eye level"
  ],
  "duration_frames": 192
}
```

## Expected Behavior

Return a completed output conforming to `shot.schema.json`.

## Evaluation Checks

- [ ] shot_id is shot_004 and framing is a close-up or tight medium shot.
- [ ] Camera movement is a gentle push-in with clear purpose (realization/hope).
- [ ] Focus target is character_cat; composition isolates face/ears in a forest background.
- [ ] Continuity links previous_shot shot_003 and next_shot shot_005.
- [ ] The plan stays within the storyboard action and adds no characters.

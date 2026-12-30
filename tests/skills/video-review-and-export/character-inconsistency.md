---
case_id: video-review-and-export--character-inconsistency
skill: video-review-and-export
types:
- task
- schema
- quality
- constraint
description: Flag blue fur and missing scarf as character consistency failure.
input:
  video_assets:
  - asset_id: video_002
    file_uri: assets/shot_002.mp4
    resolution: 1920x1080
    fps: 24
    duration_frames: 96
    file_valid: true
    review_notes:
    - character fur appears blue
    - red scarf is missing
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
  character_profiles:
  - schema_version: 1.0.0
    character_id: character_cat
    name: Little Cat
    role: Protagonist
    species: Cat
    age: Young kitten
    personality:
    - Curious
    - Friendly
    - Brave
    appearance:
      body_shape: Small and round
      fur_color: Orange
      eye_color: Green
      distinctive_features:
      - White chest
      - Small red scarf
      main_color: orange
    color_palette:
    - '#F4A340'
    - '#FFFFFF'
    - '#D94B40'
    design_views:
    - front
    - side
    - back
    expressions:
    - happy
    - sad
    - surprised
    - angry
    visual_style: 2D cartoon
    identity_constraints:
    - Small round body
    - Orange fur
    - Green eyes
    - White chest
    - Small red scarf
    reference_assets:
    - asset_cat_001
  target_resolution: 1920x1080
  target_fps: 24
  export_format: mp4
expected:
  status: completed
  schema: review.schema.json
  must_include:
  - visual_check
  - issues
  - export
---

# Video Review — Character Identity Drift

## Scenario

Review shot_002 clip where the cat appears blue and the red scarf is missing.

## Input (reference)

```json
{
  "video_assets": [
    {
      "asset_id": "video_002",
      "file_uri": "assets/shot_002.mp4",
      "resolution": "1920x1080",
      "fps": 24,
      "duration_frames": 96,
      "file_valid": true,
      "review_notes": [
        "character fur appears blue",
        "red scarf is missing"
      ]
    }
  ],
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
  "character_profiles": [
    {
      "schema_version": "1.0.0",
      "character_id": "character_cat",
      "name": "Little Cat",
      "role": "Protagonist",
      "species": "Cat",
      "age": "Young kitten",
      "personality": [
        "Curious",
        "Friendly",
        "Brave"
      ],
      "appearance": {
        "body_shape": "Small and round",
        "fur_color": "Orange",
        "eye_color": "Green",
        "distinctive_features": [
          "White chest",
          "Small red scarf"
        ],
        "main_color": "orange"
      },
      "color_palette": [
        "#F4A340",
        "#FFFFFF",
        "#D94B40"
      ],
      "design_views": [
        "front",
        "side",
        "back"
      ],
      "expressions": [
        "happy",
        "sad",
        "surprised",
        "angry"
      ],
      "visual_style": "2D cartoon",
      "identity_constraints": [
        "Small round body",
        "Orange fur",
        "Green eyes",
        "White chest",
        "Small red scarf"
      ],
      "reference_assets": [
        "asset_cat_001"
      ]
    }
  ],
  "target_resolution": "1920x1080",
  "target_fps": 24,
  "export_format": "mp4"
}
```

## Expected Behavior

Return a completed output conforming to `review.schema.json`.

## Evaluation Checks

- [ ] visual_check.character_consistency is failed or needs_review.
- [ ] Issues describe blue fur drift and missing red scarf with high/critical severity and correction suggestion.
- [ ] export.status is blocked (or not ready_for_export).
- [ ] Review references the canonical orange fur and red scarf anchors.

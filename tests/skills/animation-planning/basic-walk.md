---
case_id: animation-planning--basic-walk
skill: animation-planning
types:
- task
- schema
- quality
- regression
description: Plan the walk motion and pan for shot_001 at 24 fps.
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
  scene_design:
    schema_version: 1.0.0
    scene_id: forest_001
    name: Enchanted Forest
    environment_type: forest
    time_of_day: day
    visual_style: 2D cartoon
    atmosphere: Warm and magical
    aspect_ratio: '16:9'
    layout:
      foreground:
      - grass
      - flowers
      midground:
      - trees
      - walking_path
      background:
      - distant_trees
      - sky
    lighting:
      type: soft_daylight
      direction: top_left
    color_palette:
    - '#83B96C'
    - '#B9D99B'
    - '#E9D9A6'
    character_placement:
    - center_path
    reference_assets:
    - asset_forest_001
  duration_frames: 96
  fps: 24
  motion_style: natural
expected:
  status: completed
  schema: animation.schema.json
  must_include:
  - animation_id
  - shot_id
  - fps
  - duration_frames
  - motions
  - camera_animation
  expected_output: expected-output.json
---

# Animation Planning — Little Cat Walk (96 frames)

## Scenario

Create the frame-accurate animation plan for shot_001: the cat bounds/walks after the butterfly across 96 frames with a gentle pan.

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
  "scene_design": {
    "schema_version": "1.0.0",
    "scene_id": "forest_001",
    "name": "Enchanted Forest",
    "environment_type": "forest",
    "time_of_day": "day",
    "visual_style": "2D cartoon",
    "atmosphere": "Warm and magical",
    "aspect_ratio": "16:9",
    "layout": {
      "foreground": [
        "grass",
        "flowers"
      ],
      "midground": [
        "trees",
        "walking_path"
      ],
      "background": [
        "distant_trees",
        "sky"
      ]
    },
    "lighting": {
      "type": "soft_daylight",
      "direction": "top_left"
    },
    "color_palette": [
      "#83B96C",
      "#B9D99B",
      "#E9D9A6"
    ],
    "character_placement": [
      "center_path"
    ],
    "reference_assets": [
      "asset_forest_001"
    ]
  },
  "duration_frames": 96,
  "fps": 24,
  "motion_style": "natural"
}
```

## Expected Behavior

Return a completed output conforming to `animation.schema.json`.

## Evaluation Checks

- [ ] shot_id is shot_001, fps 24, duration_frames 96.
- [ ] Motion ranges stay within 0..96 and keyframes are sorted with valid character_cat ID.
- [ ] Walk/run key poses include standing/contact/passing or equivalent progression.
- [ ] camera_animation is a pan left_to_right within 0..96.
- [ ] Output validates against animation.schema.json and matches the primary example.

---
case_id: script-writing--missing-optional
skill: script-writing
types:
- task
- schema
- quality
- input
description: script-writing with some optional parameters omitted.
input:
  story:
    schema_version: 1.0.0
    story_id: story_min2
    title: Tiny Light
    synopsis: A firefly finds a sheltered leaf.
    acts:
    - act_id: act_001
      name: Beginning
      description: The firefly looks for shelter.
      duration_frames: 96
    - act_id: act_002
      name: Resolution
      description: It finds a leaf.
      duration_frames: 144
    ending: The firefly glows beside a leaf.
  fps: 24
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - fps
  - scenes
---

# Missing Optional Parameters — FPS Provided

## Scenario

Supplies story + fps; characters, scenes, dialogue_language and target_audience are omitted. The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "story": {
    "schema_version": "1.0.0",
    "story_id": "story_min2",
    "title": "Tiny Light",
    "synopsis": "A firefly finds a sheltered leaf.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "The firefly looks for shelter.",
        "duration_frames": 96
      },
      {
        "act_id": "act_002",
        "name": "Resolution",
        "description": "It finds a leaf.",
        "duration_frames": 144
      }
    ],
    "ending": "The firefly glows beside a leaf."
  },
  "fps": 24
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Supplies story + fps; characters, scenes, dialogue_language and target_audience are omitted.
- [ ] Total target frames = 240 (96 + 144); scene duration_frames sum to 240.
- [ ] Output validates against script.schema.json.

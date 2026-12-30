---
case_id: script-writing--minimal-input
skill: script-writing
types:
- task
- schema
- quality
- input
description: script-writing with minimal required input only.
input:
  story:
    schema_version: 1.0.0
    story_id: story_min
    title: Tiny Light
    synopsis: A firefly finds a sheltered leaf.
    acts:
    - act_id: act_001
      name: Beginning
      description: The firefly looks for shelter.
      duration_frames: 192
    ending: The firefly glows beside a leaf.
expected:
  status: completed
  schema: script.schema.json
  must_include:
  - script_id
  - title
  - fps
  - scenes
---

# Minimal Input — Story Only

## Scenario

Only the required story is supplied; fps defaults to 24 and total frames come from story acts (192). The skill must still produce a complete, schema-valid output.

## Input (reference)

```json
{
  "story": {
    "schema_version": "1.0.0",
    "story_id": "story_min",
    "title": "Tiny Light",
    "synopsis": "A firefly finds a sheltered leaf.",
    "acts": [
      {
        "act_id": "act_001",
        "name": "Beginning",
        "description": "The firefly looks for shelter.",
        "duration_frames": 192
      }
    ],
    "ending": "The firefly glows beside a leaf."
  }
}
```

## Expected Behavior

Return a completed output conforming to `script.schema.json` using sensible defaults for omitted optional inputs.

## Evaluation Checks

- [ ] Only the required story is supplied; fps defaults to 24 and total frames come from story acts (192).
- [ ] Optional characters, scenes, dialogue_language and target_audience are omitted successfully.
- [ ] Scene duration_frames sum to 192 and output validates against script.schema.json.

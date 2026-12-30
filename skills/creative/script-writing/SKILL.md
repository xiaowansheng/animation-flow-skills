---
name: script-writing
description: >
  Convert a structured story into a scene-by-scene animation script with visible
  action, timed scenes, dialogue or narration, and sound cues for storyboarding.
version: 1.0.0
category: creative
tags:
  - script
  - screenplay
  - scenes
  - dialogue
  - sound-cues
  - animation
inputs:
  - story
  - characters
  - scenes
  - duration_frames
  - fps
  - dialogue_language
  - target_audience
outputs:
  - script
dependencies:
  - story-writing
---

# Script Writing

## Purpose

Convert a story into a production-ready animation script. Each scene states its location, time of day, integer-frame duration, visible action, dialogue/narration and sound cues, ready for `storyboard-generation`.

## When to Use

- A story with acts and a target duration exists.
- The user asks for a screenplay, scene list, dialogue script or narration script.
- Story beats need to be translated into timed scenes that animation can board.
- Dialogue and sound cues must be planned before visual storyboarding.

## When Not to Use

- The input is still a raw idea — use `idea-development` then `story-writing`.
- Only story structure is needed — `story-writing` is enough.
- The task is drawing storyboard shots or planning cameras — use `storyboard-generation` / `shot-planning`.
- The task is character or scene concept art without a script.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `story` | object | Yes | Story object matching `story.schema.json` (title, synopsis, acts with `duration_frames`, ending). |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `characters` | array of objects/strings | From story | Character names/descriptions/IDs. Use existing `character_id` when provided; keep a consistent ID for each speaker. |
| `scenes` | array of objects | Derived from story | Predefined scene locations/constraints to respect. |
| `duration_frames` | integer | Sum of story act frames | Target runtime in frames. If provided, scene `duration_frames` must sum to it. |
| `fps` | integer | Story/project FPS or `24` | Frames per second recorded in the script and used for timing checks. |
| `dialogue_language` | string | `en` or user language | Language for dialogue/narration text, e.g. `en`, `zh-CN`. |
| `target_audience` | string | From idea/story | Audience affects vocabulary, sentence length and content. |

## Execution Workflow

1. **Analyze story structure.** Identify each act's purpose, turning points, goal and ending. Note mandatory story events that cannot be cut.
2. **Split into scenes.** Divide into the smallest set of scenes that expresses every story beat. Keep locations coherent:
   - 10–15 s: usually 1–3 scenes
   - 16–45 s: usually 2–5 scenes
   - 46–90 s: usually 4–8 scenes
   Do not split one continuous action unless location, time or objective changes.
3. **Assign scene identity and purpose.** Give each scene a stable `scene_id` (`scene_001`, …), `location`, `time_of_day` and optional `purpose`.
4. **Write visible action.** Use present tense and describe what the camera can see and hear. Replace internal thoughts with visible behavior, expression, gesture, props or environment changes.
5. **Write dialogue / narration.** Include only lines that add story, character or rhythm. Assign each line a valid `character_id` (or `narrator`), `text` and `type` (`dialogue`, `narration`, `voice_over`, `inner_thought`). Write in `dialogue_language`. Keep lines speakable within the scene duration (roughly 2.5 English words/second or 4–5 Chinese characters/second including pauses), converting time budget with `fps`.
6. **Add sound cues.** List ambience, music, sound effects, or deliberate silence in `sound_cues`. Sound supports action; avoid contradictory cues.
7. **Estimate scene timing in frames.** Assign a positive integer `duration_frames` per scene. Sum must equal the effective target duration in frames. Revise action/dialogue if a scene cannot fit.
8. **Check completeness and references.** Every scene has a purpose, action, dialogue array (possibly empty) and sound cues. Every character ID is known or explicitly declared. Scene IDs are unique.
9. **Emit and validate.** Produce the `script` JSON object conforming to the schema.

## Output Specification

Output object: `script`.

Schema: [script.schema.json](../../../shared/schemas/script.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `script_id` | string | Yes | Stable ID, e.g. `script_001`. |
| `title` | string | Yes | Matches story title. |
| `fps` | integer | Yes | Positive integer; matches project FPS. |
| `dialogue_language` | string | No | Language tag used for dialogue. |
| `scenes` | array | Yes | At least one scene; order is playback order. |
| `scenes[].scene_id` | string | Yes | Unique stable ID. |
| `scenes[].location` | string | Yes | Concrete place. |
| `scenes[].time_of_day` | string | Yes | e.g. Day, Dawn, Night, Golden hour. |
| `scenes[].duration_frames` | integer | Yes | Positive integer frames; totals equal target frames. |
| `scenes[].purpose` | string | No | Story function of the scene. |
| `scenes[].action` | string | Yes | Visible present-tense action. |
| `scenes[].dialogue` | array | Yes | May be empty; items: `character_id`, `text`, `type`. |
| `scenes[].sound_cues` | array | Yes | Strings; may be empty. |
| `scenes[].transition` | string | No | Suggested transition out. |

## Quality Checklist

- [ ] Scenes clearly divide the story; no missing story beat.
- [ ] Action is visual and filmable, written in present tense.
- [ ] Dialogue sounds natural, fits character voice and audience, and can be spoken in the scene time.
- [ ] Character behavior matches story/profile; IDs are consistent.
- [ ] Scene `duration_frames` are positive integers and sum to the target runtime in frames.
- [ ] Sound cues support the action and mood.
- [ ] Scene IDs and fields are ready to pass directly into `storyboard-generation`.
- [ ] Output validates against `script.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `story` is absent or lacks acts/ending needed to script. | Return failed status; list missing story fields. |
| `INVALID_INPUT` | Wrong field types, non-positive fps/frames, or malformed dialogue entries. | Return failed status with field-level details. |
| `INVALID_REFERENCE` | A dialogue entry references an unknown `character_id` that was not provided or declared. | Return failed status naming the invalid ID; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Required scenes/dialogue cannot fit the target frame budget. | Explain the conflict; propose shorter dialogue, fewer scenes or a longer runtime. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning; never hand off invalid JSON. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-script.json](examples/example-script.json)
- Starter template: [script-template.json](../../../shared/templates/script-template.json) and [script-template.md](../../../shared/templates/script-template.md)

Example invocation:

```json
{
  "story": {
    "title": "The Little Cat",
    "acts": [
      {"act_id": "act_001", "name": "Beginning", "duration_frames": 192},
      {"act_id": "act_002", "name": "Conflict", "duration_frames": 336},
      {"act_id": "act_003", "name": "Resolution", "duration_frames": 192}
    ],
    "ending": "The cat finds friendship."
  },
  "characters": [{"character_id": "character_cat", "name": "Little Cat"}],
  "duration_frames": 720,
  "fps": 24,
  "dialogue_language": "en",
  "target_audience": "Children"
}
```

Expected output highlights: `fps: 24`, three timed scenes totaling 720 frames (192 + 336 + 192), a cat's visible journey through the forest, dialogue and simple sound cues.

## References

Read these references when turning beats into visible action (visual storytelling), timing dialogue in frames (animation timing), or choosing camera-friendly staging (cinematography).

- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)
- [cinematography.md](../../../shared/references/cinematography.md)

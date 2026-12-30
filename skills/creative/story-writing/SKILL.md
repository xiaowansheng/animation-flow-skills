---
name: story-writing
description: >
  Expand an animation idea into a complete, causally structured story with acts,
  character goals, conflict escalation, turning points and an explicit ending.
version: 1.0.0
category: creative
tags:
  - story
  - narrative
  - three-act
  - creative-development
  - animation
inputs:
  - idea
  - characters
  - genre
  - duration_seconds
  - tone
  - visual_style
outputs:
  - story
dependencies:
  - idea-development
---

# Story Writing

## Purpose

Expand a validated idea into a complete short-film story. The story defines the world, protagonist goal, escalating conflict, turning points and ending, divided into acts with integer-frame durations that sum to the target runtime.

## When to Use

- An `idea-development` result exists and needs to become a full story.
- The user has a concept and wants a synopsis plus act breakdown.
- Multiple story beats must be organized into a clear beginning, conflict and resolution.
- A story needs duration budgeting before scripting.

## When Not to Use

- The idea itself is still vague or contradictory — use `idea-development` first.
- A story already exists and the task is scene/dialogue scripting — use `script-writing`.
- The task is storyboard layout or shot design.
- The user only wants a character or environment design.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `idea` | object | Yes | An idea object matching `idea.schema.json` (or equivalent fields: title, logline, theme, conflict, goal, characters, duration). A bare unresolved ID without project context is insufficient. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `genre` | string | `idea.genre` | Overrides or clarifies genre. |
| `characters` | array of objects/strings | From `idea.main_characters` | Character names or partial profiles. Preserve provided `character_id` values when present. |
| `duration_seconds` | number | `idea.duration_seconds` | Target total runtime in seconds; converted to integer frames using project FPS (default 24). |
| `tone` | string | `idea.tone` | Emotional tone of the story. |
| `visual_style` | string | `idea.visual_style` | Visual style that constrains what can be shown. |

## Execution Workflow

1. **Analyze the idea.** Confirm theme, protagonist, goal, conflict and audience tone. If core story fields are missing, return `MISSING_CONTEXT`.
2. **Establish the world.** Define the story setting in one or two concrete visual sentences that support the conflict.
3. **Set the protagonist's goal.** Make the goal observable and achievable/losable within the runtime.
4. **Build conflict.** Introduce a concrete obstacle, then escalate it with a complication or reversal. Conflict should force a choice.
5. **Design the turn and climax.** Add a midpoint turn or discovery that changes the approach, followed by a climax where the protagonist acts.
6. **Design the ending.** Resolve the goal and theme; state the final emotional and visual image in `ending`.
7. **Budget acts in frames.** Resolve project FPS from project context (default 24) and compute target frames = `round(duration_seconds × fps)`. Allocate each act a positive integer `duration_frames`. Typical short-film split: ~25–30% beginning, ~45–50% conflict, ~20–25% resolution. Adjust for very short films (≤ 15 s: setup, quick complication, payoff). The sum of act `duration_frames` must equal the target frames.
8. **Check causality and logic.** Each act must cause the next; the turn must be set up; the ending must follow from the protagonist's action, not coincidence.
9. **Emit and validate.** Output a `story` JSON object conforming to the schema and re-check the frame math (positive integers summing to target frames).

## Output Specification

Output object: `story`.

Schema: [story.schema.json](../../../shared/schemas/story.schema.json)

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `story_id` | string | Yes | Stable ID, e.g. `story_001`. |
| `title` | string | Yes | Title consistent with the idea. |
| `synopsis` | string | Yes | Compact summary of the complete story from setup to ending. |
| `acts` | array | Yes | At least one act; each has `act_id`, `name`, `description`, `duration_frames` (positive integer). |
| `ending` | string | Yes | Explicit final resolution. |
| `character_ids` | array | No | Stable IDs of characters that appear, when known. |

Rules:

- Act `duration_frames` are positive integers and their sum equals the target frames for the project FPS.
- Prefer stable `act_001`, `act_002`, … IDs (or project-provided IDs); keep them stable if the story is revised.
- Keep events filmable: actions, choices, visible consequences; avoid unfilmable interior monologue as the only conflict.
- Preserve character names and IDs already supplied by the user or upstream skills.

## Quality Checklist

- [ ] The story has a clear beginning, development/conflict and ending.
- [ ] The protagonist's goal is explicit and visible.
- [ ] Conflict drives escalation and forces a decision.
- [ ] The turning point is set up earlier and feels earned.
- [ ] Act `duration_frames` are positive integers and sum to the requested runtime in frames.
- [ ] The story suits the target audience, tone and visual style.
- [ ] The ending resolves the central conflict and theme.
- [ ] Output validates against `story.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `MISSING_CONTEXT` | `idea` is absent or lacks core fields needed for a story (theme, goal or conflict). | Return failed status; name missing fields; ask for an idea object. |
| `INVALID_INPUT` | Malformed field types, non-positive duration, or non-positive/invalid frames. | Return failed status with field details; set `recoverable: true`. |
| `CONSTRAINT_CONFLICT` | Target duration/frame budget is too short for mandatory events, or tone/audience conflicts with story requirements. | Explain the conflict, propose trimming or adjusting duration/audience. |
| `SCHEMA_ERROR` | Output fails schema validation. | Repair before returning; never hand off schema-invalid data. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-story.json](examples/example-story.json)
- Starter template: [story-template.json](../../../shared/templates/story-template.json) and [story-template.md](../../../shared/templates/story-template.md)

Example invocation:

```json
{
  "idea": {
    "title": "The Little Cat",
    "theme": "Friendship and courage",
    "duration_seconds": 30,
    "story_conflict": "The cat is lost in a forest.",
    "story_goal": "Find a new friend.",
    "main_characters": ["Little Cat"]
  },
  "tone": "Warm and playful",
  "visual_style": "2D cartoon"
}
```

Expected output highlights: three acts — Beginning (192 frames), Conflict (336 frames), Resolution (192 frames) — totaling 720 frames (30 s @ 24 fps) with a clear ending where the cat finds friendship.

## References

Read these references when structuring acts and visual beats (visual storytelling), checking motion potential (animation principles), or converting seconds to frames (animation timing).

- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)
- [animation-principles.md](../../../shared/references/animation-principles.md)
- [animation-timing.md](../../../shared/references/animation-timing.md)

---
name: idea-development
description: >
  Develop a raw animation idea into a clear, producible concept with a logline,
  theme, characters, conflict, goal, tone, style and duration fit.
version: 1.0.0
category: creative
tags:
  - idea
  - creative-development
  - concept
  - logline
  - animation
inputs:
  - user_idea
  - genre
  - target_audience
  - duration_seconds
  - visual_style
  - tone
  - constraints
outputs:
  - idea
dependencies: []
---

# Idea Development

## Purpose

Transform an initial animation idea into a clear, executable creative concept. The output gives downstream skills a stable foundation: a logline, theme, characters, conflict, story goal, audience, tone, visual style, duration, and creative direction.

## When to Use

- The user has only a simple idea, premise, character, or mood.
- The user wants to develop an animation theme or story direction.
- The user needs a creative positioning statement before writing a story.
- The user asks for multiple alternative concept directions.
- An early feasibility check is needed for a given duration or audience.

## When Not to Use

- A structured story already exists — use `story-writing`.
- The user needs a full script with scenes and dialogue — use `script-writing`.
- The task is only character, scene or shot design.
- The task is production review, export configuration or prompt-only image generation.

## Required Inputs

| Input | Type | Required | Description |
| --- | --- | --- | --- |
| `user_idea` | string | Yes | The user's original animation idea, premise, character seed or situation. Preserve the user's intent; do not silently replace the core idea. |

## Optional Inputs

| Input | Type | Default | Description |
| --- | --- | --- | --- |
| `genre` | string | Inferred | Genre or blend, e.g. adventure, comedy, fantasy, sci-fi. |
| `target_audience` | string | Inferred: general family | Intended audience, e.g. children 4–7, teens, general. |
| `duration_seconds` | number | Not fixed | Target runtime in seconds. Must be positive. |
| `visual_style` | string | Inferred | Visual medium/style, e.g. 2D cartoon, stop-motion look, painterly 3D. |
| `tone` | string | Inferred | Emotional tone, e.g. warm and playful, suspenseful, bittersweet. |
| `constraints` | array of strings | `[]` | Explicit creative, content, brand, language or technical constraints. |

## Execution Workflow

1. **Preserve the seed.** Restate `user_idea` in concrete terms: who or what is involved, where it happens, and what the user cares about.
2. **Extract the story core.** Identify protagonist/subject, goal, obstacle/conflict, setting and possible theme. If the user gave only an image or mood, propose the smallest story that gives it motion.
3. **Analyze genre and audience.** Choose genre and tone that fit `target_audience` and any explicit constraints. Keep content age-appropriate.
4. **Generate creative directions.** Internally sketch 2–3 directions. Select the strongest one for the main output. If the user asks for multiple concepts in the request or `constraints`, add 2–3 compact alternatives (title, logline, theme) that are genuinely different, not cosmetic rewrites.
5. **Define the story core.** Write a one-sentence logline (`protagonist + goal + obstacle + stakes`), `story_conflict`, `story_goal`, `theme` and `creative_direction`.
6. **Check duration feasibility.**
   - ≤ 15 s: one protagonist, one clear goal, one obstacle, one simple turn.
   - 16–45 s: setup, complication and resolution possible; avoid crowded ensembles.
   - 46–90 s: two or three story beats with a clear midpoint.
   - > 90 s: multiple acts are possible; still keep one core conflict.
   If the requested idea cannot fit the duration, simplify the concept or raise `CONSTRAINT_CONFLICT`.
7. **Resolve constraints.** Check for contradictions (e.g. toddler audience with horror tone, 10 seconds for a five-character origin story). Never ignore an explicit constraint.
8. **Emit and validate.** Produce the `idea` JSON object, verify required fields and schema compliance before returning.

## Output Specification

Output object: `idea`.

Schema: [idea.schema.json](../../../shared/schemas/idea.schema.json)

Produce one JSON object representing the primary concept:

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `idea_id` | string | Yes | Stable ID, e.g. `idea_001`. Reuse across the project if one already exists. |
| `title` | string | Yes | Short working title. |
| `logline` | string | Yes | One sentence with protagonist, goal, obstacle and stakes. |
| `theme` | string | Yes | Core idea or emotional takeaway. |
| `genre` | string | Yes | Genre or genre blend. |
| `target_audience` | string | Yes | Intended viewers. |
| `tone` | string | Yes | Emotional quality. |
| `visual_style` | string | Yes | Model-independent visual style. |
| `duration_seconds` | number | Yes | Target runtime in seconds, > 0. |
| `main_characters` | array | Yes | At least one character name or descriptor. |
| `story_conflict` | string | Yes | What blocks the goal. |
| `story_goal` | string | Yes | What the protagonist wants. |
| `creative_direction` | string | Yes | How the idea should feel and be staged visually. |
| `alternatives` | array | No | Optional concept summaries when multiple directions are requested. |

Keep all descriptions model-independent: describe images, motion and feeling, not specific model settings or proprietary syntax.

## Quality Checklist

- [ ] The core theme is explicit and understandable in one sentence.
- [ ] The protagonist, goal and conflict form a causal story seed.
- [ ] The concept suits the target audience and tone.
- [ ] The scope can realistically be told within `duration_seconds`.
- [ ] The idea has strong visual and physical animation potential (action, expression, movement, transformation).
- [ ] The original `user_idea` is still recognizable; no unrequested theme or character replacement.
- [ ] All explicit constraints are honored or a conflict error is returned.
- [ ] Output validates against `idea.schema.json`.

## Error Handling

| Error code | Condition | Response |
| --- | --- | --- |
| `INVALID_INPUT` | `user_idea` is missing, empty, or not a usable idea; `duration_seconds` is not positive. | Return failed status; ask for a concrete idea or valid duration. |
| `CONSTRAINT_CONFLICT` | Explicit constraints contradict each other or the requested duration/scope. | Explain the conflicting constraints, propose a feasible adjustment, set `recoverable: true`. |
| `SCHEMA_ERROR` | The draft output fails JSON Schema validation. | Fix missing/invalid fields before returning; never hand off invalid JSON. |

Use the unified error shape from [error.schema.json](../../../shared/schemas/error.schema.json).

## Examples

- Complete example output: [example-idea.json](examples/example-idea.json)
- Starter template: [idea-template.json](../../../shared/templates/idea-template.json)

Example invocation:

```json
{
  "user_idea": "A little cat searches for a friend in a forest.",
  "target_audience": "Children",
  "duration_seconds": 30,
  "tone": "Warm and playful",
  "visual_style": "2D cartoon"
}
```

Expected output highlights: a 30-second, warm 2D adventure titled "The Little Cat" with a clear friendship theme, a lost-in-the-forest conflict, and a goal to find a new friend.

## References

Read these references when shaping the logline and conflict (visual storytelling), checking animation potential (animation principles), or choosing mood and palette (color theory).

- [visual-storytelling.md](../../../shared/references/visual-storytelling.md)
- [animation-principles.md](../../../shared/references/animation-principles.md)
- [color-theory.md](../../../shared/references/color-theory.md)

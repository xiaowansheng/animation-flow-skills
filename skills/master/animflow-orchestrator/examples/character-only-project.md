# Character-Only Project Example

## User Request

> Design an animation character: a small orange cat with a white chest and a red scarf for a 2D children's short.

## Master Analysis

- Deliverable: one reusable character design profile.
- No story/script/storyboard/video requested; no existing character profile.
- Minimal skill selection: `character-design` only. Do **not** run `idea-development`,
  `story-writing`, `script-writing`, `scene-design` or any production skill.
- Optional follow-up: `character-consistency` only if the user later provides a target shot or
  asks for identity constraints; `image-generation` only if an image is requested.
- Approval: P1 (character and visual style).

## Production Plan

```json
{
  "schema_version": "1.0.0",
  "plan_id": "plan_character_001",
  "project_id": "project_character_001",
  "objective": "Design a reusable 2D cartoon character profile for Little Cat.",
  "tasks": [
    {
      "task_id": "task_001",
      "skill": "character-design",
      "purpose": "Create the Little Cat character profile with silhouette, palette, views and expressions.",
      "inputs": {
        "character_description": "A small orange cat with a white chest and a small red scarf.",
        "personality": ["Curious", "Friendly", "Brave"],
        "visual_style": "2D cartoon",
        "species": "Cat",
        "costume_preferences": ["small red scarf"]
      },
      "outputs": ["character_profile"],
      "dependencies": [],
      "approval_required": true,
      "approval_level": "P1",
      "parallel_group": "character"
    }
  ],
  "parallel_groups": [["task_001"]],
  "approval_gates": [
    {"gate": "P1", "skills": ["character-design"], "required": true}
  ]
}
```

## Expected Output

- Output artifact: `character_profile` (`character_cat` / Little Cat) validated against
  `character.schema.json`.
- Quality report checks: appearance completeness, silhouette identity, palette consistency,
  style compliance, animation suitability.
- Production report: `status: completed` once P1 is approved; otherwise `needs_review` with P1
  in `remaining_items`.
- Skipped skills are intentionally omitted from the plan and reported as not required.

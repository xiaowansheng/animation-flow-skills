---
name: animation-flow-skills
description: >
  Use when an AI agent needs to plan, produce, coordinate, review, revise or export an
  animation project with the AnimFlow skill library, including story, script, storyboard,
  character, scene, image generation, animation planning, video generation or video review.
license: MIT
metadata:
  version: "1.0.0"
  category: master
  entry_skill: animflow-orchestrator
---

# AnimFlow Skills

Standard installable entry point for the AnimFlow animation production skill library. This root
skill is a router and progressive-disclosure index: it delegates work to the bundled Master Skill
and 12 specialized skills rather than duplicating their craft instructions.

## Quick Start

1. For any multi-step, vague or end-to-end animation request, read
   [skills/master/animflow-orchestrator/SKILL.md](skills/master/animflow-orchestrator/SKILL.md)
   first and follow its Master workflow.
2. Discover available skills, inputs, outputs, dependencies, approval flags and schema bindings in
   [shared/skill-registry.json](shared/skill-registry.json).
3. For a single well-specified task whose inputs are ready, read the matching specialized
   `SKILL.md` directly from the table below.
4. Validate every structured output against the schema listed in the registry and
   [shared/schemas/](shared/schemas/). Respect the Master's P0–P3 approval gates and quality
   reports.

## Skills

| Skill | Role | Entry point |
| --- | --- | --- |
| `animflow-orchestrator` | Master Skill — plan, select skills, manage dependencies/approvals, validate, revise, deliver | [SKILL.md](skills/master/animflow-orchestrator/SKILL.md) |
| `idea-development` | Creative concept development | [SKILL.md](skills/creative/idea-development/SKILL.md) |
| `story-writing` | Story structure with frame durations | [SKILL.md](skills/creative/story-writing/SKILL.md) |
| `script-writing` | Scene script with fps and frame durations | [SKILL.md](skills/creative/script-writing/SKILL.md) |
| `storyboard-generation` | Structured storyboard shots | [SKILL.md](skills/storyboard/storyboard-generation/SKILL.md) |
| `shot-planning` | Camera, composition and continuity plan | [SKILL.md](skills/storyboard/shot-planning/SKILL.md) |
| `character-design` | Reusable character profile | [SKILL.md](skills/character/character-design/SKILL.md) |
| `character-consistency` | Identity constraints and consistency checks | [SKILL.md](skills/character/character-consistency/SKILL.md) |
| `scene-design` | Environment layout and lighting design | [SKILL.md](skills/scene/scene-design/SKILL.md) |
| `image-generation` | Nine-component image generation brief and acceptance | [SKILL.md](skills/production/image-generation/SKILL.md) |
| `animation-planning` | Frame-accurate motion, keyframes and camera timing | [SKILL.md](skills/animation/animation-planning/SKILL.md) |
| `video-generation` | Video generation brief and acceptance | [SKILL.md](skills/production/video-generation/SKILL.md) |
| `video-review-and-export` | Video quality review and export configuration | [SKILL.md](skills/production/video-review-and-export/SKILL.md) |

## Bundled Resources

- [shared/skill-registry.json](shared/skill-registry.json) — discovery index for all 13 skills, including dependencies, approvals and output schemas.
- [shared/schemas/](shared/schemas/) — JSON Schema Draft 2020-12 contracts for all structured inputs/outputs.
- [shared/templates/](shared/templates/) — starter JSON and Markdown templates.
- [shared/references/](shared/references/) — shared craft references.
- [shared/examples/little-cat-animation/](shared/examples/little-cat-animation/) — complete 30-second integration example.
- [SKILL_INDEX.md](SKILL_INDEX.md) — full skill index with inputs, outputs, schemas and tests.
- [docs/design.md](docs/design.md) — architecture specification.

## Usage Rules

- Use the minimum necessary skills; reuse existing project outputs and assets instead of rerunning
  upstream skills.
- Keep stable IDs and integer-frame timing (`fps`, `duration_frames`) consistent across skills.
- Pass structured JSON outputs between skills; do not rely on another skill's chat history.
- Human approval gates P0–P3 are never fabricated; record `approved`, `pending`, `skipped` or
  `rejected`.
- Use model-independent prompts and generation briefs; include the nine prompt components for
  image/video tasks.
- When a skill fails, preserve successful upstream artifacts, record the unified error and do not
  fabricate success.
- Revisions re-execute only affected downstream skills.

## References

Read the Master references before orchestrating complex or revised work:

- [skill-registry.md](skills/master/animflow-orchestrator/references/skill-registry.md)
- [orchestration-rules.md](skills/master/animflow-orchestrator/references/orchestration-rules.md)
- [production-pipeline.md](skills/master/animflow-orchestrator/references/production-pipeline.md)
- [quality-gates.md](skills/master/animflow-orchestrator/references/quality-gates.md)
- [revision-rules.md](skills/master/animflow-orchestrator/references/revision-rules.md)

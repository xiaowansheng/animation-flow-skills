# Skill Index

AnimFlow Skills v1.0: **1 Master Skill + 12 Specialized Skills + 1 Skill Registry**.

**Standard installable root entry:** [SKILL.md](SKILL.md) (`animation-flow-skills`) — standard
frontmatter router pointing to the Master Skill, registry and all specialized skills below.
Validate with `python3 scripts/validate_skill.py .`; install with the standard CLI
`npx skills add <owner/repo> --skill animation-flow-skills` or offline with `scripts/install.sh`.

- Master discovery entry: [shared/skill-registry.json](shared/skill-registry.json)
- All skills: Markdown + YAML frontmatter, standard 11 sections, `dependencies` metadata
- All outputs: JSON validated against `shared/schemas/` (Draft 2020-12)

## Dependency Map

```text
Master:     animflow-orchestrator (plan → select → execute → validate → revise → deliver)
Creative:   idea-development → story-writing → script-writing
Storyboard: storyboard-generation → shot-planning
Character:  character-design → character-consistency
Scene:      scene-design
Production: image-generation, animation-planning, video-generation → video-review-and-export
```

Typical full flow:

```text
User Request
→ animflow-orchestrator (production plan)
→ idea-development → story-writing → script-writing
→ storyboard-generation → shot-planning
→ character-design → character-consistency + scene-design
→ image-generation
→ animation-planning → video-generation → video-review-and-export
→ animflow-orchestrator (production report)
```

Dependencies are typical upstream relationships; the Master applies the minimum-necessary-skills
principle and reuses existing project outputs instead of rerunning completed skills.

## Master Skill

| Skill | Purpose | Inputs | Outputs | Schemas | References | Templates | Examples | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [animflow-orchestrator](skills/master/animflow-orchestrator/SKILL.md) | Production Director: understand request, plan tasks, select skills from registry, manage dependencies/parallel groups/approvals, validate quality, plan revisions, deliver report | `user_request` (req), `project_context`, `existing_assets`, `approval_policy` | `production_plan`, `production_report` | [production-plan.schema.json](shared/schemas/production-plan.schema.json), [production-report.schema.json](shared/schemas/production-report.schema.json) | [skill-registry.md](skills/master/animflow-orchestrator/references/skill-registry.md), [orchestration-rules.md](skills/master/animflow-orchestrator/references/orchestration-rules.md), [production-pipeline.md](skills/master/animflow-orchestrator/references/production-pipeline.md), [quality-gates.md](skills/master/animflow-orchestrator/references/quality-gates.md), [revision-rules.md](skills/master/animflow-orchestrator/references/revision-rules.md) | [production-plan.json](skills/master/animflow-orchestrator/templates/production-plan.json), [production-report.json](skills/master/animflow-orchestrator/templates/production-report.json) | [full-animation-project.md](skills/master/animflow-orchestrator/examples/full-animation-project.md), [character-only-project.md](skills/master/animflow-orchestrator/examples/character-only-project.md), [storyboard-only-project.md](skills/master/animflow-orchestrator/examples/storyboard-only-project.md) | [10 Master scenarios](tests/skills/animflow-orchestrator/) |

## Specialized Skills

### Creative

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [idea-development](skills/creative/idea-development/SKILL.md) | Turn a raw idea into a clear, producible concept | `user_idea` | `genre`, `target_audience`, `duration_seconds`, `visual_style`, `tone`, `constraints` | `idea` | [idea.schema.json](shared/schemas/idea.schema.json) | [example-idea.json](skills/creative/idea-development/examples/example-idea.json) | [tests](tests/skills/idea-development/) |
| [story-writing](skills/creative/story-writing/SKILL.md) | Expand the idea into a frame-budgeted story with acts | `idea` | `characters`, `genre`, `duration_seconds`, `tone`, `visual_style` | `story` | [story.schema.json](shared/schemas/story.schema.json) | [example-story.json](skills/creative/story-writing/examples/example-story.json) | [tests](tests/skills/story-writing/) |
| [script-writing](skills/creative/script-writing/SKILL.md) | Convert the story into a scene-by-scene script with fps and frame durations | `story` | `characters`, `scenes`, `duration_frames`, `fps`, `dialogue_language`, `target_audience` | `script` | [script.schema.json](shared/schemas/script.schema.json) | [example-script.json](skills/creative/script-writing/examples/example-script.json) | [tests](tests/skills/script-writing/) |

### Storyboard

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [storyboard-generation](skills/storyboard/storyboard-generation/SKILL.md) | Convert script scenes into a structured shot sequence | `script` | `visual_style`, `characters`, `scenes`, `aspect_ratio`, `fps` | `storyboard` | [storyboard.schema.json](shared/schemas/storyboard.schema.json) | [example-storyboard.json](skills/storyboard/storyboard-generation/examples/example-storyboard.json) | [tests](tests/skills/storyboard-generation/) |
| [shot-planning](skills/storyboard/shot-planning/SKILL.md) | Plan camera, composition, continuity and generation description | `storyboard`, `shot_description` | `visual_style`, `camera_preferences`, `duration_frames` | `shot_plan` | [shot.schema.json](shared/schemas/shot.schema.json) | [example-shot-plan.json](skills/storyboard/shot-planning/examples/example-shot-plan.json) | [tests](tests/skills/shot-planning/) |

### Character

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [character-design](skills/character/character-design/SKILL.md) | Design an animation character profile with reusable identity anchors | `character_description` | `personality`, `story_context`, `visual_style`, `species`, `costume_preferences`, `reference_images` | `character_profile` | [character.schema.json](shared/schemas/character.schema.json) | [example-character-cat.json](skills/character/character-design/examples/example-character-cat.json) | [tests](tests/skills/character-design/) |
| [character-consistency](skills/character/character-consistency/SKILL.md) | Extract identity anchors and consistency constraints for a target shot | `character_profile`, `target_shot` | `reference_images`, `target_pose`, `target_expression`, `target_costume` | `consistency_constraints` | [character-consistency.schema.json](shared/schemas/character-consistency.schema.json) | [example-consistency-cat.json](skills/character/character-consistency/examples/example-consistency-cat.json) | [tests](tests/skills/character-consistency/) |

### Scene

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [scene-design](skills/scene/scene-design/SKILL.md) | Design environment layout, atmosphere, lighting and character space | `scene_description` | `story_context`, `visual_style`, `time_of_day`, `environment_type`, `character_requirements`, `aspect_ratio` | `scene_profile` | [scene.schema.json](shared/schemas/scene.schema.json) | [example-scene-forest.json](skills/scene/scene-design/examples/example-scene-forest.json) | [tests](tests/skills/scene-design/) |

### Animation

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [animation-planning](skills/animation/animation-planning/SKILL.md) | Plan pose or property-track keyframes, motion and camera timing | `storyboard`, `shot_plan` | `character_profiles`, `scene_design`, `duration_frames`, `fps`, `motion_style` | `animation_plan` | [animation.schema.json](shared/schemas/animation.schema.json) | [example-animation-plan.json](skills/animation/animation-planning/examples/example-animation-plan.json) | [tests](tests/skills/animation-planning/) |

### Production

| Skill | Purpose | Required Inputs | Optional Inputs | Primary Output | Schema | Example | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [image-generation](skills/production/image-generation/SKILL.md) | Build a nine-component image generation brief and accept the result | `image_purpose`, `visual_description` | `visual_style`, `reference_images`, `character_constraints`, `scene_constraints`, `aspect_ratio`, `quality_requirements`, `result_metadata` | `image_generation` | [image-generation.schema.json](shared/schemas/image-generation.schema.json) | [example-image-generation-cat.json](skills/production/image-generation/examples/example-image-generation-cat.json) | [tests](tests/skills/image-generation/) |
| [video-generation](skills/production/video-generation/SKILL.md) | Build a video generation task from shot and animation plans and accept the result | `shot_plan`, `animation_plan` | `character_references`, `scene_references`, `start_frame`, `end_frame`, `duration_frames`, `fps`, `aspect_ratio`, `backend_capabilities` | `video_generation` | [video-generation.schema.json](shared/schemas/video-generation.schema.json) | [example-video-generation-shot-001.json](skills/production/video-generation/examples/example-video-generation-shot-001.json) | [tests](tests/skills/video-generation/) |
| [video-review-and-export](skills/production/video-review-and-export/SKILL.md) | Review generated video assets and define export settings | `video_assets` | `storyboard`, `character_profiles`, `animation_plan`, `target_resolution`, `target_fps`, `export_format`, `project_context` | `review_report` | [review.schema.json](shared/schemas/review.schema.json) | [example-review.json](skills/production/video-review-and-export/examples/example-review.json) | [tests](tests/skills/video-review-and-export/) |

## Shared Protocol Schemas

| Schema | Use |
| --- | --- |
| [project.schema.json](shared/schemas/project.schema.json) | Project manifest: schema_version, fps, duration_frames, aspect_ratio, assets/characters/scenes/shots |
| [asset.schema.json](shared/schemas/asset.schema.json) | Versioned asset record with source_skill and source_task_id provenance |
| [task.schema.json](shared/schemas/task.schema.json) | Generic task envelope and status values |
| [error.schema.json](shared/schemas/error.schema.json) | Unified error output with code, details and recoverability |
| [quality-report.schema.json](shared/schemas/quality-report.schema.json) | Unified quality report (review_id, skill_name, status, checks, issues, recommendations) |
| [production-plan.schema.json](shared/schemas/production-plan.schema.json) | Master production plan: tasks, dependencies, parallel groups, approval gates |
| [production-report.schema.json](shared/schemas/production-report.schema.json) | Master production report: task results, quality summary, approvals, remaining items |
| [skill-registry.schema.json](shared/schemas/skill-registry.schema.json) | Skill Registry structure and schema bindings |

## Registry

`shared/skill-registry.json` registers all 13 skills with:
`name`, `version`, `category`, `description`, `path`, `inputs`, `outputs`, `dependencies`, `tags`,
`approval`, `output_schemas`.

Registry invariants tested automatically: unique names, valid SKILL.md paths, dependencies exist
and are acyclic, output schema paths exist, and registry metadata stays in sync with each
`SKILL.md` frontmatter.

## Test Coverage

- **Specialized skills:** 84 Markdown cases (7 per skill) + `expected-output.json` per skill.
- **Master Skill:** 10 scenario cases under `tests/skills/animflow-orchestrator/` + expected plan.
- **Integration scenarios (3):** full Little Cat pipeline, character-only project, storyboard-only project (fixtures in `tests/integration/`).
- **Metadata/Registry/Schema tests:** frontmatter, sections, links, registry, Draft 2020-12 schemas, templates and reference docs.

See [tests/README.md](tests/README.md) for formats and evaluation mapping.

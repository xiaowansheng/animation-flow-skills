# Changelog

All notable changes to AnimFlow Skills are recorded here. Format follows Keep a Changelog and Semantic Versioning.

## [1.0.0] - 2026-12-30

### Added

- **Standard installable root Skill** `SKILL.md` (`animation-flow-skills`, matching the repository directory name) with standard Agent Skills frontmatter (`name`, `description`, `license`, `metadata`) that routes to the Master Skill, registry and all 12 specialized skills; discoverable and installable with the ecosystem CLI `npx skills add <repo> --skill animation-flow-skills`; includes `scripts/validate_skill.py`, `scripts/install.sh` (offline agents/claude/opencode targets, user/project scope, symlink/copy/uninstall) and tests in `tests/metadata/test_root_skill.py`.
- **Master Skill** `animflow-orchestrator` at `skills/master/animflow-orchestrator/`:
  - `SKILL.md` with Understand → Analyze → Plan → Select → Execute → Validate → Revise → Deliver workflow, minimum-necessary-skills selection, P0–P3 human approvals, parallel rules, failure handling, incremental revision and delivery reporting.
  - References: `skill-registry.md`, `orchestration-rules.md`, `production-pipeline.md`, `quality-gates.md`, `revision-rules.md`.
  - Templates: `production-plan.json`, `production-report.json`.
  - Examples: `full-animation-project.md`, `character-only-project.md`, `storyboard-only-project.md`.
- **Skill Registry** `shared/skill-registry.json` + `shared/schemas/skill-registry.schema.json` indexing all 13 skills (1 Master + 12 specialized) with paths, inputs, outputs, dependencies, tags, approval flags and output schema bindings.
- **12 specialized skills** with standard metadata (`dependencies` added) and 11 standard sections:
  - Creative: `idea-development`, `story-writing`, `script-writing`
  - Storyboard: `storyboard-generation`, `shot-planning`
  - Character: `character-design`, `character-consistency`
  - Scene: `scene-design`
  - Animation: `animation-planning`
  - Production: `image-generation`, `video-generation`, `video-review-and-export`
- **Unified data protocol (v1.0)** with 20 JSON Schema Draft 2020-12 files:
  - integer-frame timing (`duration_frames` / `fps`) for story acts, script scenes, storyboard shots, animation, video and review
  - `schema_version` defined across schemas and present in examples
  - core protocol schemas for project (including `aspect_ratio`), asset (including `source_task_id`), character, scene, shot, animation (pose and property/value tracks), image generation, video generation, review, task, error
  - unified `quality-report.schema.json`
  - Master `production-plan.schema.json`, `production-report.schema.json`, `skill-registry.schema.json`
- **Prompt standard (9 components)** for image/video prompts: subject, action, environment, composition, camera, lighting, style, constraints, references — included in examples as `prompt_components`.
- **Templates:** shared Markdown/JSON templates (15 JSON + 4 Markdown, including `quality-report-template.json`) plus Master plan/report templates.
- **References:** 8 shared craft references plus 5 Master references.
- **Examples:** schema-valid independent example per specialized skill, 3 Master examples, protocol examples for all core schemas, and a complete 30-second (720 frames @ 24 fps) Little Cat project with `master/production-plan.json` and `master/production-report.json`.
- **Tests:**
  - 84 specialized skill cases (7 per skill: standard, variations, constraint/error, minimal input, missing optional parameters, incomplete input) with expected outputs
  - 10 Master scenario cases (story-only, character-only, storyboard-only, full animation, existing-project continuation, character revision, skill failure, approval skip, style change, video-review-only)
  - 3 integration scenarios (full Little Cat pipeline, character-only project, storyboard-only project)
  - Metadata, Registry, Schema positive/negative, template and reference checks
- Project documentation: `README.md`, `SKILL_INDEX.md`, `CONTRIBUTING.md`, `LICENSE`.

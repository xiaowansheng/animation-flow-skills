# AnimFlow Skills

**AI Animation Production Skills Framework — 1 Master Skill, 12 Specialized Skills, Skill Registry, shared JSON Schemas, examples and tests.**

AnimFlow Skills is a model-independent and tool-independent skill system for AI agents that plan and supervise animated short-film production, from the first idea through story, script, storyboard, shot planning, character and scene design, visual generation, animation planning, video generation, and final review/export.

The architecture follows `docs/design.md` v1.0:

- **1 Master Skill** — `animflow-orchestrator` acts as Animation Production Director.
- **12 Specialized Skills** — craft and production modules grouped by category.
- **Skill Registry** — `shared/skill-registry.json` is the single discovery index for skill paths, inputs, outputs, dependencies, approval flags and schemas.
- **Shared Protocol** — JSON Schemas, templates, references, examples and tests.

## Architecture

```text
User Request
   │
   ▼
animflow-orchestrator (Master Skill)
   │  Understand → Analyze → Plan → Select → Execute → Validate → Revise → Deliver
   │  (minimum necessary skills, dependency DAG, parallel groups, P0–P3 approvals)
   ├─ Creative   : idea-development → story-writing → script-writing
   ├─ Storyboard : storyboard-generation → shot-planning
   ├─ Character  : character-design → character-consistency
   ├─ Scene      : scene-design
   ├─ Production : image-generation, animation-planning, video-generation → video-review-and-export
   └─ Shared     : skill-registry.json, schemas/, templates/, references/, examples/
```

The Master Skill does not replace specialized skills or duplicate their craft knowledge. It understands goals, selects the minimum necessary skills, plans task dependencies, passes structured context, enforces quality gates and human approvals, handles failures and computes incremental revision scope.

## Scope

**In scope**

- 1 Master Skill (`animflow-orchestrator`) with references, templates and examples
- 12 specialized skills with standard metadata, dependencies, examples and test cases
- Skill Registry with validated paths, dependencies and schema bindings
- Unified data protocol (JSON Schema Draft 2020-12, integer frames, asset references, quality reports)
- Prompt standard (9 structured components) and generation task specifications
- Master scenarios (10+) and multi-skill integration tests (3 scenarios)
- Complete 30-second Little Cat example project

**Out of scope**

Runtime services, autonomous scheduling services, web/desktop workbenches, visual workflow editors, timeline/scene editors, model inference services, concrete Blender/ComfyUI connectors, cloud rendering, asset hosting or user management.

## Repository Structure

```text
animation-flow-skills/
├── SKILL.md                         # Standard installable root entry (name matches directory)
├── README.md
├── SKILL_INDEX.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── docs/
│   └── design.md
├── scripts/
│   ├── validate_skill.py            # Agent Skills spec validation for root skill
│   └── install.sh                   # standard skill installer (symlink/copy, user/project scope)
├── skills/
│   ├── master/
│   │   └── animflow-orchestrator/
│   │       ├── SKILL.md
│   │       ├── references/          # skill-registry, orchestration-rules, production-pipeline, quality-gates, revision-rules
│   │       ├── templates/           # production-plan.json, production-report.json
│   │       └── examples/            # full-animation-project, character-only-project, storyboard-only-project
│   ├── creative/
│   │   ├── idea-development/
│   │   ├── story-writing/
│   │   └── script-writing/
│   ├── storyboard/
│   │   ├── storyboard-generation/
│   │   └── shot-planning/
│   ├── character/
│   │   ├── character-design/
│   │   └── character-consistency/
│   ├── scene/
│   │   └── scene-design/
│   ├── animation/
│   │   └── animation-planning/
│   └── production/
│       ├── image-generation/
│       ├── video-generation/
│       └── video-review-and-export/
├── shared/
│   ├── skill-registry.json          # 13 skills: 1 master + 12 specialized
│   ├── schemas/                     # 20 Draft 2020-12 JSON Schemas
│   ├── templates/                   # Markdown + JSON starter templates
│   ├── references/                  # 8 cross-skill craft references
│   └── examples/
│       ├── protocol/                # asset, task, error, core character/scene/shot/animation, quality report
│       └── little-cat-animation/    # complete 30 s example with master plan/report
└── tests/
    ├── metadata/                    # metadata + registry tests
    ├── schemas/                     # schema positive/negative, template, reference tests
    ├── skills/                      # 84 specialized cases + 10 Master scenarios
    └── integration/                 # 3 integration scenarios + fixtures
```

## The 13 Skills

### Master

| Skill | Purpose |
| --- | --- |
| [animflow-orchestrator](skills/master/animflow-orchestrator/SKILL.md) | Understand requests, plan tasks, select skills from the registry, manage dependencies/parallel work/approvals, validate quality, plan revisions, deliver production report |

### Specialized (12)

| # | Pack | Skill | Purpose |
| --- | --- | --- | --- |
| 01 | Creative | [idea-development](skills/creative/idea-development/SKILL.md) | Turn an initial idea into a producible animation concept |
| 02 | Creative | [story-writing](skills/creative/story-writing/SKILL.md) | Expand an idea into a complete act-structured story with frame durations |
| 03 | Creative | [script-writing](skills/creative/script-writing/SKILL.md) | Convert the story into a scene-by-scene script with fps and frame durations |
| 04 | Storyboard | [storyboard-generation](skills/storyboard/storyboard-generation/SKILL.md) | Convert the script into a structured shot sequence |
| 05 | Storyboard | [shot-planning](skills/storyboard/shot-planning/SKILL.md) | Plan camera, composition, continuity and generation description for a shot |
| 06 | Character | [character-design](skills/character/character-design/SKILL.md) | Design reusable character profiles, identity constraints and references |
| 07 | Character | [character-consistency](skills/character/character-consistency/SKILL.md) | Derive identity constraints and consistency checks for a target shot |
| 08 | Scene | [scene-design](skills/scene/scene-design/SKILL.md) | Design environments, layout, lighting and character space |
| 09 | Visual Production | [image-generation](skills/production/image-generation/SKILL.md) | Define nine-component image generation briefs and accept results |
| 10 | Animation | [animation-planning](skills/animation/animation-planning/SKILL.md) | Plan pose or property-track keyframes, motion and camera timing |
| 11 | Video Production | [video-generation](skills/production/video-generation/SKILL.md) | Build video generation tasks from shot/animation plans and accept results |
| 12 | Quality/Export | [video-review-and-export](skills/production/video-review-and-export/SKILL.md) | Review video assets and define export settings |

See [SKILL_INDEX.md](SKILL_INDEX.md) for inputs, outputs, schemas, dependencies, examples and test links.

## Standard Installation

This repository root is a standard Agent Skills skill directory containing
[`SKILL.md`](SKILL.md):

- `name: animation-flow-skills` matches the repository directory name (required by the spec)
- standard frontmatter fields only: `name`, `description`, `license`, `metadata`
- all bundled links (`skills/...`, `shared/...`) stay inside the skill root

### Standard CLI install (`npx skills add`)

The ecosystem-standard installer ([skills.sh CLI](https://github.com/vercel-labs/skills), Node.js >= 22.20) discovers the root `SKILL.md` as the `animation-flow-skills` skill:

```bash
# Install from GitHub (replace owner/repo with your repository)
npx skills add owner/animation-flow-skills --skill animation-flow-skills -a opencode
npx skills add owner/animation-flow-skills --skill animation-flow-skills -a claude-code

# Global / user-wide
npx skills add owner/animation-flow-skills --skill animation-flow-skills -g -a opencode

# Install from this local checkout (project scope)
npx skills add . --skill animation-flow-skills --agent opencode

# Preview discovery without installing
npx skills add . --list
```

`npx skills add` copies the root skill directory (with bundled `skills/`, `shared/`, `scripts/`, docs and tests) into `.agents/skills/animation-flow-skills` and links it into the selected agent directory. Because the root `SKILL.md` is shallower than nested skill files, the CLI exposes one installable umbrella skill `animation-flow-skills` (not 13 separate top-level skills); its bundled Master Skill routes to the 12 specialized skills.

### Validate

```bash
python3 scripts/validate_skill.py .
# OK: animation-flow-skills (...) — standard Agent Skill
```

### Offline installer (no network / no Node)

The bundled installer also validates first, then links the **whole repository** as
`<skills-dir>/animation-flow-skills` (or copies it without `.git`/caches with `--copy`).

```bash
# Default: user scope ~/.agents/skills/animation-flow-skills (symlink)
./scripts/install.sh

# User scope for specific clients
./scripts/install.sh --target claude      # ~/.claude/skills/animation-flow-skills
./scripts/install.sh --target opencode    # ~/.config/opencode/skills/animation-flow-skills
./scripts/install.sh --target all         # agents + claude + opencode

# Project scope (current working directory)
./scripts/install.sh --project --target opencode   # ./.opencode/skills/animation-flow-skills
./scripts/install.sh --project --target claude     # ./.claude/skills/animation-flow-skills

# Options
./scripts/install.sh --target claude --copy        # copy instead of symlink
./scripts/install.sh --target claude --dry-run     # show action only
./scripts/install.sh --target claude --force       # replace an existing target
./scripts/install.sh --target claude --uninstall   # remove installed skill
```

Manual equivalent:

```bash
ln -s "$(pwd)" ~/.agents/skills/animation-flow-skills
ln -s "$(pwd)" ~/.claude/skills/animation-flow-skills
ln -s "$(pwd)" ~/.config/opencode/skills/animation-flow-skills
```

Important: keep the installed folder name equal to the frontmatter name
`animation-flow-skills`; do not copy only the root `SKILL.md` because the umbrella skill references
bundled files by relative path. For individual specialized skills, copy/preserve the repository
structure or package the shared files with the skill.

## Quick Start

1. Start with the Master Skill `skills/master/animflow-orchestrator/SKILL.md` for multi-step or vague requests.
2. The Master consults `shared/skill-registry.json` and selects the minimum necessary specialized skills.
3. For a single specialized task with inputs ready, load that skill's `SKILL.md` directly.
4. Produce JSON outputs described by the schema bindings in the registry and validate with `shared/schemas/`.
5. Collect quality reports (`quality-report.schema.json`), respect P0–P3 approvals and record results in `production-report.schema.json`.

Example full chain for a 30-second film:

```text
animflow-orchestrator
  → idea-development → story-writing → script-writing
  → storyboard-generation → shot-planning
  → character-design → character-consistency + scene-design
  → image-generation
  → animation-planning → video-generation → video-review-and-export
  → production-report
```

Supported partial flows include story-only, character-only, storyboard-only with an existing script, existing-project continuation, character revision (incremental re-execution), style change, skill-failure handling, approval skip and video-review-only.

## Unified Data Protocol

- **Format:** JSON validated against Draft 2020-12 JSON Schemas in `shared/schemas/`.
- **Schema version:** every schema defines `schema_version`; examples carry `"schema_version": "1.0.0"`.
- **Time:** all production timing (story acts, script scenes, storyboard shots, animation keyframes, video, review) uses positive integer `fps` / `duration_frames`; seconds appear only in early creative fields such as idea `duration_seconds` and are converted with `round(seconds × fps)`.
- **Stable IDs:** `project_id`, `idea_id`, `story_id`, `script_id`, `storyboard_id`, `shot_id`, `character_id`, `scene_id`, `asset_id`, `task_id`.
- **Provenance:** assets include `source_skill` and `source_task_id`.
- **Extension:** schemas allow metadata/custom extension properties.
- **Prompt standard:** image/video generation prompts include nine components — subject, action, environment, composition, camera, lighting, style, constraints, references.
- **Quality report:** unified `quality-report.schema.json`; severities `low` / `medium` / `high` / `critical`.

Core schemas include `project`, `asset`, `task`, `error`, all 12 specialized outputs, `quality-report`, `production-plan`, `production-report` and `skill-registry`.

## Approval Gates (Master Skill)

| Gate | Scope | Typical skills |
| --- | --- | --- |
| P0 | Idea, story, script | `story-writing`, `script-writing` |
| P1 | Character and visual style | `character-design`, `scene-design` |
| P2 | Storyboard and shots | `storyboard-generation`, `shot-planning` |
| P3 | Final video | `video-review-and-export` |

When the user explicitly authorizes automatic production, gates may be recorded as `skipped`; they are never fabricated as approved.

## Shared Resources

- `shared/skill-registry.json` — discovery index for all 13 skills.
- `shared/schemas/` — 20 canonical JSON Schemas.
- `shared/templates/` — starter JSON/Markdown templates plus Master plan/report templates under the Master skill.
- `shared/references/` — 8 craft references (shared by specialized skills) plus Master-specific references.
- `shared/examples/little-cat-animation/` — complete 30-second (720 frames @ 24 fps) project with 12 workflow steps (28 schema-validated artifacts), `master/production-plan.json` and `master/production-report.json`.

## Examples and Tests

- Every specialized skill has an independent schema-valid JSON example; the Master Skill has 3 Markdown examples (full project, character-only, storyboard-only).
- **84 specialized test cases** — 7 per specialized skill, covering standard input, minimal input, missing optional parameters, incomplete input, constraint/error cases plus schema/quality/regression coverage.
- **10 Master scenario tests** — story-only, character-only, storyboard-only, full animation, existing-project continuation, character revision, skill failure, approval skip, style change, video-review-only.
- **3 integration scenarios** — full Little Cat pipeline (with Master plan/report), character-only project, storyboard-only project.
- Every example, expected output, fixture and Little Cat artifact validates against its schema; registry paths, dependencies (acyclic) and schema bindings are verified automatically.

Requirements: Python 3.10+ with `pytest`, `jsonschema` and `PyYAML`.

```bash
python3 -m pytest -q
```

Run one layer:

```bash
python3 -m pytest tests/metadata -q
python3 -m pytest tests/schemas -q
python3 -m pytest tests/skills -q
python3 -m pytest tests/integration -q
```

## Versioning

Skills use SemVer in frontmatter and registry: MAJOR for incompatible I/O changes, MINOR for backward-compatible optional capability, PATCH for docs/examples/rules. Every skill change must keep `shared/skill-registry.json`, examples, tests and docs in sync.

## License

[MIT](LICENSE)

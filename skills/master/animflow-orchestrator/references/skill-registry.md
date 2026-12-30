# Skill Registry Reference

The registry is the single source of truth for skill discovery, routing, metadata and
output schema bindings. The Master Skill must consult it instead of maintaining a
duplicated skill list in prompts or docs.

## Location

- File: `shared/skill-registry.json`
- Schema: `shared/schemas/skill-registry.schema.json`
- Registry version: `1.0.0`

## Registry fields

Top level:

| Field | Meaning |
| --- | --- |
| `registry_version` | SemVer of the registry structure/content contract |
| `master_skill` | Name of the Master Skill (`animflow-orchestrator`) |
| `skills` | Array of registered skills (Master + 12 specialized) |

Each skill entry:

| Field | Meaning | Rule |
| --- | --- | --- |
| `name` | Unique skill name, kebab-case | Matches `SKILL.md` frontmatter `name` and folder name |
| `version` | SemVer | Matches frontmatter `version` |
| `category` | `master`, `creative`, `storyboard`, `character`, `scene`, `animation`, `production` | Matches frontmatter `category` and directory pack |
| `description` | Trigger/summary used for discovery | Matches frontmatter description text |
| `path` | Relative path to `SKILL.md` | Must exist and use the canonical category folder |
| `inputs` | Input names/types consumed | Matches frontmatter `inputs` |
| `outputs` | Output object names produced | Matches frontmatter `outputs`; each maps to a schema |
| `dependencies` | Upstream skill dependencies | Must exist in registry; graph must be acyclic |
| `tags` | Search keywords | Matches frontmatter `tags` |
| `approval` | Whether human confirmation is recommended | Boolean; Master maps approval skills to P0–P3 gates |
| `output_schemas` | Map output name → schema path | Every output has a valid schema file in `shared/schemas/` |

## Discovery rules

1. Match the user's requested deliverable to candidate skills using `tags`, `description`,
   `inputs` and `outputs`.
2. Prefer the minimal set of skills. Do not add upstream skills when their outputs are already
   present in `project_context` or `existing_assets`.
3. Check `dependencies`: a dependency means the skill expects upstream structured outputs.
   If those outputs are missing, schedule the dependency first (or report `MISSING_CONTEXT`).
4. If no registered skill matches, return `UNSUPPORTED_CAPABILITY`; never invent a skill name.

## Selection quick map

| Request | Typical skills |
| --- | --- |
| Animation story | `idea-development` → `story-writing` |
| Animation script | `script-writing` (with story) |
| Storyboard | `storyboard-generation` → `shot-planning` |
| Character design | `character-design` |
| Character consistency | `character-consistency` |
| Scene design | `scene-design` |
| Character image | `character-design` → `image-generation` |
| Full animation | pipeline in `production-pipeline.md` |
| Video review | `video-review-and-export` |

## Maintenance rules

- Register each skill exactly once; names must be unique.
- Paths must exist; dependencies must resolve to registered skills; no dependency cycles.
- Every output schema path must exist in `shared/schemas/` and declare a valid Draft 2020-12 schema.
- When a skill's metadata, inputs, outputs, version or schemas change, update the registry in
  the same change and rerun registry tests.
- Do not remove dependency edges that are still required by the skill's inputs; if a skill
  becomes standalone, update its `SKILL.md` and registry together.

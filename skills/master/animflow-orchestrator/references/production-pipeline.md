# Production Pipeline Reference

Standard flows and data handoffs for AnimFlow projects. Time is expressed in integer frames.

## Full animation production flow

```text
Master: understand request + production plan
  Creative
    idea-development → story-writing → script-writing
  Storyboard
    storyboard-generation → shot-planning
  Character
    character-design → character-consistency
  Scene
    scene-design
  Production (visual)
    image-generation
  Animation
    animation-planning
  Video
    video-generation → video-review-and-export
Master: validate, summarize, deliver
```

### Stage handoffs

| From | Output | To | Purpose |
| --- | --- | --- | --- |
| Master | `production_plan` | Host agent | Task schedule, dependencies, approvals |
| `idea-development` | `idea` | `story-writing` | Theme, logline, characters, conflict, goal, duration |
| `story-writing` | `story` | `script-writing` | Acts with integer `duration_frames` |
| `script-writing` | `script` | `storyboard-generation` | Scenes with `fps` and `duration_frames` |
| `storyboard-generation` | `storyboard` | `shot-planning` | Ordered shots with `shot_id`, `scene_id`, durations |
| `shot-planning` | `shot_plan` | `animation-planning`, `video-generation` | Camera, composition, continuity, generation description |
| `character-design` | `character_profile` | `character-consistency`, `image-generation` | Identity anchors, palette, views |
| `character-consistency` | `consistency_constraints` | `image-generation`, `video-generation` | Constraint and correction guidance |
| `scene-design` | `scene_profile` | `image-generation`, `animation-planning` | Layout, lighting, palette, character space |
| `image-generation` | `image_generation` + asset | `video-generation` | Character/scene reference assets |
| `animation-planning` | `animation_plan` | `video-generation` | Frame-accurate motions, keyframes, camera timing |
| `video-generation` | `video_generation` + video asset | `video-review-and-export` | Shot clips |
| `video-review-and-export` | `review_report` + export config | Master / user | Quality report and export settings |
| Master | `production_report` | User | Results, quality summary, approvals, remaining items |

## Minimal pipelines

### Story only

```text
user_request → animflow-orchestrator
→ idea-development → story-writing
→ production_report
```

### Character only

```text
user_request → animflow-orchestrator
→ character-design
→ production_report
```

Run `character-consistency` only when a target shot/pose needs constraints; do not force it
for a standalone character design request.

### Storyboard only

Requires an existing script (provided by user or project context):

```text
script (existing) → animflow-orchestrator
→ storyboard-generation → shot-planning
→ production_report
```

### Video review only

Requires existing video assets:

```text
video assets (existing) → animflow-orchestrator
→ video-review-and-export
→ production_report
```

### Existing project continuation

Reuse all existing upstream artifacts. Plan only the missing downstream skills, for example a
story/script/character/scene already exist and the user wants storyboard + first shot video:
`storyboard-generation → shot-planning → animation-planning → video-generation`.

## Checkpoints and approvals

- **P0** after story/script: confirm creative direction and narrative before visual production.
- **P1** after character/scene design: confirm visual identity and style before mass production.
- **P2** after storyboard and shot planning: confirm shot coverage and camera intent.
- **P3** after final video review: confirm deliverable and export.

Parallelizable blocks: character + scene design; consistency + shot planning once profile and
storyboard exist; independent shot-level generation once shared references exist.

## Time and ID conventions

- `fps` and `duration_frames` are positive integers; seconds appear only in early creative
  fields (e.g. idea `duration_seconds`) and are converted with `round(seconds × fps)`.
- Stable IDs flow through all stages: `project_id`, `character_id`, `scene_id`, `shot_id`,
  `asset_id`, `task_id`.
- A project manifest (`project.json`) records fps, duration_frames, aspect_ratio, assets,
  characters, scenes and shots.

## Reference example

`shared/examples/little-cat-animation/` demonstrates the full 30-second (720 frames @ 24 fps)
pipeline with 12 specialized artifacts, `master/production-plan.json`,
`master/production-report.json` and `workflow.json`.

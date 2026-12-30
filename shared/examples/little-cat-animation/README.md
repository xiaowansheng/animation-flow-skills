# The Little Cat — Complete Integration Example

A complete 30-second, 24 FPS (720 frames), 16:9 2D cartoon pipeline for the brief in `docs/design.md`:

> 制作一个 30 秒的 2D 动画，讲述一只小猫在森林里寻找朋友的故事，风格温暖、可爱，适合儿童观看。

All structured artifacts validate against `shared/schemas/` (with `schema_version: 1.0.0`) and are
checked by `tests/integration/test_little_cat_pipeline.py`. The project is coordinated by the
Master Skill: `master/production-plan.json` (12 tasks, dependencies, parallel groups, P0–P3
approval gates) and `master/production-report.json` (task results, quality reports, approvals,
delivery summary).

## Timeline

| Shots | Scene | Frames | Seconds | Story beat |
| --- | --- | --- | --- | --- |
| `shot_001`, `shot_002` | `scene_001` — Forest edge | 96 + 96 = 192 | 8 | Cat follows a butterfly and loses the path home |
| `shot_003`, `shot_004` | `scene_002` — Deep forest | 144 + 192 = 336 | 14 | Shadows, twig snap, loneliness, then a distant chirp |
| `shot_005`, `shot_006` | `scene_003` — Sunny clearing | 96 + 96 = 192 | 8 | Cat finds a little bird, frees it, friendship begins |
| **Total** | | **720** | **30** | |

Story acts and script scenes both use integer frame durations:
`act_001`/`scene_001` = 192, `act_002`/`scene_002` = 336, `act_003`/`scene_003` = 192.

## Skill Chain

| Step | Skill | Output | Schema |
| --- | --- | --- | --- |
| Master | `animflow-orchestrator` | `master/production-plan.json`, `master/production-report.json` | `production-plan.schema.json`, `production-report.schema.json` |
| 1 | `idea-development` | `creative/idea.json` | `idea.schema.json` |
| 2 | `story-writing` | `creative/story.json` | `story.schema.json` |
| 3 | `script-writing` | `creative/script.json` | `script.schema.json` |
| 4 | `storyboard-generation` | `storyboard/storyboard.json` | `storyboard.schema.json` |
| 5 | `shot-planning` | `storyboard/shots/shot-001.json` … `shot-006.json` | `shot.schema.json` |
| 6 | `character-design` | `characters/character-cat.json` | `character.schema.json` |
| 7 | `character-consistency` | `characters/character-consistency.json` | `character-consistency.schema.json` |
| 8 | `scene-design` | `scenes/forest.json` | `scene.schema.json` |
| 9 | `image-generation` | `production/image-cat-turnaround.json`, `production/image-forest-background.json` | `image-generation.schema.json` |
| 10 | `animation-planning` | `animation/animation-plan.json` (shot_001) + `animation/shot-002-animation.json` … `shot-006-animation.json` | `animation.schema.json` |
| 11 | `video-generation` | `production/video-shot-001.json` … `shot-006.json` | `video-generation.schema.json` |
| 12 | `video-review-and-export` | `review/review-report.json` | `review.schema.json` |

`workflow.json` records the 12-step chain, artifact paths, schemas, primary IDs and the Master
plan/report paths.

## Stable IDs

- Project: `project_001`
- Idea / story / script: `idea_001`, `story_001`, `script_001`
- Storyboard / shots: `storyboard_001`, `shot_001` … `shot_006`
- Character: `character_cat` (Little Cat)
- Scene: `forest_001` (Enchanted Forest)
- Assets: `asset_cat_001`, `asset_forest_001`, `asset_video_shot_001` … `asset_video_shot_006`, `asset_final_film_001`
- Master plan/report: `plan_001`, `report_2026_001`
- Review: `review_final_001`

## Notes

- Image and video generation outputs include nine-component `prompt_components` aligned with the
  prompt standard (subject, action, environment, composition, camera, lighting, style,
  constraints, references).
- Binary media (`assets/**.png`, `assets/**.mp4`) are represented by asset IDs and URIs only; this
  repository defines skill specifications and data contracts, not rendered media or model runtime.
- `master/production-report.json` records 12 completed tasks, 12 passing quality reports and
  approved P0–P3 gates; `status: completed`, export `mp4` 1920x1080 @ 24 fps, 720 frames.
- Verify this example with:

```bash
python3 -m pytest tests/integration -q
```

# Full Animation Project Example

## User Request

> Create a 30-second 2D animation about a little cat searching for a friend in a forest; warm, cute and suitable for children.

## Master Analysis

- Deliverable: complete 30-second (720 frames @ 24 fps, 16:9) 2D cartoon short.
- No existing project assets; all stages are needed.
- Required skills: all 12 specialized skills.
- Approvals: P0 story/script, P1 character/scene, P2 storyboard/shot, P3 final video.

## Production Plan (abridged tasks)

| Task | Skill | Depends on | Approval | Parallel group |
| --- | --- | --- | --- | --- |
| `task_001` | `idea-development` | — | — | `g1` |
| `task_002` | `story-writing` | `task_001` | P0 | `g2` |
| `task_003` | `script-writing` | `task_002` | P0 | `g3` |
| `task_004` | `storyboard-generation` | `task_003` | P2 | `g4` |
| `task_005` | `shot-planning` | `task_004` | P2 | `g5` |
| `task_006` | `character-design` | `task_002` | P1 | `visual` |
| `task_007` | `scene-design` | `task_002` | P1 | `visual` |
| `task_008` | `character-consistency` | `task_006` | — | `post_visual` |
| `task_009` | `image-generation` | `task_006`, `task_007`, `task_008` | — | `post_visual` |
| `task_010` | `animation-planning` | `task_004`, `task_005`, `task_006`, `task_007` | — | `post_visual` |
| `task_011` | `video-generation` | `task_005`, `task_009`, `task_010` | — | `video` |
| `task_012` | `video-review-and-export` | `task_011` | P3 | `review` |

`character-design` and `scene-design` form the first parallel group (`visual`).
`character-consistency` and `animation-planning` can run concurrently after their inputs exist.

```json
{
  "plan_id": "plan_full_001",
  "project_id": "project_001",
  "objective": "Create a 30-second 2D animation about a little cat searching for a friend in a forest.",
  "tasks": [
    {"task_id": "task_001", "skill": "idea-development", "dependencies": [], "approval_required": false}
  ]
}
```

The complete 12-task plan is in `tests/skills/animflow-orchestrator/expected-output.json`; the
full integrated artifacts are in `shared/examples/little-cat-animation/`.

## Delivery Summary

- 30 s = 720 frames @ 24 fps, 16:9.
- Stable IDs: `project_001`, `character_cat`, `forest_001`, `shot_001`–`shot_006`.
- Final review report: `review/review-report.json`, export mp4 1920x1080 @ 24 fps.
- Production report status: `completed` after approvals; if P3 approval is pending, report
  status is `needs_review` with the approval in `remaining_items`.

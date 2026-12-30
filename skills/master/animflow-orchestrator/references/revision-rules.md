# Revision Rules Reference

Incremental revision is a core Master responsibility: a local change must rerun only the
affected downstream skills, never the whole project by default.

## Dependency impact analysis

Build a dependency graph from `shared/skill-registry.json` and the production plan:

```text
idea-development → story-writing → script-writing → storyboard-generation → shot-planning
                                                                       ↘ animation-planning → video-generation → video-review-and-export

character-design → character-consistency → image-generation → video-generation → video-review-and-export
scene-design → image-generation
storyboard-generation/shot-planning → animation-planning
```

## Revision procedure

1. **Classify the change:** story/creative, script/scenes, character, scene, style, shot plan,
   animation, video asset, export settings or technical parameter.
2. **Find affected outputs:** use the plan dependency graph plus data references (for example a
   changed `character_id` affects outputs listing that ID).
3. **Compute affected tasks:** include the directly changed skill and every downstream task
   that consumes its changed fields. Exclude unaffected upstream tasks.
4. **Check reusable outputs:** if a downstream artifact remains semantically valid (e.g. a
   changed scarf color does not change `story-writing`), keep it and record it as reusable.
5. **Create a revision plan:** list `affected_skills`, `affected_tasks`, reasons and preserved
   artifacts. Run only those tasks through the same validation gates.
6. **Record the revision:** report which artifacts changed, which were preserved, and any
   remaining approvals.

## Canonical example — change character scarf color

User: "Change Little Cat's scarf from red to blue."

Affected tasks (execute in order):

1. `character-design` — update character profile palette/accessories and identity anchor.
2. `character-consistency` — regenerate identity constraints and generation constraints.
3. `image-generation` — regenerate character reference/turnaround image asset with new scarf.
4. `video-generation` — determine which shots show the scarf and regenerate only affected shots.
5. `video-review-and-export` — re-check affected clips and rebuild the export report/config.

Unaffected and preserved: `idea-development`, `story-writing`, `script-writing`,
`storyboard-generation`, `shot-planning`, `animation-planning` (unless timing/content changed),
`scene-design`.

## Other common revisions

| Change | Affected skills | Preserved |
| --- | --- | --- |
| Visual style change | `character-design`, `character-consistency`, `scene-design`, `image-generation`, `animation-planning` (if style affects motion/staging), `video-generation`, `video-review-and-export`; include `storyboard-generation`/`shot-planning` if framing changes | `idea-development`, `story-writing`, `script-writing` if story unchanged |
| Story change | `story-writing`, `script-writing`, `storyboard-generation`, `shot-planning`, `animation-planning`, `video-generation`, `video-review-and-export`; character/scene if new requirements | `idea-development` if theme unchanged; existing reusable designs when unaffected |
| Script scene duration change | `storyboard-generation`, `shot-planning`, `animation-planning`, `video-generation`, `video-review-and-export` | creative story, character/scene designs |
| Scene design change | `scene-design`, `image-generation`, affected shot generation, `video-review-and-export` | creative, character unless scene change alters identity/context |
| Export setting change | `video-review-and-export` only | all upstream assets |
| Single skill failure | Failed task + its downstream dependents | all completed unrelated/upstream tasks |

## Failure-driven revision

- Record the failed task result with unified error code/details.
- Keep already successful upstream tasks intact.
- If the failure is due to missing/invalid input, fix the input or re-plan the prerequisite task
  only; then rerun the failed task.
- If a generation quality gate fails, revise from the earliest affected task (e.g. regenerate
  the image reference, then video, then review) rather than rerunning creative writing.
- Do not overwrite a previously passed artifact unless its inputs changed or the user requests
  regeneration; record both old and new versions/asset references when applicable.

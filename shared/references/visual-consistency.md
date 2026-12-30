# Visual Consistency Reference

Rules for keeping characters, scenes and props recognizable across images, shots and
video clips, independent of any specific generation model.

## Identity anchors vs. allowed variation

| Category | Examples | Consistency rule |
| --- | --- | --- |
| High-priority anchors | Species, body shape, eye color, core palette, signature accessory | Must not change without explicit story reason |
| Medium-priority | Hairstyle, costume details, markings, proportionate size | Change requires a documented reason (e.g. wet fur, disguise) |
| Allowed variation | Pose, expression, camera angle, squash/stretch, lighting tint | Never flag as inconsistency |
| Scene continuity | Layout landmarks, lighting direction, time of day, palette family | Keep stable within the same scene/time interval |

## Reference hierarchy
1. Character profile / turnaround sheet (canonical identity).
2. Expression and pose sheets (allowed emotional range).
3. Previous approved shot in the same scene (continuity reference).
4. Text prompt / generation constraints (supporting description).

When references conflict, the canonical profile wins.

## Writing generation constraints
Use short, concrete, testable constraints:
- "Preserve the orange fur color (#F4A340) and white chest marking."
- "Keep the red scarf around the neck with the knot on the character's left."
- "Maintain a small, round body proportion with short legs."
- "Allow happy/sad/surprised expressions without altering eye color (green)."

Negative constraints should block actual failure modes:
- "Do not change the fur color to gray or blue."
- "Do not remove the red scarf."
- "Do not redesign the character into a realistic cat."

Avoid vague negatives such as "do not look bad" or "maintain high quality".

## Consistency workflow
1. Extract identity anchors from the canonical character profile.
2. Compare target shot description, pose, expression and costume against anchors.
3. Separate mismatches (true errors) from permitted variation.
4. Produce prioritized `consistency_checks` (high/medium/low).
5. Write generation constraints and correction suggestions.
6. After generation, verify each high-priority anchor before accepting the asset.

## Scene and prop consistency
- Reuse `scene_id` and exact environment layout landmarks.
- Keep light direction consistent with the scene profile.
- Record prop design and owner; keep scale and color stable.
- Check color script progression against story beat.

## Review protocol across a shot sequence
- Check character identity on the first and last frame of every shot.
- Check silhouette and accessory placement, not just facial features.
- Watch transitions for sudden palette, costume or hair changes.
- Distinguish animation style (squash/stretch, exaggeration) from design drift.
- Mark issues with severity and concrete correction, not vague taste.

## Model-independence
Different image/video backends support different reference mechanisms (reference images,
character tokens, seeds, adapters, first/last frames). The skill defines constraints in
plain structured terms; an external adapter maps them to the chosen backend. Never assume
a model supports character lock, first/last frame control, or fixed duration—record the
needed capability and handle unsupported cases explicitly.

## Checklist
- [ ] High-priority identity anchors are explicit and valid.
- [ ] Allowed expression/pose/costume variations are documented.
- [ ] Generation constraints are concrete and testable.
- [ ] Mismatches include correction suggestions.
- [ ] Scene layout and lighting direction stay consistent.
- [ ] Review distinguishes true inconsistency from legitimate animation changes.

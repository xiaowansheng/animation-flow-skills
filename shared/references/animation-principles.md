# Animation Principles Reference

Practical reference for anyone writing creative plans, storyboards, shot plans, and
animation plans in AnimFlow. The twelve classical principles are used as a checklist for
motion design, not as a style requirement.

## Why these principles matter
Animation reads as intentional when motion has weight, anticipation, clarity and
follow-through. A technically valid plan that ignores these qualities produces floaty,
robotic, or unreadable movement even when every keyframe is in range.

## The twelve principles in production terms

| Principle | What it does | Planning question |
| --- | --- | --- |
| Squash and stretch | Communicates weight, flexibility, impact | Does the body deform on contact and recover? |
| Anticipation | Prepares the viewer for the next action | Is there a small wind-up before the big move? |
| Staging | Makes the story point unmistakable | Is the focal subject readable in silhouette and contrast? |
| Straight ahead / pose to pose | Two ways to build motion | Are key poses clear, and are transitions planned? |
| Follow through / overlapping action | Parts arrive at different times | Do ears, tails, cloth and hair lag behind the body? |
| Slow in / slow out | Eases into and out of poses | Are starts and stops softened rather than mechanical? |
| Arcs | Natural movement travels on curves | Do limbs and props follow believable arcs? |
| Secondary action | Supports the main action without competing | Does the tail wag, scarf flutter or background move reinforce the beat? |
| Timing | Controls weight, speed, mood and comedy | How many frames should the action take at the target FPS? |
| Exaggeration | Pushes the essence of an action | Is the exaggeration motivated by emotion or story? |
| Solid drawing | Gives forms volume and believable space | Does the character feel three-dimensional from every angle? |
| Appeal | Makes characters and motion pleasant to watch | Are shapes clear, balanced and emotionally readable? |

## Applying principles to AnimFlow fields

- **Storyboard-generation**: use staging and silhouette clarity when writing
  `composition` and `visual_description`. A shot should read in one glance.
- **Shot-planning**: state camera movement purpose. A slow push-in supports a realization;
  a wide static frame supports isolation. Never add a move without a reason.
- **Animation-planning**: key poses should include anticipation, contact and settle.
  Use `interpolation` deliberately: `smooth` or `ease_in_out` for organic motion,
  `linear` for constant mechanical motion, `step` for held poses or cut-out effects.
- **Character-design**: design shapes that animate well: readable limbs, simple volumes,
  clear silhouette and repeatable accessories.
- **Timing**: specify holds for comic or emotional beats; fast actions need fewer frames,
  not more motion blur in the plan.

## Timing examples at 24 FPS

| Action | Typical frame range | Notes |
| --- | --- | --- |
| Eye blink | 2–4 frames | Fast; add a 2-frame hold open before/after |
| Head turn | 6–10 frames | Add 1–2 anticipation frames for emotion |
| Small step | 8–12 frames | Full walk cycle commonly 16–24 frames |
| Arm reach | 10–16 frames | Overshoot by 1–2 frames, then settle |
| Sit down | 16–30 frames | Weight shift before and after |
| Camera slow pan | 48+ frames | Avoid competing with fast subject motion |
| Comic take / double take | 4–8 frames for take | Hold the reaction pose for timing |

## Common mistakes

- Every move uses the same easing; nothing feels fast or slow.
- Keyframes are listed out of order or outside `start_frame`–`end_frame`.
- A camera move and a character action fight for attention in the same frames.
- A walk cycle has no contact/passing/up/down structure.
- Character action has no anticipation or settle, making it feel weightless.

## Review checklist

- [ ] Main action has a clear beginning, middle and end.
- [ ] Keyframes are ordered, in-bounds and expressed in integer frames.
- [ ] Timing matches the shot duration and target FPS.
- [ ] Motion supports the story beat instead of decorating it.
- [ ] Follow-through is planned for secondary elements where relevant.
- [ ] Camera movement has a stated narrative purpose.

# Animation Timing Reference

Frame-based timing rules for 24 FPS short films and other frame rates. AnimFlow uses
integer frames for all production timing fields.

## Units
- `duration_seconds` is used only in early creative/story/script artifacts.
- Storyboard, animation, video and review artifacts use `duration_frames` (integer) and `fps`.
- Conversion: `duration_frames = round(duration_seconds × fps)`.

## Common frame budgets

| Seconds | @ 12 FPS | @ 24 FPS | @ 30 FPS | @ 60 FPS |
| --- | --- | --- | --- | --- |
| 2 | 24 | 48 | 60 | 120 |
| 4 | 48 | 96 | 120 | 240 |
| 8 | 96 | 192 | 240 | 480 |
| 14 | 168 | 336 | 420 | 840 |
| 30 | 360 | 720 | 900 | 1800 |

## Keyframe model
- **Key pose**: an extreme or storytelling pose.
- **Breakdown**: the pose that controls the path between keys.
- **Inbetween**: generated or drawn frames between keys.
- **Hold**: repeating a pose for timing emphasis.

In an animation plan, list keyframes with `frame` and `pose`. Frames must be integers,
non-decreasing, and within `start_frame`–`end_frame`.

## Spacing, easing and interpolation
- **Linear**: constant speed; good for mechanical motion, conveyor belts, falling in a
  vacuum, or deliberate robotic style.
- **Ease in / ease out**: slow near keys; organic starts and stops.
- **Smooth / ease_in_out**: default for gentle character movement.
- **Step**: pose holds or stylized limited animation.
- **Spring / overshoot**: energetic impacts, squash-and-stretch recovery; follow with a
  settle keyframe.

## Walk cycle reference (side view, 24 FPS)
A 24-frame loop often uses four key poses six frames apart:
1. Contact — front heel touches, back toe pushes.
2. Down — weight settles, body lowest.
3. Passing — legs cross, body rising.
4. Up — body highest, push before next contact.
Then mirror for the other leg.

For a small cat or quadruped, scale timing tighter (12–18 frames per cycle) and add
secondary action in the tail, ears and scarf.

## Camera timing
- Start and end frames must stay within the shot's `duration_frames`.
- A camera move should generally finish before the final frame unless it is a deliberate
  hold, leaving 2–6 frames of settle.
- Pan speed should not strobe; long pans at 24 FPS benefit from eased start/end.
- Static camera plans still declare `start_frame`/`end_frame` (e.g. 0 to duration).

## Timing for emotion and comedy
- **Hold longer than expected** for confidence, awkwardness or dread.
- **Faster than expected** for surprise, panic or comic snap.
- Pair a fast action with a slower reaction to let the audience read the result.
- Anticipation is often 20–30% of the total action duration.

## Validation rules for animation plans
- [ ] `fps` matches the project and storyboard.
- [ ] `0 <= start_frame < end_frame <= duration_frames`.
- [ ] Keyframes are sorted by `frame` and inside motion bounds.
- [ ] Every motion has a valid `character_id`.
- [ ] Camera animation bounds stay within the shot duration.
- [ ] Planned motions cover the story action without dead time.
- [ ] Gesture timing matches dialogue length when dialogue exists.

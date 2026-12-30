# Cinematography Reference

Vocabulary and decision rules for shot-planning, storyboard-generation, animation
planning and video generation prompts. Terms are model-independent.

## Shot sizes

| Shot type | Framing | Typical use |
| --- | --- | --- |
| extreme_wide_shot | Subject tiny in vast environment | Scale, isolation, establishing world |
| wide_shot | Full body with environment | Action, blocking, spatial clarity |
| medium_shot | Waist or chest up | Dialogue, gesture, character relation |
| close_up | Face or key detail | Emotion, realization, emphasis |
| extreme_close_up | Eye, hand or small prop | Tension, reveal, symbolic detail |

## Camera angles

| Angle | Effect | Caution |
| --- | --- | --- |
| eye_level | Neutral, equal status | Can feel flat if overused |
| high_angle | Vulnerability, smallness, overview | Avoid if character should feel powerful |
| low_angle | Power, threat, heroism | Distorts environment; use intentionally |
| over_the_shoulder | Conversation POV, relation | Keep eyeline and shoulder size consistent |
| dutch_angle | Unease, instability | Reserve for moments of stress |
| birds_eye | Geography, pattern, fate | Loses facial emotion |

## Camera movement

| Movement | Meaning | Planning note |
| --- | --- | --- |
| static / locked_off | Observation, tension, stability | Let subject motion carry the frame |
| slow_pan | Reveal, connection between spaces | Direction must have a reason |
| tilt | Vertical reveal or scale | Avoid confusing with head movement |
| dolly_in / push_in | Intimacy, realization, pressure | Pair with subtle subject change |
| dolly_out / pull_out | Isolation, context reveal, release | Starting too tight loses geography |
| tracking / follow | Journey, momentum, immersion | Keep leading room in movement direction |
| crane | Epic scale, transition of perspective | Expensive to motivate; use sparingly |
| handheld | Energy, realism, unease | Avoid if style is clean and graphic |
| orbit | Romance, confrontation, hero emphasis | Continuity of background direction matters |

## Composition tools
- **Rule of thirds**: place focal subjects near intersections; avoid dead-center unless
  symmetry is the point.
- **Leading lines**: use paths, branches, beams or shadows to guide the eye to the subject.
- **Framing**: use foreground archways, trees or doors to frame the subject and add depth.
- **Headroom and looking room**: leave space in front of a character's gaze, not behind.
- **Scale contrast**: small subject against large environment tells a story quickly.
- **Foreground/midground/background**: separate layers so parallax and depth read clearly.

## Continuity rules
- **180-degree rule**: keep the camera on one side of the action axis so screen direction
  stays stable.
- **Eyeline match**: shots of looking and what is seen should agree in direction and height.
- **Match on action**: cut during a movement to hide the cut and preserve energy.
- **Screen direction**: if a subject moves left-to-right, continue that direction unless
  reversing is deliberate.
- **Shot progression**: vary shot size and angle to avoid jump cuts; avoid same-size cuts
  of the same subject in the same position unless intentional.

## Practical planning heuristics
- Start a sequence with a wide or establishing view unless mystery is intentional.
- Use close-ups for emotional turns, not merely because a character speaks.
- Move the camera only when the move reveals information, increases pressure or shifts
  relationship.
- Pair fast subject actions with calm camera, and slow actions with motivated camera moves.
- Keep `focus_target` tied to a valid character, prop or environment element.

## Checklist
- [ ] Shot size and angle are stated explicitly.
- [ ] Movement and movement direction have narrative justification.
- [ ] Subject position preserves looking room or intentionally denies it.
- [ ] Previous/next shot continuity is recorded.
- [ ] No new plot events are invented by the camera plan.

# Script Template

## Header
- **Script ID:** `script_001`
- **Title:**
- **Source Story ID:** `story_001`
- **Dialogue Language:** <!-- e.g. en, zh-CN -->
- **Target Audience:**
- **FPS:** 24
- **Total Duration (frames):** <!-- sum of scene duration_frames -->

## Character Reference
| Character ID | Name | Voice / Note |
| --- | --- | --- |
| `character_001` |  |  |

## Scene Format
Repeat the block below for every scene. Keep `scene_id` stable for storyboard references.

### SCENE 001 — `scene_001`
- **Location:**
- **Time of Day:**
- **Duration (frames):** <!-- integer frames -->
- **Purpose:** What the scene does for the story.
- **Transition Out:** <!-- cut / dissolve / match cut / fade -->

**Action**
> Visible action only, written in present tense. Describe what the camera can see.

**Dialogue / Narration**
| Character ID | Type | Text |
| --- | --- | --- |
| `character_001` | dialogue | "..." |
| `narrator` | narration | "..." |

**Sound Cues**
- [ ] Ambience:
- [ ] Music:
- [ ] Sound effect:
- [ ] Silence / hold:

## Completeness Check
- [ ] Every scene has a location, time of day, duration and visible action.
- [ ] Dialogue lines are assigned to valid character IDs or `narrator`.
- [ ] Scene durations sum to the target duration.
- [ ] No unfilmable or purely internal action without a visual counterpart.

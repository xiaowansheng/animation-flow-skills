# Environment Design Reference

Guidance for scene-design and image-generation tasks that need spaces characters can
inhabit and cameras can move through.

## Story function of a scene
Every environment answers at least one question:
- Where are we, and what does this world feel like?
- What mood does the story need right now (safe, hostile, lonely, magical)?
- What paths, obstacles or props enable the action?
- Where will the characters stand, move and be framed?

## Spatial layout: foreground, midground, background

| Layer | Role | Typical elements |
| --- | --- | --- |
| Foreground | Depth, framing, parallax, visual lead-in | Grass, branches, rocks, hanging vines, furniture corner |
| Midground | Playable stage for character action | Path, clearing, floor, doorway, platform |
| Background | Context, horizon, mood, scale | Distant trees, mountains, sky, city silhouette |

Rules:
- Keep the character action area in the midground clear and readable.
- Separate layers by value (dark/light) and saturation so depth survives in motion.
- Design foreground elements with gaps so they never fully hide the subject.
- Reserve clean space for titles, subtitles or UI if required.

## Planning character space
- Mark `character_placement` zones: entry, action area, exit and rest positions.
- Ensure scale reference exists (doors, trees, furniture, path width) so characters do
  not appear giant or tiny.
- Leave room for movement in the shot direction, including leading room.
- Note obstacles that can create conflict or comedy.

## Lighting and atmosphere
- **Time of day** changes color temperature, shadow length and contrast.
- Use motivated light sources visible or implied in the scene (window, lantern, sky,
  bioluminescence).
- Record light direction in `lighting.direction` so characters are lit consistently
  across shots.
- Atmosphere can be specified as particles or air: mist, pollen, dust, rain, underwater
  haze, glowing spores.

## Aspect ratio considerations
- **16:9 / 2.39:1**: horizontal sweeping layers; watch left/right continuity.
- **9:16**: design vertical depth, tall trees, pillars, waterfalls, stacked architecture,
  and keep key action in the central vertical third.
- **1:1**: use centered or diagonal layered compositions; avoid tiny details at edges.

## Continuity across shots
- Keep landmark props in the same relative positions unless a shot reveals a change.
- Maintain consistent palette, lighting direction and architecture logic.
- Vary camera angles within a scene while preserving the same geography.
- Record scene IDs and use the same environment ID in storyboard shots.

## Output checklist
- [ ] Scene purpose and atmosphere are clear.
- [ ] Layout names foreground, midground and background elements.
- [ ] Lighting type and direction are explicit.
- [ ] Color palette is coherent and uses valid hex swatches.
- [ ] Character placement areas are specified.
- [ ] Environment leaves room for the planned camera and character action.
- [ ] Aspect ratio and style are stated.

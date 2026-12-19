# Couple Photo

## Confirm consent and mode

- Use this skill for a real couple, married partners, the user with a fictional AI partner, or two adults who both clearly consented to couple-style images.

- Stop for minors, a private person without consent, impersonation, and any request that presents a fabricated relationship with a real public figure as real. Route celebrity fan photos to a non-romantic same-frame workflow instead.

- Confirm which photo belongs to which person. Prefer clear faces, similar age presentation, and photos without sunglasses or heavy filters.

## Balance the two portraits first

- Before generating any couple frame, compare how polished each source photo looks: lighting, skin clarity, sharpness, styling, makeup or grooming, and overall photo quality. Do not announce a ranking of the two people's looks to the user.

- Retouch the person whose source photo is less polished first, using a natural celebrity-portrait standard: reshape flattering light and catchlights, remove oil shine, blemishes, and color unevenness while keeping pores and skin texture, correct white balance, tidy hair edges, and clean glasses reflections. Keep the person fully recognizable; never slim the face into someone else, change bone structure, or erase distinctive features.

- Aim for both people to sit at the same visual polish level in the final frames, so neither looks pasted in from a lower-quality photo. If both source photos are already equally polished, apply only light matching retouch to both.

- Use the retouched portrait as the identity reference for every frame in the set. Check in quality control that the retouch stayed consistent and did not drift across frames.

## Set the relationship mood

- Choose one mood level for the set. Use early dating for distance and eye contact, honeymoon for hand-holding and close selfies, and long-term partners for relaxed home and everyday scenes.

- Decide each frame's expression from four inputs together, never from a fixed smile template: the scene, the relationship mood, the pose and camera language, and the emotion that frame should carry in the set's story. State the intended emotion before generating, then direct gaze, mouth, brows, and head tilt to serve it.

- Use this mapping as the default, then adjust for the specific frame:
  - Quiet or tender scenes (snow, fireworks, seaside sunset, home sofa): soft gaze, gentle closed-mouth or barely-open smile, heads leaning in, looking at each other or into the distance more than at the camera. Emotion: tenderness, calm, belonging.
  - Playful scenes (amusement park, night market, supermarket, camping): livelier eyes, a real mid-laugh caught mid-moment, looking at each other or reacting to the activity, not both grinning at the lens. Emotion: joy, teasing, shared fun. Keep it candid, not a posed full-teeth grin.
  - Early-dating mood: restrained smiles, brief eye contact then glancing away, slight shyness, more distance. Emotion: anticipation, nervous sweetness.
  - Honeymoon mood: warmer, closer, frequent eye contact and touch, relaxed open smiles. Emotion: infatuation, ease together.
  - Long-term mood: understated, comfortable, half-smiles while doing everyday things, little need to perform for the camera. Emotion: familiarity, quiet companionship.
  - Selfie camera language: both aware of the lens, expressions directed at the camera. Friend-taken candid: expressions directed at each other or the activity, camera awareness low. Film camera: quieter, more nostalgic expressions.

- Within one frame the two expressions must belong to the same moment: shared emotional intensity, gaze logic that makes sense (both at the camera, or one looking at the other who reacts), and no one left with a serious closed-mouth ID-photo face while the partner performs for the lens. Across a set, vary the emotion by frame so the nine frames do not repeat one expression.

- Keep intensity candid and moderate like a real phone photo. Avoid both extremes: serious ID-photo stiffness, and exaggerated wide grins, full-teeth laughs, or eyes squeezed shut, which read as fake. A playful frame may laugh more, a tender frame less; the scene decides.

- Match poses to the mood. Do not mix shy distance in one frame with wedding-level intimacy in the next frame of the same set.

- Coordinate outfits by color family and formality. Use echoing colors and fabrics instead of identical costumes.

## Build the set

- Deliver a coherent set by default. Plan nine frames as one day together, moving from meeting to date activity, meal, walk, and a closing frame.

- Use [the scene and pose library](references/scenes-and-poses.md). Keep hairstyles, outfits, and accessories consistent inside one day story unless the scene clearly changes clothes.

- Choose camera language deliberately. Use front-camera selfie for intimacy, friend-taken candid for realism, and film camera for nostalgia. Keep grain, sharpness, and color consistent with that choice.

- Preserve both identities. Keep face shape, eyes, nose, mouth, hairstyle, glasses, and distinctive features recognizable in every frame.

## Check and deliver

- Check height difference, head size, eye lines, perspective, hand and finger anatomy, arm occlusion, and contact shadows in every frame.

- Regenerate frames with face drift, fused hands, extra people, readable fake text, or mismatched light. Do not deliver a set where one frame looks like a different couple.

- Deliver the images with the prompt for each frame, the mood and scene list, and one caption. Label published images as AI generated and never claim the day really happened.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

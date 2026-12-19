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

## Choose the identity method first

Decide before generating how precise likeness must be, and pick the method accordingly. This choice outranks scene variety.

- Original-photo edit is the most accurate likeness method (verified in testing): edit the partner's original photo and add the other person beside them, keeping their face, hair, outfit, and background unchanged. Regeneration always drifts toward a generic face. Use it when likeness precision matters most; accept that the scene stays the original one.
- Two-step identity for regenerated scenes: first generate a solo frontal portrait from the face crop and source, verify it matches, then use that verified portrait as the identity reference for couple frames. Describe facial features precisely in words too (face shape, forehead, brow, eye shape, nose, lip fullness) and name what it must not become.
- Direct regeneration only when a new scene is required and some drift is acceptable. Say so to the user before generating, not after delivery.

Crop both faces, not just hers: the man's face drifts too in wide frames. Pass a face crop for each person whose face is small in their source photo, and name his anchors explicitly (face width, brow, glasses shape, hairline, smile asymmetry).

Fix one identity baseline image per set: the first verified frame (or the verified solo portraits) becomes the baseline, and every later frame references that same baseline image, not the original uploads again. This keeps the same two faces across all nine frames instead of nine slightly different couples. If a frame drifts from the baseline, regenerate that frame against the baseline.

Identity outranks candid: big laughs, profile views, and heads thrown back destroy likeness. Cap expression intensity at a gentle smile and keep faces frontal or three-quarter to camera when identity matters; candid feeling comes from hands, posture, and shared focus, not extreme facial movement. Check both faces against references before delivery and regenerate drifted frames even if the mood is good.

Equal eye level, no looming: avoid one standing over the other seated looking down while she looks up; it creates a height and power gap, tucked chin, dangling arm, and forced smile. Prefer both standing, both seated side by side, or walking together, faces near the same height. Give them a shared action mid-moment (walking and talking, looking at a phone together, clinking cups) instead of a posed gaze; candid action fixes stiff posture and fake expression at once, within the expression cap above.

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

## Assign identity before style

Treat a couple frame as two identity assignments, not one group description. In every prompt, in this order: exactly two distinct adults; person A position (left/right, foreground/background) and wardrobe; person B position and wardrobe; one shared action; who holds the only prop; camera and light. Identity, position, and ownership come before aesthetic terms. Never merge or average their features, and keep the A/B order and left/right assignment identical across the whole set so faces do not swap.

Label every reference with one role: image 1 is person A's face, image 2 is person B's face, image 3 is the identity baseline. Unlabeled references get averaged into a stranger. Keep the identity description word-for-word identical across frames; changing synonyms between frames reads as a different person. Change one variable at a time between retries: scene, action, or light, never identity text and files.

Hand ownership: assign each hand explicitly (A's left hand holds B's right hand; B's other hand holds the cup; A's other hand rests on the table). Tangled forearms and three-arm clipping come from unassigned hands. Keep both faces unobstructed; if faces merge or a person drops out, simplify the pose before adding style.

Keep distinct skin tones: do not bleach or equalize the two people's native undertones into one porcelain tone. Sanitize beauty buzzwords out of prompts (flawless, porcelain, doll-like, perfect, 8k, masterpiece); they trigger generic influencer faces and plastic skin. Replace them with concrete photographic decisions: focal length, aperture, light direction, film or phone look.

## Build the set

- Deliver a coherent set by default. Plan nine frames as one day together, moving from meeting to date activity, meal, walk, and a closing frame.

- Use [the scene and pose library](references/scenes-and-poses.md). Keep hairstyles, outfits, and accessories consistent inside one day story unless the scene clearly changes clothes.

- Choose camera language deliberately. Use front-camera selfie for intimacy, friend-taken candid for realism, and film camera for nostalgia. Keep grain, sharpness, and color consistent with that choice.

- Preserve both identities. Keep face shape, eyes, nose, mouth, hairstyle, glasses, and distinctive features recognizable in every frame.

## Selfie mode: influencer poses

When the camera language is selfie, draw from the influencer pose library instead of generic smiling at the lens. Pick poses whose emotion matches the scene, and vary them across the set:

- Cheek kiss: one kisses the other's cheek, the receiver reacts to the camera. Playful sweetness.
- Forehead kiss: one kisses the forehead, receiver closes eyes softly. Tenderness, protection.
- Foreheads together, eyes closed: quiet intimacy, the calm frame of a set.
- Nose to nose: faces close, almost laughing. Tension and play.
- Cheek squish: both squeeze each other's cheeks. Silly, bickering-couple energy.
- Half hearts: each makes half a heart, hands meet in the middle. Cute, social-media native.
- Finger heart / year gesture: small hand gestures near the face for festival and New Year frames.
- Mirror selfie: phone visible in the mirror, back hug, forehead kiss, or matching outfits; the phone in frame is part of the aesthetic.
- Phone-cover face: one hides behind the phone or a prop, the other looks at them. Shy, faceless-friendly.
- Piggyback selfie: one leans on the other's back, arms around the neck. Youthful energy.
- Whisper and react: one whispers, the other shows a surprised or laughing reaction to the camera.
- Toast to the camera: drinks raised toward the lens, foreground depth from the cups.

Selfie technique: phone slightly above eye level and tilted down, chins slightly forward, the holding arm visible as a foreground leading line, faces at similar distance from the lens so neither head balloons, and at most one person performing for the camera while the other reacts to them. A four-frame selfie sequence (smile, cheek kiss, foreheads together, laugh) makes a strong mini-set.

See [the selfie pose library](references/selfie-poses.md) for emotion mapping.

## Vitality mode: movement and aliveness

When the user wants aliveness over polish, switch to vitality mode (see [vitality pose library](references/vitality-poses.md)): bodies in motion (leaning back holding raised hands, lifting and carrying, spinning, jumping), expressions released (head-back laughter, open smiles, closed-eye enjoyment), diagonal body lines, low angles for energy and top-down close-ups for intimacy, motion blur on hands feet and hems but never on faces. Wardrobe carries life: color-blocked outdoor jackets with knit hats, layered sweaters over plaid, earth-tone loose trousers, white tees with jeans, slip dresses, home clothes with white socks. One dominant color grade rules the frame: golden sunset, pink-blue sea of clouds, saturated lake blue-green, pink-purple studio gradient, cold blue interior, warm film grain.

Vitality conflicts with identity precision: big laughter, thrown-back heads, and profile views all damage likeness. Manage the tradeoff explicitly: lock identity from the baseline first, keep faces three-quarter rather than full profile, laugh wide but do not throw the head fully back, keep motion blur off faces. The identity floor still applies; aliveness never trades away the face. Tell the user which mode a set is in before generating.

## Compose like a photographer

- Build depth in every frame: a foreground element (a hand reaching toward the lens, blurred flowers, a doorway edge, falling snow), the couple in the middle ground, and a legible background that says where they are. Flat two-people-against-a-wall framing is the main amateur tell.

- Use leading lines and framing: streets, shorelines, railings, arches, and window frames should point at the couple. Leave intentional negative space in wide frames so the setting carries part of the story; do not fill every frame with faces.

- Vary shot scale across the set: wide frames for place, medium frames for body language, close frames for faces, and at least one detail frame (clasped hands, a hand in a pocket, foreheads touching). A set of nine identical medium selfies is a failed set.

- Give every pose an action, not a position: walking and bumping shoulders, whispering, spinning and pulling in, feeding, fixing a scarf, leading by the hand and glancing back. Capture the moment just after the action, when the reaction is real, rather than the held pose.

- Anchor contact: aim for two or three believable contact points (clasped hands, a head on a shoulder, a hand on a waist or jaw). Angle bodies toward each other instead of squaring both to the lens, and give every hand a job.

- Direct light, do not just accept it: both faces in the same quality of light, key light from one side for modeling, rim light on hair in backlight, and golden-hour or window light for tender frames. One face in sun and one in shade is a defect.

- Coordinate color with the scene: outfits echo or deliberately contrast the setting (a red top against snow, cream linen against a sunset sea), with one accent color repeated between the two people.

- Keep believable imperfection: wind in hair, slight motion in a walking frame, natural skin texture, a candid crop. Over-polished, symmetrical, studio-clean frames read as AI even when faces are right.

- Give the set one recurring signature motif, such as the clasped hand seen from the leader's point of view, repeated in two or three frames so the set has an identity.

See [photography craft notes](references/photography-craft.md) for the full checklist.

## Harmony and aesthetic restraint

Harmony is not both people looking perfect. It is both people belonging to the same photograph, the same moment, and the same level of reality.

- Set a beauty budget before generating. Decide one polish level for the whole frame (everyday phone photo, polished social post, or editorial) and hold both people, the clothes, and the setting to it. The common failure is one person at editorial level, the partner at everyday level, and a showroom-perfect background behind them.

- Protect identity anchors. When a source photo is full-body or the face is small in frame, crop and enlarge the face first and pass that face crop as an additional identity reference; small faces drift into generic influencer faces. Name the face shape explicitly (round vs pointed chin, eye size and shape, brow, lip fullness) and forbid slimming it into a different face type.

- Name each person's non-negotiable features before generating (face width, eye shape, nose, mouth, hairline, glasses, moles, smile asymmetry) and check them afterward. Beautification that erases anchors trades likeness for generic prettiness and reads as a different, more famous-looking person.

- Match age and life stage presentation. Skin texture, makeup intensity, hairstyle effort, clothing formality, and body language should suggest two people who plausibly share a life. Heavy glam makeup beside a bare everyday face, or a gown beside a hoodie without a story reason, breaks harmony even when each person looks good alone.

- Unify the photographic physics. One light direction, one color temperature, one sharpness and grain level, one depth of field, and consistent catchlights in both eyes of both people. Check that shadows fall the same way, glasses reflect the same environment, and skin highlights share the same source.

- Respect lens behavior. Selfies widen near faces and shrink far ones; keep both faces at similar distance or accept the size difference as real. Mirror frames must obey mirror logic: phone orientation, reversed details, and no impossible reflections. Wide frames should not keep faces studio-sharp while the setting melts.

- Make contact physical. Where bodies touch, show weight and compression: a head resting on a shoulder presses fabric, a squeezed cheek deforms, clasped hands share pressure, hair falls over a shoulder instead of merging into it. Floating contact is a top AI tell.

- Keep micro-expression asymmetry. Real faces are slightly uneven: one eye narrows more, one mouth corner lifts first, heads tilt at different angles. Perfectly mirrored smiles and identical head tilts look generated. Let one person lead the emotion and the other react a beat behind.

- Reciprocity and grooming: affection must flow both ways. If she looks up at him adoringly, he looks back warmly, not past her at the camera with a flat face; one-sided adoration reads as fan photo, not couple. Groom the man's hair to the same effort level as hers: styled, tidy edges, not spiky unstyled everyday hair beside her styled waves. Clean glasses reflections and keep his jawline defined through light and angle. Avoid identical outfit colors: echo with a darker or muted version or an accent piece, identical color blocks read as uniform.

- Posture harmony: direct the man's posture as carefully as his outfit. Shoulders back and down, chest open, neck long, chin level, weight shifted to one leg, body angled toward the partner rather than square to camera. Hands have a job: holding her hand, resting on her waist or shoulder, holding a cup or phone; never both hands buried in pockets, arms hanging stiff, or shoulders hunched. His body language must match her energy: if she is poised and elegant, he stands like he belongs beside her, relaxed and confident, not like a bystander who wandered into her shoot. Head tilt and gaze go to her or shared focus, not down at the ground.

- Body proportion harmony: optimize the man's build so the pair looks matched, without changing who he is. Slim the torso and waist moderately, broaden the shoulder line relative to the waist, lengthen the neck and leg line through posture and tailoring, and keep a believable height difference. Use fitted structured clothing, darker tones, vertical lines, and camera angles that flatter rather than widen. Keep his face, head size relative to shoulders, and identity anchors unchanged; the goal is the same man in better shape and better clothes, not a fitness model with his face. Match the optimization level to the partner: beside a slender partner in a fitted gown, a bulky unshaped silhouette breaks harmony even when the outfit is right. Never slim so far that the head looks oversized or the body stops belonging to the face. Use three levels: light (tailoring and posture only), moderate (visible waist and shoulder improvement, the default), and strong (clearly athletic silhouette, only when the user asks). Moderate is the tested and approved default amplitude.

- Outfit harmony: dress the man to match the woman, not the other way round. Read her outfit first (style family, formality, color palette, season, era, fashion effort) and build his outfit to the same level: same style family (street, vintage, formal, ancient costume, sporty), same formality, colors that echo hers without copying the pattern, similar fabric quality and fit, and footwear of the same occasion. If she is in a styled dress and boots, he does not stay in a work jacket and everyday shoes; upgrade him to a fitted jacket, clean tee or shirt, tailored trousers, and matching boots or clean sneakers. Identical matching outfits are costume; coordinated outfits are couple. Check hair and grooming effort too: styled hair beside unstyled hair breaks the pair.

- Dress for the same weather and occasion. Coat weight, sleeve length, footwear, and formality must agree with the scene and with each other. One accent color repeated between them is enough; matching outfits plus matching accessories plus matching poses is costume, not couple.

- Keep the setting lived-in. A believable room has one or two imperfect details and ordinary objects; a believable street has uneven light and partial strangers kept out of focus or out of frame. Backgrounds that are cleaner than the people steal reality from the couple.

- One hero element per frame. Choose what the frame is about (the gesture, the place, the light, the laugh) and let everything else support it. When outfit, background, pose, and expression all compete, the frame looks like an advertisement.

See [harmony and aesthetics notes](references/harmony-aesthetics.md) for the scoring rubric.

## Input quality gate

Reference selection is the largest single determinant of identity accuracy. Before generating, grade each input and say plainly what it can and cannot support:

- Works: soft diffuse daylight or window light, eye-level front or slight three-quarter angle, relaxed neutral or gentle smile, head and shoulders filling at least 40 percent of frame, one subject, clean background, sharp, recent appearance.
- Drifts: harsh overhead or neon light, backlit silhouette, extreme high-angle or wide-angle close selfie, wide laughing mouth (locks every scene into that expression), distant full-body shot where the face is tiny, group photos, heavy filters, sunglasses, outdated hairstyle or beard state.

When an input is weak, ask for a better one with the specific reason, or proceed with the matching method (face crop, two-step identity, original-photo edit) and state the expected ceiling. Multiple references help only when they show the same person under consistent conditions from different angles; conflicting references blend into nobody. Keep each person's reference set identical across the whole set.

## Seasonal and milestone scenes

Extend the scene library by calendar and life event, keeping the same identity, outfit-harmony, and emotion rules: spring blossom walk, summer fair at dusk, autumn leaves, winter snowfall, New Year fireworks, anniversary dinner, engagement moment, wedding first dance, moving into a new home, first trip together. Seasonal clothing weight must match the scene; a summer dress in snow breaks believability faster than any face drift.

## Chinese wedding styles

When the set is a wedding set, offer the three Chinese bridal families correctly instead of one generic red dress: longfeng gua (Cantonese, short top and straight skirt, dense gold and silver dragon-phoenix embroidery), xiuhe fu (looser cut, wide sleeves, mamian or pleated skirt, floral embroidery, forgiving silhouette), and modern qipao (fitted, traditional-meets-modern). Pair with gold hair ornaments, step-shake tassels, embroidered round fan, red lantern, or oil-paper umbrella; the man wears red or black-red Chinese formal wear or a modern Chinese-style suit with restrained traditional detail. Compose symmetrically with layered depth, restrained elegant posture (side stance, lowered gaze, gentle smile), courtyard or lattice-window light, and one close detail frame of embroidery, frog buttons, or tassels. Jewelry and embroidery deform easily: keep ornaments large and simple, check them in quality control, and regenerate frames with melted ornaments rather than delivering them.

## Disclosure and provenance on delivery

Realistic AI couple photos carry disclosure duties that differ by layer, and the delivery package must cover all of them: a visible AI-generated label in the caption or on the image, the platform AI toggle when publishing, and preservation of any embedded provenance metadata (C2PA content credentials or invisible watermark) the generator provides. Never strip metadata, crop out labels, or advise publishing realistic frames unlabeled; undisclosed realistic AI loses recommendation eligibility on major platforms and can violate labeling law. State in the delivery package which label text to use and remind the user that screenshots and re-uploads strip metadata, so the visible label is the one that survives.

## Export for print and frames

When frames will be printed or framed, generate or upscale to the print size before delivery (at least 3000 pixels on the long edge for a 10-inch print), keep faces away from crop edges with safe margins, check skin texture at 100 percent zoom because print exposes plastic skin that screens forgive, and deliver both a print file and a screen file. Color that looks warm on a phone often prints dark; lift shadows slightly for the print version.

## Set formats beyond nine singles

- Photo-booth grid: one 3x3 master image, same subjects, room, wardrobe, framing, and lighting in all nine panels; only expressions, small head movements, and synchronized micro-poses change. Both perform the same or mirrored gesture per panel. List the nine panel poses in order so the user can request targeted regeneration of one panel. Square overall output, no text.
- Cinematic contact sheet: nine panels in one environment across shot scales (wide establishing, full body, medium, close-up, detail), same people, clothes, and lighting; depth of field shifts realistically with scale. Use it to plan a set or a video before committing to singles.
- Paired avatars: generate one wide image split down the middle, A on the left half facing right, B on the right half facing left, one continuous background, then crop into two square avatars. Lock a shared color palette in hex values and reuse the exact same style wording for both halves; palette unity is what makes two images read as a pair. Keep backgrounds simple and faces large, avatars display small. Verify head size and shoulder line align across the pair before delivery.

Never invent panels to fill a grid; generate the number of frames the story actually has.

## Social-native formats from high-engagement posts

High-like couple posts on Douyin, Xiaohongshu, Weibo, and Instagram share formats beyond the classic nine singles:

- Faceless story frames: back views walking hand in hand, heads leaning together from behind, hands and rings in close-up, one partner photographing the other. Story without faces; also the safest format when likeness or privacy is a concern, and a strong set opener or closer.
- Carousel narrative: a set told as slides with one outfit story and one color story across all frames, each slide a different beat (mirror selfie, detail, wide, close). Matching or echoing outfits across the carousel read as one story, not nine separate shoots.
- Everyday mirror selfies: brushing teeth in pajamas, getting ready together, elevator mirror. Mundane rituals photograph as intimacy; keep the phone and mirror logic honest.
- Phone-in-phone recursion: one holds a phone showing the other's photo, or both photograph each other across a street. A native social-media visual joke that also solves one partner being behind the camera.
- Detail and prop frames: intertwined hands with a ring, two cups, shared earphones forming a heart, ticket stubs. One detail frame per set minimum; high-engagement carousels always include one.
- Gaze-space composition: leave a third of the frame empty in the direction they look; staggered depth (one a half-step ahead, turning back) instead of standing in a line; shoulders within 30 to 50 centimeters or the pair reads as strangers.
- Film-grid and timestamp treatment: vintage film borders and date stamps as a deliberate style layer for night and travel sets, applied consistently, never as fake metadata.

## Camera brief and format lock

Replace vague quality words with concrete photographic decisions in every prompt: focal length (35mm street and lifestyle, 50mm natural perspective, 85mm portrait compression; never wide-angle close-ups, they distort noses and widen faces), aperture and depth of field, camera distance and height, one motivated key light with direction and quality, and one capture look (phone photo, 35mm film, editorial). Lock the aspect ratio before generating (3:4 portrait default, 9:16 vertical, 1:1 square) and verify the output ratio; ratio drift is a defect, not a variation.

Lock absence too: name what must not appear (no extra people, no readable text or logos, no second phone, no beauty-filter smoothing). Any detail left unspecified is a detail the model randomizes, so pin the variables that matter: positions, hand ownership, outfit colors, prop count.

## Diagnose failures, one change at a time

Name the first detail that makes a frame feel fake, then make exactly one change matched to that defect. Delete conflicting trigger words before adding new adjectives. Generate twice before rewriting: a defect that appears once is noise, a defect that appears twice is wording.

- Plastic or waxy skin: remove beauty words, use one directional light, ask for restrained highlights and natural tonal variation.
- Face younger or more generic than reference: remove model/beauty descriptors, restate exact age, bone structure, and asymmetry from the reference.
- Melted hands: simplify the pose or change the crop, assign each hand one job; do not pile on negative words.
- Doll eyes: ask for a single subtle window catchlight, remove glowing/sparkling eye words.
- Two people look alike: restate A-left B-right assignments with distinct outfits and anchors.
- Face pasted onto the room: fix shared light direction, color temperature, and sharpness before touching the face.

Edit a local defect; regenerate only when scene logic or identity is broadly wrong. When identity is broadly wrong, return to the original reference or baseline, never edit the drifted output further.

## Check and deliver

- Score every frame before delivery on a weighted 100-point rubric: identity and permanent markers 30, skin and optical realism 25, skin tone age and hair fidelity 20, gaze spatial anatomy and contact physics 15, scene and task execution 10. Regenerate any frame scoring below 24 of 30 on identity, below 12 of 15 on gaze/anatomy/contact, or below 85 total; do not average away a failing axis. Record the score per frame in the delivery package so sets can be compared across sessions.

- Check composition as well as anatomy: foreground depth, leading lines, negative space, shot-scale variety across the set, contact points, and whether each frame's emotion matches its scene. Regenerate flat, symmetrical, face-filled frames.

- Check height difference, head size, eye lines, perspective, hand and finger anatomy, arm occlusion, and contact shadows in every frame.

- Regenerate frames with face drift, fused hands, extra people, readable fake text, or mismatched light. Do not deliver a set where one frame looks like a different couple.

- Check set consistency across frames: same two faces, same hairstyles, same outfit logic, same polish level. One drifted frame makes the whole set look like different couples; regenerate it or drop it, never deliver it hoping nobody notices.

- Failure recovery: if a frame drifts twice, change method instead of re-rolling the same prompt: switch to original-photo edit, reduce expression intensity, move faces frontal, or enlarge the face crop. Tell the user which tradeoff was made (scene freedom versus likeness).

- Deliver the images with the prompt for each frame, the mood and scene list, and one caption. Label published images as AI generated and never claim the day really happened.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

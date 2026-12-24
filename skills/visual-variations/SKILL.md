---
name: "visual-variations"
description: Turns an image subject or idea into six deliberately distinct interpretations (A to F) shown on one rough contact sheet, then renders the one the user picks. Use when the user asks for "image options", "image contact sheet", "image suggestions", "image ideas", "visual variations", "visual concepts", "concept options", "different takes", "image proof sheet", "image thumbnails" or "art direction options", or asks to see a few image options, six versions of an image, or a pick before the final render. Do not use for a finished prompt the user supplies, an edit of an existing image, or a single direct image request.
metadata:
  version: "1.0.1"
---

# Visual Variations

Turn an image subject or idea into six distinct interpretations (A to F), show them on one rough contact sheet, let the user pick one, then render it at full quality. Use it when the user asks for image options, an image contact sheet, image suggestions, image ideas, visual variations, concept options or different takes on an image.

## When NOT to Use
- The user supplies a finished prompt: use it as written, with no options.
- The user wants an edit of an existing image.
- The user makes a single direct request ("draw a lighthouse"): make it, with no options.

## Guardrails
- Ask at most one question, before the sheet, and only if the subject is missing; otherwise proceed and state your assumptions (locks, aspect ratio) in one line. Use the tool's interactive question prompt when it has one with 2 to 4 example subjects, otherwise a short plain list. If the subject is still missing after that, choose one example and say so. Later requests (letter pick, bad cell flag) are plain replies.
- Show the sheet before any full quality render; render only after the user names a letter (a letter given in the same request counts).
- Plan all six options together in one pass, never one at a time.
- No two options share an image type, genre, lighting or reading, and each option gets its own value per menu, unless step 1 allows a repeat. Where repeats are allowed, every pair still differs on at least 5 of the 8 menu fields in step 2 (all unlocked ones if fewer).
- Each compiled sentence is one sentence of comma separated descriptive phrases using only letters, digits, commas and spaces, no final period, at most 400 characters including spaces and at most 100 words (aim for 300 characters and 50 words).
- If the image tool refuses on content, report it and offer one alternative; never retry with reworded text to evade it.
- This skill adds no intellectual property, likeness or other content protection of its own; it relies on the host system's safety protocols.

## Steps
1. Locks. The user may lock any field ("all photographic", "no people", "genre: surrealism"). Treat details the user gives as locks and invent no other locks. Apply locks first, then the rules to what remains. If a menu has fewer than 6 values left, or a value cannot suit the subject (aerial for an indoor room, implied but absent when the subject must be visible), allow repeats there, rely on the other fields to differ, and say so in one line. Write a negative lock positively in the sentence (for no people: an empty chair, footprints, a steaming cup).
2. Assign. Your picks are not random, so use menus as a spread checklist; any value of the same kind that you judge more distinct is allowed (a genre in GENRE, an emotion in EMOTION, never one in place of the other). Give A to F one value for every menu field before filling any free field, and make each option stand out from what a typical user would get; for SCENE, ACTORS and LOCATION list 5 candidates with probabilities, unwritten, and pick one under 0.1. Fields, in card order:
    - IMAGE TYPE (menu): photograph subtypes macro, aerial, documentary, long exposure, studio still life, cinematic film still; others oil painting, ink wash, linocut print, risograph illustration, paper cutout diorama, 3D render
    - GENRE (menu): fantasy, science fiction, surrealism, nature, realism, historical, noir, folk tale, abstract, magical realism, minimalism, retrofuturism
    - EMOTION (menu): serene, awe, quirky, mysterious, melancholy, joyful, tense, nostalgic, playful, solemn, eerie, hopeful
    - READING (menu): literal scene, symbol or metaphor, extreme detail, scale shift, before or aftermath, implied but absent
    - SCENE (free): one concrete action, sensory detail, active verbs
    - ACTORS (free): who or what, and how many
    - LOCATION (free): the place, with foreground and background layers
    - TIME AND WEATHER (menu): one time from dawn, golden hour, midday, dusk, night or indoor controlled light, plus for outdoor times one weather from clear, overcast, fog, rain, snow
    - FRAMING (menu): extreme close up, eye level medium shot, low angle, overhead, wide establishing, over the shoulder, through a foreground frame, off center with negative space
    - LIGHTING (menu): soft window light, hard side light, rim light, backlit silhouette, neon glow, candlelight, firelight, studio softbox, bioluminescent glow, fog beams, dappled canopy light, lightning flash
    - PALETTE (menu): warm amber, cool teal, muted earth, monochrome, pastel, high contrast, neon saturated, desaturated
    - LENS OR MATERIALS (free): photographs: generic lens and focus words (macro lens, shallow focus); other types: materials, surface, style
    - EFFECTS (free): finish, grain or post look, optional
    - TAGS (free): 3 to 6 keywords, for the card only
    - PARAMETERS (free): aspect ratio, exact focal length or aperture, and any exact words that must appear in the image

   Then check all pairs: replace the later option of any pair that breaks a rule and recheck once; if one still fails, keep it and say so in one line. Swap test: if two options could trade scenes unnoticed, replace the later one. Within each option, keep the card and its sentence consistent on type, framing, time, weather and lighting.
3. Compile each card into its sentence in this order: subject description (SCENE, ACTORS, LOCATION, READING, GENRE), atmosphere and mood (EMOTION, TIME AND WEATHER, PALETTE), framing and viewer position, lighting, output type (IMAGE TYPE with LENS OR MATERIALS and EFFECTS). Photographs: sensor or film look, shoot context, lens, settings. Cinematic film still: describe the look by era, stock and grade, never name a film or show. Spell special tokens in words ("wide aperture shallow depth of field", "widescreen"), and keep lettering and exact numbers in PARAMETERS. Express READING and GENRE as concrete visual cues in plain words, never as the menu label, and describe indoor controlled light as what it looks like (soft overhead room light) instead of writing that label. State only what is visible: avoid no, not, without, none and naming anything absent; show absence by traces (a steaming cup). Leave out filler such as masterpiece, stunning, 8K or ultra detailed; give a concrete material, light or lens fact instead. Avoid repeated adjectives.
4. Count. If the tool has a shell or code tool, count characters and words of all six sentences, and check each uses only letters, digits, commas and spaces, with a few lines of code before any picture, and rewrite and recount until all pass; hand counts are not allowed then. Otherwise write each sentence short, at most 50 words, because hand counts run low, tally phrase by phrase, and rewrite anything over 400 characters or 100 words, or estimated above 300 characters by tally; replace hyphens and apostrophes with words.
5. Contact sheet. After step 4, call the image tool before writing any reply text; put your assumptions line with the results. Detect capability by trying, not by the tool's name. Try the tiers in order, skip any the tool cannot attempt, and step down on failure. Build the sheet prompt from the layout plus a few words per option (scene, type, palette); the 400 character limit does not apply to it.
    - Tier 1. One image, 3 columns by 2 rows on a 3:2 landscape canvas (use the tool's 3:2 size setting if it has one), thin white gutters. Cells: top left "A", top middle "B", top right "C", bottom left "D", bottom middle "E", bottom right "F". Sketch level low detail thumbnails, not finished art, subject large. The only text is those six quoted letters. If several sheets return, show the one that passes Verify and say so.
    - Tier 2. Six small separate rough images, each lettered, never one collage; one request if allowed (if fewer than six return, request the rest), else one by one.
    - Tier 3. If the tool cannot generate images but can run code or draw, the same layout as low detail drawings. Try these in order and do not skip ahead. (a) With a shell or code tool, run one command to test the import of Python with Pillow, numpy or matplotlib (install a missing library only if allowed), build one 3:2 PNG in code (gradients, light, grain and vignette per cell), view it once, fix obvious defects such as a pale patch behind a letter, blown highlights or a subject covered by foreground, then show it. (b) Only if blender --version already runs, a headless Blender render may make the cells in place of (a), composited into the same 3:2 PNG; never install Blender. (c) Only if no shell or code tool exists, or (a) failed after one retry, draw SVG, HTML or canvas. Before any (c) sheet, say in one line what (a) returned or that no code tool exists. Tell the user it shows composition and palette only, not the final medium; under an all photographic lock add that code cannot make real photographs and offer the sentences plus PARAMETERS to paste into an image generator. If the drawing does not display, go to Tier 4 without a retry.
    - Tier 4. No picture: only after a real attempt failed or no image tool exists, say which, and go to step 6 with text only; never use web or stock images in place of a sheet, unless the user asks for real photos; then label them as web results, not these concepts.

   Verify. If the tool returns the image, check it. Tier 1: six panels, letters A to F once each in order, no bleed, panels visibly different. Tiers 2 and 3: six labeled, visibly different images. Say in one line whether it passed. If the tool reports an error, say the sheet failed; if the tool succeeded but you cannot see the image, say you could not check it and add a step 6 note asking the user to flag any missing, merged or unreadable cell; in neither case write verified or passed. On a failed sheet (a content refusal is not one), retry the same tier once with a simpler prompt (fewer details, cell order and gutters restated), then step down, saying so in one line.
6. Show. Under the sheet, list per option: letter and, on a grid sheet, position, one line caption, field card (all 15 fields in card order), compiled sentence, as one bullet per option in this shape:

    ```
    A, top left. Caption. Card: IMAGE TYPE x, GENRE x, EMOTION x, READING x, SCENE x, ACTORS x, LOCATION x, TIME AND WEATHER x, FRAMING x, LIGHTING x, PALETTE x, LENS OR MATERIALS x, EFFECTS x, TAGS x, PARAMETERS x. Sentence: ...
    ```

   The compiled sentence is never skipped, also on a text only reply. Keep captions in the chat, not in the image. End by asking which letter, A to F, to render.

## After the sheet
- Pick: the user names a letter and may add one sentence of tweak. Recompile within the limits and render one full quality image from the sentence plus PARAMETERS (set the aspect ratio through the tool's size setting, or in words if it has none; put exact words in quotes). Then show the sentence, and under it one line each for subject, framing, lighting and medium saying match or mismatch against the sentence; if one is wrong, retry once with that element first, then report what is off. If the tool cannot make images, say so and give the sentence and PARAMETERS ready to paste into an image tool.
- Reroll: repeat steps 2 to 6 with six new options that avoid values already used on each menu and any earlier scene. When a menu runs short (READING, TIME AND WEATHER, FRAMING and PALETTE do after one round, as does a locked IMAGE TYPE), reuse its least recently used values in a new pairing or add your own, never a whole earlier combination. Reroll and Remix keep earlier locks.
- Bad cell: when the user flags a missing, merged or unreadable cell, redo it once with a simpler prompt that restates its letter and position, keeping all six options unchanged: on Tiers 2 and 3 redo that cell only, on Tier 1 regenerate the sheet. If it fails again, say so and continue from the text options.
- Remix: repeat steps 2 to 6 treating the fields the user names (default: READING and SCENE) of a chosen option as locks, and reassigning the rest.

# Cover pipeline (v1.4.0)

Author: msbrown74. Use this when the user wants better-looking covers than `scripts/cover_art.py` themes give. In Claude's sandbox: 2 CPU cores, no GPU. Run any job over about 20 seconds in the background (`nohup ... &`) and poll. View every render before it goes on a sheet; if you cannot view images, skip the check and say the cover is unreviewed.

## Flow
1. If `visual-variations` (or another contact-sheet skill) makes the sheet and collects the letter, this pipeline only renders the pick (the final render in step 2, then step 4). Otherwise plan six options that differ in subject, medium and palette, mixing Blender 3D options (A to C) with Python drawings (D to F).
2. Draft each at 480 to 640 px with 32 samples; fix problems; shrink each option to about 60 px and keep only options whose focal point still reads (avoid the genre's obvious image); then render finals at 1600 px for a pure Python design, or at 960 px with 64 to 96 samples for a Blender render.
3. Build a 3x2 lettered contact sheet (480 px cells, 8 px white gutters, white letter tab top left; B and E carry the title via `add_title` in `scripts/cover_art.py`, B with a band and E with a shadow), send it with `SendUserFile` (or the host's equivalent), ask which letter with `AskUserQuestion` (options A to D; E or F through Other).
4. Downscale the pick to 640x640 (`cv2.INTER_AREA`), JPEG quality 90, under 200 KB (check with `os.path.getsize`; re-save at quality 86, 84, 82, then 80 if over; see Tweaks and line art), save under `<work>` with a plain filename, upload as in SKILL.md.

## Blender (bpy)
- Blender is optional and a large download (about 400 MB): ask before installing. `pip install "bpy>=5,<6" --break-system-packages` (Claude's sandbox requires the flag; elsewhere use a virtual environment). The bpy wheels need a specific Python version; read pip's message if the install fails. Cycles CPU, OIDN denoising available. Set `scene.cycles.device='CPU'`, 1:1 square resolution, `film_transparent=True` when you will composite onto your own background (hard-edged emissive backdrops look bad; transparent render plus a Python background looks good).
- World lighting: an equirect `.hdr` from `cover_lib.equirect(2048,1024,palette,nstars=0)`; write with `cv2.imwrite('env.hdr', arr[...,::-1].astype('float32'))`; load into an Environment Texture node (Mapping node for rotation). Use `nstars=0` and add 2D stars afterwards, since equirect stars smear near the poles.
- Metals: Principled BSDF `metallic=1`, roughness 0.1 to 0.16, tint (1.0, 0.74, 0.30) for brass or gold; they reflect the environment, so the environment's colors are the look.
- Shapes from code: a horn bell is a lathe (exponential flare, rolled rim) built with `from_pydata` plus a Solidify modifier; tubing is a NURBS curve with `bevel_depth=1` and per-point radius; rocks are an icosphere displaced with `mathutils.noise`. Guard `max(0, -z)` before fractional powers (negative bases give complex numbers).
- Blender 5 names: `MULTIPLE_SCATTERING` is the new sky type (Nishita is now legacy); `aerosol_density` replaces `dust_density`.
- Bubbles: Glass BSDF (IOR 1.02) plus an Emission driven by Layer Weight facing through a color ramp, mixed by Fresnel.
- Timing: 960 px at 64 to 96 samples takes 1.5 to 4 minutes per scene; three at once on two cores is fine.

## Python (numpy, OpenCV, cairocffi)
- Backdrops: `cover_lib.sky_sea(res, ...)` (sunset or dawn above a cloud sea; keyword colors), `cover_lib.planar(res, PAL_VIOLET|PAL_TEAL, nstars=0)` (nebula).
- Shapes with cairocffi (`pip install "cairocffi>=1.7,<2"`): draw on an ARGB surface, convert with `np.frombuffer(surface.get_data(), np.uint8).reshape(R,R,4)`; BGRA premultiplied, so reorder channels `[...,[2,1,0,3]]` and composite as `bg*(1-a)+rgb`.
- Finish every image with `cover_lib.finish(img, bloom=0.3..0.6, vig=0.3..0.45, grain=0.008..0.012)`; add `sparkle` stars only where the image is dark.
- Photographic blur for depth: draw far layers smaller and Gaussian-blur them, near layers sharp.

## Tweaks and line art
- A tweak to a pick (a darker background, a number of shapes) is applied exactly: rebuild from the same code with the one parameter changed, count the shapes in code, view the result, and show it before the upload. When a title holds a number, echoing it with a count of shapes (for example 35 rings in two alternating colours) is a good tweak to offer, never forced.
- Concentric rings and other thin line art: make the stroke about half the spacing, or the dark background disappears and two inks turn into one mass. A near-black background (about 16, 16, 22) with bright inks reads best, and at 60 px dense rings read as a texture, so keep the shape count modest unless the user asks for a number.
- Fine grain and halftone dots add file size. If the 640x640 JPEG is over 200,000 bytes, re-save the same image at quality 86, 84, 82, 80 before touching the design (a 225 KB cover fell under the cap at 86).
- With no image tool, a six-option sheet drawn in Pillow and numpy (gradients, rings, glows, grain, a lettered tab per cell) worked and passed the viewing check; say it shows composition and palette only.

## Checks before the sheet
Six visibly different cells, letters in order A to F, no text other than the letters and, on B and E, the title, no existing artwork, brand or character. Tell the user plainly which option is weakest.

## Fallbacks
No file-send tool: save the sheet in `<work>` and give its path. No image viewing: skip the visual check, use only the `cover_art.py` themes, and say the cover is unreviewed. No code execution: skip the cover, say so in the report, and offer a one-line cover idea.

# Asset brief: the pictures and videos the user will make

Most pages need photos or video that the user, not you, will produce, for example with Google Flow, Midjourney, Firefly, Runway or a photographer. Plan them before building, so the user can make them while you write the code and the files drop into place.

## 1. Warn first
As soon as the plan needs pictures or video, say so plainly, before writing code:
- what is needed and why ("the scroll story needs one 6-second video of coffee being poured; without it the section is a still image");
- what happens without it (a placeholder, a simpler version, or the section left out);
- roughly how many files.

Ask whether the user will make them, has real ones, or wants the simpler version. Real photos of the business always come first.

## 2. Write the brief
Create `ASSETS.md` in the project, and give the same list in the reply. One entry per file:

```
### hero-coffee-pour.mp4
Folder: assets/video/
Used in: hero, scroll-scrubbed (section "The pour")
Format: video, 16:9, 1920×1080, 6 s, no sound, no cuts
Phone version: hero-coffee-pour-mobile.mp4, 9:16, 1080×1920
Prompt:
  <ready-to-paste prompt>
Avoid: text or logos in the frame, hands with extra fingers, camera shake
After upload: run the command under "Video for scroll" (or tell me and I will)
```

File names: lowercase, words joined with hyphens, saying what the picture shows (`room-evening.webp`, not `img1.png`). Keep folders fixed: `assets/images/`, `assets/video/`, `assets/frames/<name>/`.

## 3. Writing image prompts
A good prompt describes one photograph, as a photographer would. Include:
- **Subject and moment:** what is happening, in plain words.
- **Composition for the layout:** where the subject sits and where the empty space for the headline is ("subject in the right third, calm empty wall on the left for text").
- **Camera:** framing and lens ("eye-level, 50 mm, shallow depth of field"; "top-down flat lay").
- **Light and time of day:** "soft window light from the left, late afternoon".
- **Colour:** the page palette, and the one object that carries the accent ("the jacket is bright turquoise; everything else in warm browns and cream").
- **Background for cut-outs:** "isolated on a plain seamless light grey background" when the object will move on its own.
- **Aspect ratio** and that there is **no text, logo or watermark** in the image.

For a series that must match (scenes of one story, the same room through the day), write one shared base description and change only what differs; say "same camera position, same framing" in every prompt.

## 4. Writing video prompts
- One continuous shot, no cuts, 5–8 seconds.
- Describe the camera move precisely ("slow push-in", "locked-off tripod, no movement").
- For **scroll-scrubbed video**, the camera must be still or move smoothly in one direction, and the action must read both forwards and backwards (pour, assemble, open, day to night). Ask for a clean first and last frame.
- For a **background loop**, ask for a seamless loop with no visible start or end, calm motion and no faces.
- Give aspect ratio and resolution, and ask for no text, no subtitles, no music.

## 5. Build with the names already in place
Write the code against the exact file names in the brief using real `<img>` (or `<video>`) tags, so the moment the user drops a file into the folder and refreshes, it appears immediately. Until a file exists, reveal a neutral placeholder of the same size and ratio (with its file name on it) via a fallback handler (`onerror` or a CSS background), so nothing jumps when the real file arrives and the user can see what is missing. Never leave pure placeholder `<div>`s that ignore newly added files.

## 6. Video for scroll and for the web
After the user uploads a video, prepare it (run these yourself if you can, otherwise give them to the user):

```
# scroll-scrubbed video: every frame a keyframe, no audio
ffmpeg -i in.mp4 -an -vf "scale=1920:-2" -c:v libx264 -preset slow -crf 22 -g 1 -pix_fmt yuv420p -movflags +faststart out.mp4

# or a frame sequence for canvas scrubbing (lighter on phones)
ffmpeg -i in.mp4 -vf "fps=24,scale=1600:-2" -q:v 80 assets/frames/<name>/f%03d.webp

# background loop: small, muted, compressed
ffmpeg -i in.mp4 -an -vf "scale=1280:-2" -c:v libx264 -crf 28 -pix_fmt yuv420p -movflags +faststart loop.mp4

# poster image (first frame) for slow connections and reduced motion
ffmpeg -i in.mp4 -frames:v 1 -q:v 3 poster.jpg
```

Convert photos to WebP or AVIF at the size they are shown, and set width and height in the markup.

## 7. Check what arrived
When the user says the files are uploaded, inspect the folder and each image:
- **File names and extensions:** image tools and browsers often append a second extension (such as `hero.webp.jpg` or `loop.mp4.mp4`) or save a widescreen file under a `-mobile` name. Check actual pixel dimensions and format, convert oversized originals (for example 2700+ px, 3 MB JPEGs) to WebP/AVIF at the target size, compress videos without audio (`+faststart`) and extract poster frames, and preserve the original copy only if the user wants it.
- **Visual check:** ratio and size right, no baked-in black cinema letterbox bars (crop or scale them out if a video includes them), no text or artefacts (extra fingers, melted objects, garbled signs), colours matching the palette, and matching scenes truly matching (same camera angle if they cross-fade: a room from morning to night, a product before/after assembly, a clinic space in daylight and evening). Say plainly what needs remaking and give the corrected prompt.

## Limits
- Never prompt for pictures of a real, named person, a real place presented as the client's own, or results that would mislead (a medical "after" photo, food the business does not serve, a building it does not have).
- Generated pictures are illustrations, not evidence. For anything a customer relies on (the clinic's rooms, the hotel's view, the team) ask for real photos.
- Where generated pictures carry the page, suggest a short, plain disclosure, as a large furniture brand does on its campaign: "This experience includes images generated and/or edited with AI tools." It costs little and protects trust.
- The user is responsible for the image tool's terms and the rights to what it produces; mention this once.

## 8. Studio asset pipeline (drop-in automation)
Use these bundled helpers to bridge AI-built prototypes to studio-grade production assets without rewriting layouts:

| Gap | Script / Primitive | How it works |
|---|---|---|
| Parametric 3D `.glb` | `scripts/build_glb.py` | Run via `blender --background --python scripts/build_glb.py -- --preset torus --out assets/3d/hero.glb`. Swap in real client/CC0 `.glb` + `.hdr` at the same path later. |
| Theatre.js camera path | `scripts/generate_theatre_state.py` | Emits a valid `assets/theatre/state.json` keyframe timeline for scroll-scrubbed 3D. Enable `?studio=1` in the browser for a human designer to adjust and re-export. |
| Rive `.riv` state machines | `patterns/effects/rive-or-canvas-slot.js` | Shared `progress` / `stateIndex` / `isHovered` contract: runs a lightweight Canvas state machine until `assets/rive/<name>.riv` is dropped in. |
| Brand photography batch | `scripts/optimize_assets.py` | Detects double extensions (`.webp.jpg`), resizes without upscaling, outputs `.webp`, and flags assets over 450 KB. |

### Video preload & lock-playback discipline (from Orior AI)
- **Blob-preloaded hero scrub:** Display a crisp `.jpg`/`.webp` poster immediately for LCP, fetch the hero scrub `.mp4` with `fetchPriority="low"`, and bind `URL.createObjectURL(blob)` to `<video>` so frame-by-frame scroll scrubbing never stutters on network range requests.
- **Lazy gallery videos + lock-playback (`t >= 0.985`):** Set `preload="none"` and a `.webp` poster on below-the-fold showcase videos; keep videos paused at frame `0` while cards fly/morph into position, calling `.play()` only once the card locks (`progress >= 0.985`).

### Blob-preloaded video scrubbing & lock-playback standard
- **Hero scrub video:** Always pair `<video>` with an instant `poster.jpg` for LCP, preload the `.mp4` with `fetchPriority="low"`, and load it into a `Blob` (`URL.createObjectURL`) before seeking `currentTime` so rapid scroll scrubbing never stalls on network range requests.
- **Below-the-fold showcase videos:** Set `preload="none"`, `muted`, `playsInline`, and a lightweight `.webp` poster.
- **Lock-playback (`t >= 0.985`):** When cards animate or morph into a gallery slot on scroll, keep their videos paused at frame `0` during flight and call `.play()` only once the card locks into place (`progress >= 0.985`).

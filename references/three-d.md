# 3D and WebGL on the page: techniques that hold up

How award-winning sites make a page feel like a space. Each technique says what the visitor sees, how it is built and when to use it. Read `motion-craft.md` section 7 (Big worlds) for the overall structure first, and `living-background.md` for a 2D scene that only feels 3D.

## One space under every page
- **What the visitor sees:** a slow fog, mist or field of light behind the whole site that never reloads; sections, cases and even page changes happen inside it.
- **How:** one fixed full-screen canvas at a negative z-index, pointer-events none, rendered by a fragment shader (layered noise, fbm). Render it at a **low resolution and let CSS stretch it** (a measured site drew its mist at 421×200 and showed it at 1532×674): fog has no sharp detail, so this costs almost nothing and looks the same. Keep it outside the page router so it survives navigation.
- **Texture on top:** a CSS scanline layer, `repeating-linear-gradient(rgba(0,0,0,.13) 0, transparent 1.5px, rgba(0,0,0,.13) 3px)`, slowly scrolled with a keyframe, makes the whole site read as one screen or hologram.
- **Use when:** studios, tech, music, games, events, anything with a mood. Pick the colour of the fog from the brand (deep teal, smoke, warm dust).

## The first screen as an instrument
- A thin circle and corner dots frame the reel; a horizontal line with **live readouts** (coordinates in degrees that change with the pointer, the reel length "01:16 SEC") in a small mono typeface.
- The big word in the corner changes (innovate → discover → build), each new word decoding from random characters (text scramble, ≈0.6 s).
- **Why it works:** the HUD details make a flat page feel like a camera or a cockpit, without any model. Cheap: DOM and CSS only, numbers updated on pointermove.

## A reel that grows out of the page
- A small video strip sits in the middle of the first screen. On scroll it grows to a full-width rounded card.
- While it grows, a shader shows it **blurred, colour-split and zoomed radially**, and it sharpens into the real video as it settles. The blur hides the low quality of the preview and makes the growth feel like focusing a lens.
- Build: one plane in WebGL with the video as a texture; scroll progress drives scale, blur strength and RGB offset together on one timeline.

## Cards that fly through depth
- Screenshots of past work fly in from far away along a **curved path (an arc or helix)** around one centred headline ("Eight years of work for ambitious brands"), the near ones large and sharp, the far ones small and faded.
- Build: planes in a three.js scene, positions on a curve parameterised by scroll; fade with distance (fog). The headline stays in the DOM, centred and readable.
- **Use for:** a portfolio, a client wall, a product range, a timeline of years.

## Cards that behave like screens
- Each case card is a WebGL plane, not an img. Scrolling fast **bends** it like a curved screen (barrel distortion that grows with scroll speed and relaxes to flat when still).
- On hover the card plays a short slideshow of the project (the hero, then the site in a browser frame, then a detail).
- The project title under the card decodes from random characters the first time it appears.
- Keep the real link, title and alt text in the DOM above the canvas, so the card stays clickable and readable without WebGL.

## A logo as a window
- A large client mark cut out of a white field, with the project video playing through the shape (and a lens-like bulge in the centre). Build with an SVG mask or a shader that uses the logo as alpha.

## Words lit by scroll
- A list of lines ("Sold-out global events seen by millions / Brands launching… / Game studios…"): the line in the centre of the screen is white and the others are dim grey.
- A paragraph where only the key words are white and the connecting words stay at 50% grey ("Recognised by **Awwwards, CSS Design Awards** for **rigour, taste, and the patience** to get the details **right**").

## Sound, offered
- A round sound button with a small animated waveform sits beside the menu button the whole time; nothing plays until the visitor presses it (Howler.js for playback).

## One product that travels through the page
- **What the visitor sees:** a single photoreal product (a drink bottle) that moves, turns and changes size from section to section as the visitor scrolls, passing in front of the headlines, with a soft shadow on the "paper" under it.
- **How:** one fixed, full-screen, transparent canvas **above** the DOM (z-index over the text, `pointer-events: none`, so links still work). One `.glb` model and one studio environment map (`.exr` or `.hdr`) for the reflections on glass and metal. Each section sets a target position, rotation and scale; scroll progress blends between them.
- **Why it works:** the product is the hero object of every section, so the page needs no other pictures. The type can be loud (heavy rounded capitals, one brand colour) because the 3D object carries the realism.
- **Around it:** the layout grid drawn as thin coloured lines across the page; stickers and badges that pop in; ratings drawn as rows of tiny product icons (umami 4 of 4, sweetness 1 of 4) instead of stars or bars.
- **Use for:** any one-product brand (drink, cosmetic, watch, headphones, a tool).

## A catalogue of many products from one model
- **What the visitor sees:** sixteen CD cases in glass, shown in two views of the same objects: a **wave** arching over a year timeline, and a **shelf** of spines; the chosen item is centred with a handwritten label on a leader line; clicking opens it alone, to drag and rotate 360° and open the lid.
- **How:** one shared case model and one disc model; only the texture changes per item (a cover image and a disc image in `.webp`). This keeps the download small however many products there are. An HDR studio map gives the glass its reflections. Each opened item has its own address (`/disc/<name>`), with Back to the archive.
- **Loader:** a wireframe line drawing of the product with a large percentage counter.
- **Labels:** a short handwritten note on a thin line pointing to a spot on the model ("Drag to rotate 360°", "Open the lid"); a mono line for facts (number of tracks, length, catalogue code); the item name in very large sans type at the bottom left; previous and next arrows at the bottom right.
- **Use for:** books, records, perfumes, shoes, wine, packaged goods, any range whose items share one shape.

## Measured stack (one example, 2026)
- Studio with a mist: Nuxt (Vue), three.js r185, Lenis smooth scroll, Howler for sound; one typeface family with a mono cut (Roobert and Roobert Mono). Hover 0.3 s on cubic-bezier(0.33, 1, 0.68, 1); large moves 1.1 s on cubic-bezier(0.22, 1, 0.36, 1).
- Drink with a travelling bottle: Next.js, React Three Fiber, three.js r186, Lenis; one `bottle.glb` and one `studio.exr`; easing cubic-bezier(0.2, 0.8, 0.2, 1) 0.55 s for entrances and cubic-bezier(0.7, 0, 0.2, 1) 0.55–0.7 s for moves.
- CD archive: React Three Fiber, three.js r181; `cd-jewel-case.glb`, `cd-disc.glb`, `cd-studio.hdr` and one image per item; fonts Switzer (sans), Instrument Serif (italic accents), Geist Mono (facts), Caveat (handwritten labels).
- Most 3D winners in late 2026 use React Three Fiber or plain three.js. Pick by the project's framework, not by fashion.

## Rules for every 3D page
- The DOM holds all text, links and the menu; WebGL only draws. Without WebGL, or with reduced motion, show still images and a static dark background.
- Render soft things (fog, blur, glow) at low resolution; cap the pixel ratio at 2; pause when the tab is hidden or the canvas is out of view.
- One shared renderer for many cards where possible; dozens of separate WebGL contexts hit the browser's limit (about 16) and some stop drawing.
- On phones, keep the fog and the HUD, and drop bending cards and flying planes to plain images.

## Focus + Context spatial lens (Voronoi / fisheye catalogues)
- For exploratory catalogues with hundreds or thousands of visual items (films, music archives, exhibitions, design collections), replace paginated grids with a single full-`100dvh` WebGL canvas (`fixed inset-x-0 top-0 h-dvh w-screen`) where the focused item swells cleanly under the pointer/lens while neighbouring items compress around it (e.g. `nothing-to-watch.port80.ch` using Voroforce + GLSL shaders).
- **Content IS the colour:** Keep the canvas `#0A0A0A` (or a muted neutral like `#AFA397`) and typography completely utilitarian (`DM Sans` + system monospace) with zero decorative brand accents so the artwork carries all colour.
- Use iOS-like sheet easing (`cubic-bezier(0.32, 0.72, 0, 1)`) for detail drawers, and reserve this tier strictly for discovery—never for urgent transactional pages (clinics, quick pricing, bookings).

## Metaphor-driven 3D & light-weight monumentality (scientific / deep-tech)
- Build 3D scenes only when the geometry directly embodies the brand's thesis (e.g. `topology.vc` using a morphing topological point-cloud manifold to illustrate dimension reduction).
- Author camera choreography as a continuous **scroll-scrubbed timeline** (e.g. Theatre.js `state.json` or smooth interpolated morph weights between torus, wave sheet, and sphere) paired with **Lenis** inertia and custom eases (`cubic-bezier(0.65, 0, 0.35, 1)`).
- Pair the living dark canvas (`#151515`) with **zero-neon mineral neutrals** (`#E4E2D8` warm chalk, `#A7B4BA` slate) and **Light-weight (300) monumental display type** (`100–160 px`) anchored by `Space Mono` indices.
- Always ship a graceful 2D Canvas 3D-projected fallback when WebGL is unavailable, plus explicit `prefers-reduced-motion` safety.

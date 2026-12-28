# Motion craft: building animation that holds up

How to plan, structure and harden motion so it feels intentional and never breaks the page. Distilled from Codrops tutorials and case studies (2026): kinetic type on scroll, SVG mask transitions, sticky grid scroll, an architecture studio landing page, async page transitions, an agency site built as one WebGL world, a memorial book turned into a site, and a guide to animating with agent skills.

## 1. Write a motion brief first
Before animating anything, choose a personality and write it in the project as `MOTION.md`, so every later step follows it instead of being re-decided.

| Personality | In plain words | Technical |
|---|---|---|
| Press: precise, decisive | Type lands like it was stamped. Fast, sure, no wobble. | Entrances 0.3–0.5 s, sharp ease-out, no overshoot, tight staggers. Exits faster than entrances. |
| Kinetic poster: bold, a little bounce | The type is alive: letters stretch, swell, settle. | Slight overshoot, springy settles; variable-font width and weight axes do much of the work. |
| Gallery: calm, curated | Quiet, slow reveals, like walking into a museum room. | 0.8–1.2 s, smooth ease-in-out, long staggers, mostly fades and masks. |

Less is usually more. People do not want scroll animation on a banking site; expressive motion belongs to stories, brands and play.

## 2. Every animated element has three states
Intro → settled (still, or a small ambient loop) → outro (when leaving the page). Elements that persist across pages (the header) have an intro on first load only and no outro.

Plan with the user first ("ask me anything unclear"), then build from one clear brief.

## 3. Hardening checklist
- No flash of unstyled content: keep the hero hidden until its animation is ready, but show it anyway after a short deadline if JavaScript is slow or blocked. Nobody gets a blank page.
- Load fonts before splitting text into letters, so nothing jumps when the real font arrives.
- Words that change width while animating hold their space, so the line never reflows.
- No overshoot on anything near the page edge; it causes sideways scrolling.
- Clicking a link mid-intro, double-clicking and the back button all behave; the back button skips the outro.
- Reduced motion: show the settled state; no splitting, no loops.
- Ambient loops pause when off screen, and have a visible pause control whose choice is remembered.
- Keep real HTML text for everything that is read; animation acts on it, never replaces it.

## 4. Scroll choreography
- **Scroll is time, the scene stays still.** Make a tall section (its height sets how long the scene lasts: 200–425 viewport heights) with a sticky or fixed inner stage. Map scroll progress to phases, for example 0–45% the grid enters, 45–90% it opens, 90–95% the text and button settle, 95–100% rest. Think in states, not effects.
- **Reading pace.** Show a few words at a time, at the speed you would read them aloud; give each its own step of scroll distance.
- **Overlap steps** so the next one starts before the previous ends; it removes dead scroll.
- **Smooth trailing.** Tie animation to scroll with a little lag (a scrub of about 1–2.5 s) so it keeps easing after the visitor stops.
- **Secondary motion** gives life: a background grid moving at another pace, ghost copies of letters trailing behind in the accent colours.
- **Mobile heights:** use large and small viewport units (lvh, svh) so the stage does not jump when the browser bar shows or hides.
- **Fluid scale:** setting the root size from the viewport width (1 rem = 1 px at the design width of 1440 px) keeps a composed layout proportional across screens; still check text sizes on phones.

## 5. Masks and reveals
- Full-screen image changes through masks: horizontal blinds opening from the centre line, a grid of squares, stripes. Use an SVG mask over the image with a 0–100 coordinate system so it scales; let shapes overlap by a hair to avoid 1 px gaps; show progress as thin segmented bars.
- Let the typeface suggest the effect: a pixel-like mono typeface leads to pixel transitions between sections and images that resolve from blocks.

## 6. Page transitions
- The calm default is a short crossfade. The better one lets the old and new page coexist for a moment: clone the page container, put the new content in, animate both (old out, new in), then remove the old.
- Give each page a name so different routes can have different transitions.
- Keep the URL, the back button and focus correct: move focus to the new page's main heading.

## 7. Big worlds (WebGL)
- Split the work: the DOM holds structure, text, links and everything search engines and screen readers need (prerender it); WebGL holds motion, light and the journeys between places.
- Show the loader once per visit; after that, move between pages with camera flights instead of loading screens.
- Frame the camera around the interface: if a form covers the right half, aim the scene into the left half.
- Choose technology by the devices visitors really use: one studio prototyped on WebGPU and rebuilt on WebGL because support was not wide enough for client devices.
- Sequence intro screens on one master timeline, each starting when the previous ends, with enough pause to read.

## 8. Purpose over spectacle
"People don't remember websites, they remember how it made them feel": decide the feeling first, then the effects. For serious subjects (a memorial to the disappeared), every interaction should bring the visitor closer to a person: choose where to start, search by name, open a story with text and audio, give each story its own address.

## Further reading for agents
Codrops demos and tutorials; the official GSAP agent skills; collections of animation guidelines for agents (for example Emil Kowalski's skills, Vercel's Web Interface Guidelines). Read them for ideas; do not install anything into the user's project without asking.

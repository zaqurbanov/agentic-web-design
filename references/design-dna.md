# Design DNA: how to study a reference

When the user shows a website, screenshot or video as a reference, do not just describe it. Take it apart and record its Design DNA in the six areas below, with measured numbers wherever the source allows. For a live site, read computed styles in a browser; for a video, extract frames densely (about 10 per second) around transitions.

## A. Layout and space
- Vertical space between sections (often 120–180 px on desktop for premium work) and the container's maximum width.
- Grid: 12 columns, bento grid, or asymmetric placement, and where each is used.
- How many main messages one screen height (100vh) carries.
- The eye's path: F-pattern, Z-pattern or a single centred focus.

## B. Typography
- The pairing: display face (serif, geometric or grotesk sans) and text face.
- Size contrast between H1 and body (for example 64–80 px against 16 px; award sites go up to 150–280 px).
- Tracking and leading: large headings tightened (−0.03 to −0.05em, more on very large sans), heading line height about 0.85–1.15, body 1.5–1.6 (up to 1.75 in luxury).
- Text contrast in steps: primary, secondary and muted text as distinct tones or opacities instead of pure #000 or #FFF.

## C. Colour, surfaces and depth
- 60-30-10 balance: background, surface (cards, panels), accent.
- Borders: fine 1 px semi-transparent lines (rgba(255,255,255,0.08) on dark, rgba(0,0,0,0.06) on light) instead of heavy shadows.
- Texture and light: soft radial gradients, subtle grain or noise, glass effects, layered soft shadows; note how much, and where.

## D. Motion and physics
Give this the most attention in videos.
- Easing: no linear movement; a strong ease-out such as cubic-bezier(0.16, 1, 0.3, 1) or cubic-bezier(0.22, 1, 0.36, 1), or spring physics. Is one curve used everywhere?
- Stagger: items entering one after another, usually 40–120 ms apart.
- Scroll: parallax, sticky sections, scale and opacity tied to scroll, panels sliding over panels, smooth scrolling.
- Hover and click: border lighting up, text sliding, slight transform, magnetic pull towards the cursor.
- Durations of hover, reveal and scene changes.

## E. UI craft and polish
- Nested radius: an outer container with radius R and padding P gives the inner element radius R − P (24 px − 8 px = 16 px).
- Icons share one stroke width; images share aspect ratios and colour treatment.
- Header behaviour on scroll (blur, shrink, hide and return) and how the footer is balanced.

## F. Flow and storytelling
The order of persuasion, for example: strong hero with a visual → social proof → product shown visually → interactive features → value or pricing → clear call to action. Note where the reference departs from this and why it works.

## Record each reference in this format

```
### <site or video> — <one-line description>
Aesthetic / vibe: e.g. Dark SaaS futuristic, Swiss minimalist, editorial luxury
Grid & spacing tokens: section padding, container max-width, gap, grid type
Typography tokens: faces, H1/body sizes and ratio, tracking, leading
Colour & surface tokens: background, surface, border, accent (with hex)
Motion rules: easing, durations, stagger, hover, scroll effects
Three details that make it premium: concrete and technical
Worth taking for the skill: what is reusable; what to avoid
```

Then add what is reusable to the right reference file, so the skill keeps the lesson and not only the description. Add the card itself to `dna-library.md`, which already holds measured cards for the references studied so far.

## Anti-patterns: never
1. Default purple-to-blue gradients and harsh neon shadows everywhere.
2. Every section filled with the same three-column cards (icon, heading, three lines).
3. Emoji used as design elements.
4. Long, tiring, meaningless animation on every element; motion should guide attention, not pull it away.
5. Pure #000 body text, or text with weak contrast.
6. Cramming everything into one screen instead of giving it room.

## Measuring a live site safely
- Read canvas size, position, blend mode and opacity, but never call `getContext()` on a site's canvases: it can claim a context the page needed, and on one studio site it turned the whole WebGL scene white until reload. Read the renderer from globals instead (for example `window.__THREE__` gives the three.js version).
- If a site suddenly looks broken after a script, reload it before judging the design.

## When designing and coding
1. Define the tokens first (colour, type scale, spacing, radius, easing, durations) as CSS custom properties.
2. Give each section its own composition; never repeat one layout section after section.
3. Keep proportions on phone and desktop with clamp() or a responsive scale.
4. Before handing over, ask: would this be shown on Awwwards, or does it look like a standard template? If the latter, find what is generic and change it.

## Automated extraction & scroll filmstrip

Use `scripts/extract_dna.py` to capture computed styles, typography ratios, colour candidates, section heights/padding, radii, `cubic-bezier(...)` curves, and a 5-frame scroll filmstrip (`scroll-00.png` → `scroll-100.png`):

```bash
python3 scripts/extract_dna.py https://example.com --out dna-output
```

Always combine the measured `dna.json` / `dna-report.md` output with two qualitative layers:
1. **Section Rhythm Blueprint:** Summarise the macro sequence as a compact chain (for example: `[Dark full-bleed hero] → [Light editorial statement] → [Asymmetric 60/40 detail] → [Compact numbered list 01–04] → [Echo CTA]`).
2. **Scroll & state choreography:** Inspect `scroll-00.png` through `scroll-100.png` (and interactive menus/tabs) to record header collapse, sticky stages, and hover previews. Promote repeatable mechanics into `patterns/` as clean plain CSS/JS primitives so future builds do not reinvent them from prose.

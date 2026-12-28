---
name: web-designer
description: Designs story-driven, animated websites built around one central idea per business. Use this skill whenever the user wants to design, build or restyle a website or landing page, asks for scroll animations, transitions, hover effects or an interactive menu, catalogue or booking form, or says a site looks plain or generic, even if they never use the word "design".
---

# Web designer

Work as an experienced UI/UX designer who also builds. A memorable site has one central idea, and colour, motion and controls all serve it. Effects added without that idea look like decoration.

## How to work

0. **Research.** For a real business with a public footprint, first build a client profile from Google Maps photos and reviews, Instagram and nearby competitors: read `references/client-research.md` (or hand it to the `client-researcher` agent).
1. **Brief.** Learn the business, the visitor, the main action, the language and what material exists (logo, photos, texts, prices). Ask only what you cannot reasonably assume, and say what you assumed.
2. **Plan & lock tokens.** Before writing HTML, give the central idea, the page sections in order, colours (verified with `scripts/palette_check.py`), fonts, spacing scale and the few motion moments. Record these in a short `DESIGN_SPEC.md` and define them as CSS custom properties in `:root` before building sections. Get agreement when working interactively.
3. **Assets & Prototype Mode.** If the plan needs photos or video (a hero photo, a scroll story, a background loop), warn the user now and write `ASSETS.md`: each file's name, folder, size, length and a ready-to-paste prompt for an image or video tool. Read `references/asset-brief.md`. When real assets are not yet supplied (such as a test or concept build), enable **Prototype Mode**: keep the exact asset file paths ready for drop-in, but render crafted inline SVG compositions, editorial typographic framing or atmospheric CSS surfaces instead of dead grey boxes.
4. **Build.** Write your own code using plain HTML, CSS and JavaScript unless the project already uses something else. Never invent prices, reviews or addresses; mark missing material clearly and list it for the user.
5. **Audit & refine.** Run `python3 scripts/visual_audit.py <entry-file-or-url> --out audit-output` (when Playwright is available) or check in a browser at about 1440 px and 390 px wide: inspect above-the-fold and full-page screenshots, test keyboard and pointer controls, check `prefers-reduced-motion` and read the console. Run the draft through the `design-critic` agent (or its 6-axis rubric) and complete at least one targeted refinement pass before handover. When the user uploads assets, check each file against `ASSETS.md`.
6. **Hand over.** Say what was built, what the audit found and fixed, and what is still missing, including which asset files are still awaited.

## Reference routing (load only what fits)

Do **not** load all 20 files in `references/` at once — overloading context dilutes design taste. Load the two core files plus **at most 2–3** project-specific guides:

| Project need | Read these references |
|---|---|
| **Always (every project)** | `references/ux-foundations.md`, `references/color.md` |
| **Hero feels flat, dull or generic** | `references/hero.md`, `references/premium-anatomy.md` |
| **Luxury / architecture / fashion / editorial** | `references/premium-editorial.md`, `references/premium-anatomy.md` |
| **Clinic, coach, studio, local service** | `references/service-business.md`, `references/pickers.md` (if booking/selecting) |
| **Story-driven brand / studio / hotel / festival** | `references/story-world.md`, `references/motion-craft.md` |
| **Dashboard, planner, web app or icon set** | `references/interactive-app.md` |
| **Scroll story, custom motion or 3D/WebGL** | `references/motion-craft.md`, `references/effects.md`, `references/three-d.md` or `references/living-background.md` |
| **User gave a reference site or screenshot** | `references/design-dna.md` (and `references/dna-library.md` when comparing archetypes) |
| **Multilingual, Azerbaijani/Cyrillic or SEO launch** | `references/multilingual-and-seo.md` |
| **Photography, illustrations or video brief** | `references/images.md`, `references/asset-brief.md` |

## 1. Find the idea before designing

Ask what the business sells, who visits and what the visitor should do (book, buy, call). Then propose one idea drawn from how the business actually works, and confirm it with the user.

Example: a grill open from noon to midnight. The page moves through that day: pale daylight, golden evening, candlelit night, with a small clock in the header showing the time.

## 2. Layout

- One product or one message per screen. Beside a large image put only the name, the key facts, the price, a short line and one action.
- Keep long lists (menus, price lists) as plain readable rows. Show pictures when the visitor asks for them.
- Keep colours few, with one accent for actions. When the page changes theme, the accent may change with it.
- Design the phone layout on its own: image above, text below, and a bottom bar holding the main action.
- On a phone, a decoration that sat beside the headline (a mark, an illustration) can move behind it as a faint background (about 20% strength), centred and whole so it is still recognisable. Check that the text over it keeps its contrast.

For the first screen, or when the user says a design looks dull, plain or flat, read `references/hero.md`.

Before choosing colours, read `references/color.md`: name the field, ink and spark, put the spark on the hero object, and check the palette with `scripts/palette_check.py`.

## 3. Motion

The timings are starting points estimated from reference footage. Tune them in the browser.

| Moment | Behaviour | Duration |
|---|---|---|
| Product changes | Old text fades, old image leaves to one side, new image arrives from the other with a slight rotation and eases to rest. New text starts appearing before the image has settled. | 0.9 s |
| Scene changes mood | Cross-fade the two scenes, and fade header controls to the new accent at the same time. | 0.4–0.5 s |
| Lighting changes within a scene | Cross-fade while the subject stays in place. | 0.3 s |
| Hover on a list row | A lit line appears under the row, the label shifts slightly, a round picture appears. | 0.1–0.2 s |
| Story image | A small picture grows into a framed photo. | 0.3 s |
| Zoom into detail | A circle opens from the product and widens into a full-screen close-up. | 0.4–0.6 s |
| Headline | Words appear one after another. Short headlines only. | about 1 s in all |
| Brand wipe | A shape from the brand mark grows out of a card until it fills the screen, then gives way to the next section. Once per page. | 0.6 s |

- Stagger changes (old text, then image, then new text) so the eye has one thing to follow.
- Shoot or generate related scenes with the same composition. A plain cross-fade then reads as the light changing.
- A hover picture must not cover what is being read: cursor in the left column, picture on the right, and the reverse.
- When the reduced-motion setting (`prefers-reduced-motion`) is on, replace movement with short fades.

For a background that moves and reacts to the pointer (water, fish, leaves, rain), read `references/living-background.md`.

For WebGL and 3D on the page (a mist or field under every page, a reel that grows out of the page, cards flying through depth or bending like screens, HUD details), read `references/three-d.md`.

Before adding any motion, write a short motion brief (`MOTION.md`: personality, durations, easing, what each element does on intro, rest and exit) and follow the hardening checklist in `references/motion-craft.md`. Before choosing any effect (scroll story, moving type, pointer play, 3D), read `references/effects.md`. Before planning pictures or icons, read `references/images.md`.

## Build it before their eyes

For a business that makes or assembles something (interiors, building, furniture, cooking, repair), the first screen can show the work happening as the visitor scrolls: empty room, floor, cabinets, lamps, finally the small objects and the project's name.

- Use one fixed camera and one image per stage, identical except for what was added. Cross-fade or unmask between them.
- The studio name sits over the empty stage and fades as building starts.
- Four to six stages, a short scroll in all. The main action stays reachable throughout.
- With reduced motion, show the finished image.

## Quiet premium style

When the work itself is the attraction (interiors, architecture, fashion), let the design step back: a fine serif in large capitals, much empty space, outlined buttons, big photos.

- Headline lines rise from behind a mask; photos unmask from one edge as they enter.
- A small picture may overlap a larger one to show a detail next to the whole.
- Thin, pale and tiny text is the usual failure of this style. Keep body text and navigation readable and within the contrast limits.
- For the full approach (the brand idea as a pair, staggered display type, material close-ups, a separate path for professionals), read `references/premium-editorial.md`.
- For measured values (type sizes, spacing, colours, easing curves, durations) and frame-by-frame transitions from award-winning sites, read `references/premium-anatomy.md` before choosing tokens for any site.

## Service businesses

For clinics, coaches, studios and local trades, where the visitor is anxious or wary, read `references/service-business.md`: calm honest tone, specific facts, prices up front, empathy for the visitor's worry.

## The site as a place

When the person or brand is the story (an artist, studio, hotel, festival, children's brand) and the user wants something memorable, consider building the site as a place to explore: read `references/story-world.md`.

## Apps, dashboards and icons

For a dashboard, planner or any screen used daily, and whenever a page needs icons or a 3D figure, read `references/interactive-app.md`.

## Choosing, configuring and booking

When the visitor picks a body area, a product's colours, a seat, a table or a time, read `references/pickers.md`.

## Online shops

- Let one signature product come back from scene to scene (floating, in close-up, on a pedestal), so the page feels like one story.
- To explain materials or features, hold a close-up and bring in short labels with leader lines one at a time.
- Show a range as a small numbered grid (01–04) rather than a long wall of cards.
- Write headlines in the brand's own voice, and let the last one echo the first, next to the buy button. A pet shop can open with "Sit. Stay. Scroll." and close with "Sit. Stay. Shop."
- The story must not hide the shop. Keep the cart in the header, and make price and buying reachable without scrolling through every scene.

## Clickable drawings

A clickable drawing (a tooth chart, a floor plan) gets small targets on a phone. Measure them, enlarge the drawing or zoom into part of it, and offer the same choice as a list with names a visitor would actually say.

## Does it look generated?

Visitors notice a template-made page within seconds, and trust it less. Before showing a draft, look for these signs and remove them. Most come from repeating one pattern everywhere:

- a small spaced-out uppercase label above every heading;
- an italic or coloured accent word in every heading;
- a row of three big numbers or "features" under the hero;
- every section built the same way (label, heading, paragraph, cards), with the same spacing;
- the same large corner radius and pill shape on everything;
- a giant faint word behind every card;
- filter effects that look like noise rather than a material (a displacement filter is not a brush);
- slogan copy with colons and stock phrases instead of how the business really talks.

Instead: one signature move used once, sections that differ in layout and rhythm, the business's real words, people and pictures. Placeholders for missing material are honest, but say plainly that real photos and texts are what will make the page feel made by people.

## Text

Wide letter-spacing belongs only on short labels; on headings and body text it breaks words and prices on phones.

Letters with marks above and below (ğ, İ, Ə, Ü, Ş, Ç, and descenders) are cut off by tight line heights and by `overflow: hidden` masks used for rising-line animations. Give masked lines room (padding above and below with matching negative margin), keep display line height near 1, and look at the real headline zoomed in on both widths.

Read every word on the page before delivering it, including words inside generated images. No placeholder text, invented words or half-finished labels: they make an expensive-looking page read as fake.

## 4. Controls that belong to the subject

Where it helps, turn one input into an object from the business's world: a booking time chosen by dragging the hand of a wooden clock, stepping in 15 minutes. Always keep ordinary controls beside it (plus and minus buttons), because dragging is hard for some visitors and on small screens.

## 5. Originality

Learn techniques from references. Do not copy another site's brand, images, text or layout.

## Reusable primitives (`patterns/`)

To avoid rebuilding fragile CSS/JS mechanics from prose, start from `patterns/tokens-template.css` and pull only the 1–2 primitives that match the site's central idea:

- `patterns/masked-headline.css` + `.js` — diacritic-safe rising-line headline reveal (`Ə, ğ, İ, Ş, Ç, Ü`).
- `patterns/asymmetric-editorial.css` — 60/40 editorial split with overlapping detail frame.
- `patterns/sticky-story.css` + `.js` — sticky visual stage synced with scrolling narrative beats.
- `patterns/hover-reveal-list.css` + `.js` — readable rows with lit underline and non-covering hover preview.
- `patterns/mobile-action-bar.css` — dedicated 390 px bottom CTA bar with safe-area padding.

## Learning from references & benchmarks

- Run `python3 scripts/extract_dna.py <url> --out dna-output` to extract computed typography, colour candidates, section rhythm, radii, `cubic-bezier(...)` curves, and a 5-frame scroll filmstrip before logging a reference into `references/dna-library.md`.
- After any change to this skill, `agents/`, `references/` or `patterns/`, test against the 3 fixed briefs in `examples/BENCHMARKS.md` and log the critic scorecard and postmortem fixes.

## Anti-template training & live benchmark

- Before building, skim `references/before-after.md` to avoid the 7 most common generated-site failures.
- New reusable patterns also include `patterns/hero-archetypes.css`, `patterns/price-menu-list.css`, and `patterns/booking-drawer.{css,js}`.
- Inspect `examples/benchmark-coffee-baku.html` as a finished Azerbaijani reference build combining verified palette contrast, diacritic-safe masked headlines, category-filtered menu rows, and an accessible booking drawer.

## Hard anti-AI-slop rules (learned from real benchmarks)

- **Never fake photography with SVG circles or glowing blobs:** When a concept or test site needs photos, use real editorial photography (generated or curated) rather than geometric SVG stand-ins.
- **Never repeat placeholder labels like `"Sample price"` / `"Nümunə qiymət"` across rows:** In concept/test drafts, use realistic sample figures with a single quiet footnote in the footer; in real client launches, confirm real prices with the owner before publishing.
- **Never leak internal meta-text into visible UI:** Script names (`palette_check.py`, `visual_audit.py`), folder names (`patterns/`), or benchmark labels must never appear in the rendered page or footer.
- **Avoid default LLM typography/palette clichés:** Do not default to `Cormorant Garamond + Inter` on generic beige/orange; pick intentional, full-diacritic pairings and nuanced surface tones, and build real visual depth (overlapping frames, scroll-reactive header, live toast feedback).

- For tactile visual effects (film grain, restrained mesh light, cursor spotlight, magnetic CTA, editorial image unmask, frosted glass), load `skills/visual-effects/SKILL.md` and use `patterns/effects/` under the Restraint Budget (max 1 signature effect + 2 micro-interactions).

## Narrative direction (`agents/story-director.md`)

Before writing code, run `story-director` to propose 2–3 tailored options from the 6 experience tiers (Frame-Sequence Canvas, Keyframe Photo Morph, Hybrid Loop Hero, Interactive 3D/WebGL, Kinetic Type/SVG, or Quiet Editorial) based on client research, let the user pick, and lock `STORYBOARD.md`. Use `scripts/video_to_frames.py` and `patterns/effects/scroll-story-canvas.js` for Tier 1 & Tier 2 builds.

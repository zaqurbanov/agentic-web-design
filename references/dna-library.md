# Design DNA library

Cards for references already studied, in the format of `design-dna.md`. Values were measured at 1440 px unless noted. Use them to pick a direction and starting tokens, never to copy a site.

### Watchmaker (fjouvenot.com) — luxury watch collection
- **Vibe:** dark editorial luxury.
- **Grid & spacing:** content 1440 px max, reading width 730 px; sections ≈150 px above and below; 2–4 column product rows.
- **Type:** high-contrast serif display 80 px, line height 1.0, −0.02em; body light sans 17 px / weight 300 / line height 1.75; buttons 12 px capitals +0.16em.
- **Colour & surface:** navy #0D0D25, cream #F4F0EA, copper #CFA07E; hairlines rgba(249,247,244,0.07) on dark and copper at 34%; one shadow on the whole page.
- **Motion:** cubic-bezier(0.22, 1, 0.36, 1) everywhere; 0.3 s hover, 0.7–0.9 s reveals, 1.4 s scenes; cream panel slides over the dark hero; watches rise one after another.
- **Premium because:** (1) one slow ease-out for everything; (2) huge empty space around small copy; (3) tinted near-black with a single metal accent.

### Dental clinic (m2clinic.ru) — dentistry and aesthetic medicine
- **Vibe:** dark, warm, medical-premium.
- **Grid & spacing:** wide 1440–1680 px, text ≈870 px; sections ≈165 px each side; many 2–5 column grids.
- **Type:** sans 46 px, line height 1.15, −0.036em; body 17 px / 1.55, warm grey #C9BCA8 on #0E0D0B.
- **Colour & surface:** near-black brown #0E0D0B, gold #D4A374, cream #F3EDE0; hairlines rgba(239,233,222,0.18); gold glow shadow 0 0 18px rgba(255,196,120,0.55) and 1 px inset hairlines.
- **Motion:** cubic-bezier(0.16, 1, 0.3, 1); 0.6 s reveals; rotating 3D tooth with cut-away view.
- **Header:** fixed, translucent dark (78%).
- **Premium because:** (1) gold used only for light and the main button; (2) specific facts and prices in calm type; (3) one object explained in depth. **Avoid:** its very wide letter-spacing on phones.

### Furniture brand (atmospheraitaly.com) — indoor and outdoor furniture
- **Vibe:** quiet editorial premium.
- **Grid & spacing:** asymmetric; text 750 px; sections ≈128 px each side.
- **Type:** light serif 145 px, weight 100, capitals, line height 0.97; grotesk body 20 px / 1.5.
- **Colour & surface:** off-white #F0EFEE, black, mocha browns; hairlines #D6D6D6; gradient overlays on photos for legible type.
- **Motion:** cubic-bezier(0.4, 0, 0.2, 1) at 0.3–0.5 s; page transitions; photos grow as they enter.
- **Header:** hides when scrolling down, returns on scroll up.
- **Premium because:** (1) material close-ups as content; (2) one idea (in and out) carried by photo and words; (3) extreme type contrast.

### Brand studio (verseatile.live) — strategy and branding studio
- **Vibe:** bold Swiss grotesk, black and paper.
- **Grid & spacing:** dense CSS grids (12-column base), text 660 px; sections ≈122 px each side.
- **Type:** grotesk 153 px, weight 600, capitals, line height 0.86, −0.055em; body 14 px; mono labels.
- **Colour & surface:** #EAEAE7 and #111210; hairlines rgba(17,18,16,0.13) used 66 times; deep soft shadow 0 24px 60px −30px rgba(0,0,0,0.45).
- **Motion:** cubic-bezier(0.16, 1, 0.3, 1) used about 700 times; 0.4–0.6 s; smooth scrolling; a circle grows from the O of the headline into the dark work section.
- **Premium because:** (1) a single easing curve; (2) hairlines instead of boxes; (3) a transition born from the type itself.

### Web designer (mediagremlin.com) — small-business websites
- **Vibe:** bold, friendly, honest.
- **Grid & spacing:** 1680 px wide, text 660 px; sections ≈135 px each side.
- **Type:** grotesk 190 px, weight 900, capitals, line height 0.84, −0.035em; body 19 px / 1.6.
- **Colour & surface:** #F2F1EC, #0E0E0E, hot pink #FC1E89; hairlines at 14–16%; shadow 0 30px 70px −30px.
- **Motion:** cubic-bezier(0.16, 1, 0.3, 1) at 0.9 s for reveals and 0.3 s for hover; the hero shrinks into a browser frame and a site builds around it.
- **Header:** turns translucent (86%) with a 12 px blur after scrolling.
- **Premium because:** (1) huge type against a quiet body; (2) the demo is the hero; (3) direct copy that names the customer's pain.

### Clay supplier (plainsmanclays.com) — pottery clay and materials
- **Vibe:** earthy, crafted, sturdy.
- **Grid & spacing:** 1720 px wide; sections ≈60 px each side (shop rhythm); three-up category cards.
- **Type:** condensed sans 70–86 px; body 18 px / 1.6; capital buttons 18 px, 56 px tall, radius 5.
- **Colour & surface:** cream #FAF5ED, deep brown #260F0D, clay red #723A34; almost no shadows.
- **Motion:** plain ease 0.3–0.4 s.
- **Header:** shrinks from 210 to 155 px and gains a cream background on scroll.
- **Premium because:** (1) hands-in-clay photography; (2) a bold badge logo used as a graphic; (3) restrained, earthy palette.

### Mansion portfolio (jeanmarcledoux.com) — interactive story portfolio
- **Vibe:** cinematic storybook.
- **Type:** Cormorant Garamond display 92–104 px, body serif 20 px / 1.42; script for personal notes.
- **Colour & surface:** near-black, parchment, gold #ECD39B; strong layered shadows under paper props (0 19px 41px rgba(0,0,0,0.65)).
- **Motion:** ease 0.2–0.4 s; the header fades out while a scene is in view.
- **Premium because:** (1) one illustration style and light; (2) content on physical props; (3) a plain tour for everyone.

### Art school (csarts.pt) — school of arts and design
- **Vibe:** expressive editorial, playful display face.
- **Type:** custom display 218–255 px, line height 0.75–0.83; body 20 px.
- **Colour & surface:** cream #FFFDF4, stone #DAD8CF, grey #63615A, dusty blue #A0ADC7; many gradient overlays.
- **Motion:** cubic-bezier(0.645, 0.045, 0.355, 1) for transitions, overshoot cubic-bezier(0.34, 1.56, 0.64, 1) for small playful moves; smooth scrolling.
- **Premium because:** (1) giant custom type; (2) specific numbers ("684 m from the beach"); (3) inline programme list with counts.

### Family coach (babsvakwerkhuis.nl) — child and parent coaching
- **Vibe:** warm, playful, hand-made.
- **Type:** Bricolage Grotesque, headings 30 px / 700, body 15 px / 1.45.
- **Colour & surface:** white, pink #FBE4EC, red #B9342D, yellow #FFD23F; hard offset shadows 3–6 px with no blur (a sticker look), radii 24–32 px and pills.
- **Motion:** overshoot cubic-bezier(0.34, 1.56, 0.64, 1) at 0.3–0.6 s; smooth scrolling; a slow marquee.
- **Feels right because:** (1) bounce and hard shadows signal friendliness; (2) the visitor's own words on cards; (3) real family photos.

### Sauna brand (fitosauna.com) — home sauna products
- **Vibe:** soft wellness minimal.
- **Type:** grotesk logo word 280 px, −0.09em; headings 88 px; labels 12 px capitals +0.04em.
- **Colour & surface:** creams #FCF6EC and #F3EDE2, dark #27221A; hairlines at 20%.
- **Motion:** GSAP scroll scenes, 1 s reveals.
- **Header:** frosted glass after scrolling: 16% cream with a 28 px blur.

### Restaurant (baantepabkk.com) — culinary destination
- **Vibe:** dark, sensory, photographic.
- **Type:** classic serif 44 px; sans navigation 20 px.
- **Colour & surface:** black, wine #1F0909, dusty pink hairlines; no shadows.
- **Motion:** cubic-bezier(0.4, 0, 0.2, 1) at 0.3–1 s; smooth scrolling; hotspots on an aerial garden photo.

### Fictional airline (flyloiter.com) — playful concept site
- **Vibe:** cinematic playful.
- **Type:** Sofia Sans 30–32 px; a giant visit timer.
- **Colour & surface:** violet night #1B1326, yellow #F5C84F pill buttons (radius 32).
- **Motion:** cubic-bezier(0.2, …) at 0.35–0.5 s; a photo inside the O of the name; 3D.

### Winery (vinarstvibilkovi.cz) — family winery
- **Vibe:** warm editorial, product-led.
- **Type:** degular display 186 px capitals; body 18 px / 1.5; capital buttons 20 px, radius 7.
- **Colour & surface:** paper #FCFDF7, charcoal #262626, stone grey; no shadows.
- **Motion:** cubic-bezier(0.4, 0, 0.2, 1), 0.6–1.5 s; the bottle stays pinned and rotates while sections pass behind; giant "PŮDA. DÉŠŤ. LÁSKA." line; big footer slogan.
- **Premium because:** (1) one hero object carries the scroll; (2) big plain type with generous space (≈133 px each side); (3) real people and vineyard photos around the bottle.

### Law firm (akrich-savary-avocats.com) — car-accident lawyers, Lyon
- **Vibe:** warm, human, trustworthy.
- **Type:** Instrument Sans 84 px, line height 0.98, −0.05em; body 17 px / 1.55.
- **Colour & surface:** cream #F7F2E8, deep green #1D3B2F, sand #EEE4D0, orange-red accent; hairlines #D8CBB1; no shadows.
- **Motion:** quick 0.24 s with cubic-bezier(0.2, 0.7, 0.2, 1); statements change over a fixed photo of the firm's real door; a hand-drawn mark draws itself.
- **Header:** hides on scroll down.
- **Premium because:** (1) a real photo as the metaphor ("the right door"); (2) one short promise per step; (3) a single warm accent on key words.

### Fragrance (Ombrel) — three scents as three weathers
- **Vibe:** editorial, poetic.
- **Type:** condensed serif 525 px capitals, line height 0.8; body 18 px.
- **Colour & surface:** fog grey, deep slate, sea teal (lab/oklch colours); hairlines in ink at 22%.
- **Motion:** cubic-bezier(0.16, 1, 0.3, 1) at 0.5–0.6 s; sea rises from the bottom and floods the section; names swap in a mask; scroll-lit lines.

### Shisha lounge (1496) — café-bar
- **Type:** thin display serif 75 px weight 200; body 15 px / 1.8; capital pill buttons 12 px.
- **Colour & surface:** tobacco #5A3C2A, cream #F7F0E5, dark #261910; hairlines at 16%.
- **Motion:** cubic-bezier(0.22, 1, 0.36, 1) at 0.9 s; smoke intro, dark panel lifts like a curtain, the product stays still while the room builds around it. GSAP, Lenis.

### Software studio (web-labs.rs) — custom software
- **Type:** Mona Sans 124 px, −0.05em; body 17 px / 1.55.
- **Colour & surface:** cobalt #0B2A8A, near-black #050A1F, light #F1F3F7; hairlines at 20%.
- **Motion:** cubic-bezier(0.16, 1, 0.3, 1); split headline slides apart; partnership years drawn as bars; stats row; very generous sections (≈150 px each side).

### Capital firm (infinity9.com) — Latin American capital, US real estate
- **Type:** condensed serif 50 px with italic accents; body 16 px / 1.63; square buttons.
- **Colour & surface:** paper #FDFAF4, navy #0A101F; hairlines at 14%.
- **Motion:** cubic-bezier(0.22, 1, 0.36, 1); 100-square grid with one lit to show selectivity.

### Studios and portfolios (Lain, Konrad, Tuccio, Onion, Rove, KZNO, Kirn)
- Huge grotesk 103–219 px with tight tracking (−0.03 to −0.055em), tiny body 12–16 px, often mono labels.
- Black and paper with one bright accent (gold #F8CB74, yellow #FFBA19, purple #1F004B).
- GSAP + ScrollTrigger + Lenis (+ Barba) as the stack; signature custom curves; 3D fields of work, rotating props, laptop mock-ups that open to show a project, letters that leave and return.

### Award gallery (cssdesignawards.com) — a showcase of other sites, measured at 1536 px
- **Vibe:** quiet paper gallery that steps back so the thumbnails can be loud.
- **Grid & spacing:** 1240 px container; 3 columns of 353 px cards with ≈90 px gutters; very tall gaps between card rows (≈160 px); the featured site of the day as a 740×450 image overlapping a pale info panel.
- **Type:** one family (Open Sans) for everything, the hierarchy made only by weight and tracking: labels and buttons 12–16 px, weight 700–800, capitals spaced 0.4em; titles 14–18 px weight 800 in capitals; scores 24 px weight 800.
- **Colour & surface:** warm paper #F1EFE9, ink #282828, grey #8D8C8C, panel #E5E0D5, one lilac accent #D4C6E6; no radius, no shadow.
- **Motion:** almost none: 0.2–0.3 s opacity and colour changes, a card overlay that fades in.
- **UI craft:** text links carry a lilac block sitting behind only part of the word, offset to the right (80×28 px, starting ≈20 px in), like a highlighter stroke that missed; card hover darkens the thumbnail to ink at 92% and shows "VOTE →" in spaced capitals; scores split into UI / UX / innovation with a small trophy icon each.
- **Premium because:** (1) the frame is neutral so very different work sits together; (2) one accent, used only as the highlighter; (3) strict uppercase tracking on every label gives order with a single font.

### Creative studio (psychoactive.co.nz) — web agency for events, games and brands, measured at 1536 px
- **Vibe:** a dark hologram you move through; one mist under everything.
- **Grid & spacing:** 1212 px content between a fixed logo (left) and a round menu and sound button (right); cases in one wide card, then pairs; long pinned scroll scenes (page ≈9000 px).
- **Type:** Roobert 400 display at 194–224 px, letter-spacing −0.07em, line height 0.6–0.77; section words 74 px; card titles 24 px; Roobert Mono 12–16 px capitals for labels, readouts and buttons; body 16/24.
- **Colour & surface:** near-black #101012, white, white at 50% for secondary text, one bright blue pill button; teal-blue fog; rolling scanlines at 13% black.
- **Motion:** cubic-bezier(0.33, 1, 0.68, 1) 0.3 s for hover; cubic-bezier(0.22, 1, 0.36, 1) 1.1 s for large moves; text scramble on headings and titles; reel grows from a strip to a full card through a colour-split blur; work flies on a curved path in depth; case cards bend with scroll speed. three.js, Lenis, Howler, Nuxt.
- **Premium because:** (1) one continuous space instead of separate sections; (2) HUD details (degrees, timecodes, corner dots) in mono type; (3) huge thin display type against tiny mono labels. **Watch:** keep the fog dark enough behind text, and check contrast over the moving background.

### Award site (thefwa.com) — awards for digital work since 2000, measured at 1536 px
- **Vibe:** a terminal-style newsroom: black bar, mono labels, white cards on light grey.
- **Grid & spacing:** a 4-column card grid plus a black right column (submit, latest, the wire); the newest winner as a double-width card.
- **Type:** Geist 24 px weight 700 for titles, 15 px body in grey #374151; Geist Mono 12 px +0.05em for nav and labels written like code ("// WINNERS", "[CATEGORY: ALL]", "STATUS: VERIFIED // JURY: 80% YES").
- **Colour & surface:** page #F3F4F6, ink #161616, black panels, one yellow accent for "Golden ticket" and the winner ribbon; a small green dot for "live judging".
- **Premium because:** (1) the code-like voice gives a strong personality with plain parts; (2) the jury score on every card makes the quality visible; (3) one yellow, used for honours only.

### Drink brand (drinkhumo.it) — savoury protein drink, Italy
- **Vibe:** cheerful product pop on cream paper.
- **Type:** heavy rounded capitals (weight 900) at 74 px, line height 1.0; labels 21 px weight 700; body 16 px; everything in brand orange #FF6300.
- **Colour & surface:** cream #FFFDF3, orange #FF6300, sunny yellow for buttons and stickers; the layout grid drawn as thin orange lines.
- **Motion:** one 3D bottle on a fixed canvas above the text travels and turns through every section; lines of headlines rise from a mask; stickers pop. cubic-bezier(0.2, 0.8, 0.2, 1) and (0.7, 0, 0.2, 1), 0.55–0.7 s.
- **Premium because:** (1) one photoreal object against flat, loud type; (2) deadpan short copy ("Humo no."); (3) ratings drawn as rows of tiny bottles.

### CD archive (discarchive.art) — concept archive of 16 fictional albums
- **Vibe:** a dark museum of glass objects.
- **Type:** Switzer sans for the huge item name at the bottom left; Instrument Serif italic for the emotional words in the intro sentence; Geist Mono for facts; Caveat for handwritten labels on leader lines.
- **Colour & surface:** black, white, the colours come only from the covers; a light-mode switch.
- **Motion:** wireframe loader with a percentage; the objects reflow between a wave over a timeline and a shelf of spines; click to open one alone and drag to rotate.
- **Premium because:** (1) one model reused with different textures; (2) two views of the same collection; (3) handwritten notes against strict mono facts.

### Movie discovery (nothing-to-watch.port80.ch) — interactive WebGL Voronoi lens over tens of thousands of films (Port80, Switzerland)
- **Vibe:** dark spatial cinema lens; zero scrolling page, full-`100dvh` `#voroforce` WebGL canvas underneath a quiet React + Radix UI layer.
- **Type:** utilitarian `DM Sans` + system monospace — deliberately quiet so it never competes with thousands of colourful film posters.
- **Colour & surface:** deep charcoal `#0A0A0A` (`#FAFAFA` text, `#262626` 1 px borders, `#737373` muted) plus warm taupe alternate (`#AFA397` / `#978D82`), `16 px` frosted overlays only on drawers; zero decorative brand accent — the posters themselves are the colour.
- **Motion:** force-directed Voronoi tessellation (`Voroforce` + GLSL shaders) magnifying focused posters like a gravity/fisheye lens; iOS-style drawer easing `cubic-bezier(0.32, 0.72, 0, 1)` and `cubic-bezier(0.22, 0.75, 0.35, 1)`.
- **Premium because:** (1) replaces endless horizontal carousels with a single Focus + Context spatial lens; (2) lets artwork carry 100% of the colour; (3) keeps UI chrome invisible until requested.

### Product launch / Commerce edition (shopify.com/editions/winter2026) — "The Renaissance Edition", 150+ updates across 12 chapters
- **Vibe:** anachronistic museum exhibition; classical Italian Renaissance oil painting disrupted by hyper-saturated neon-magenta modern commerce objects (coffee cup, skateboard, shopping bags).
- **Grid & spacing:** 12 named chapters (`Sidekick` through `Developer`) navigated by a staggered `--index:1..12` sidebar rail; every single chapter terminates with a `Back to navigation` escape anchor so long-scroll readers never get stranded.
- **Type:** 3-font editorial contrast — bold tight-tracked `NeueMontreal` (`weight: 700`, `line-height: 0.9`, `-0.03em`, fluid up to `220 px` for `.headline-1`), classical serif `HWCigars` with real OpenType small caps (`smcp`, `c2sc`, `dlig`), and surgical `ImperialScript` calligraphy used solely for focal puns (swapping `ai` inside *Ren**ai**ssance*) plus `Inter-Variable` for dense UI copy.
- **Colour & surface:** 90% archival parchment (`#F7F7EE`) and deep olive-charcoal (`#292919`) with warm stone hairlines (`#DCDCD0`, `#E2E2D9`, `#909083`, `#5C5C4E`), punctuated by 10% surgical electric accents (`#8051FF` violet, `#57AFDF` sky, `#155DFC` cobalt, neon-magenta in photography). Adaptive `data-nav-theme="dark"|"light"` regions invert sticky chrome automatically; Chapter 12 (`#developer`) flips to `text-dark` for a distinct technical finale.
- **Motion:** 27 unique Rive (`.riv`) state-machine animations (0 Lottie, 12 targeted videos) for crisp interactive product micro-demos; signature spring overshoot `cubic-bezier(0.34, 1.56, 0.64, 1)` (45× in CSS); Lenis smooth scroll; 232 inline `--random-delay` / `--random-scale` / `--random-duration` variables so floating elements move organically rather than in robotic lockstep.
- **Premium because:** (1) communicates the entire AI thesis in one typographic contrast (`Ren[ai]ssance`) without generic dark-purple AI clichés; (2) tames 150+ updates via chaptered rhythm and escape hatches; (3) pairs classical restraint (90%) with fearless modern punctuation (10%).

### Deep-tech / Scientific VC (topology.vc) — emerging tech venture firm, measured via CSS/JS & GLSL
- **Vibe:** quiet scientific frontier; zero neon, zero hype — pure mineral charcoal, warm chalk, and a living 3D topological manifold.
- **Grid & spacing:** spacious hairline-separated editorial bands (`1 px` `rgba(224, 232, 236, 0.30)`) over a fixed full-viewport WebGL scene; numbered portfolio index (`01.`–`08.`, `* Pre Topology`) and public-goods interactive maps (`Neuro Map`, `Scientific AI Map`, `Robotics Map`, `LatentZip`).
- **Type:** **Light-weight monumentality** — `LazareGrotesk` Light & Regular and `Magnetik` Light scaled up to `.t-100`, `.t-120`, and `.t-160` (`100–160 px`) instead of bold display type, paired with `Space Mono` for indices, coordinates, and technical labels.
- **Colour & surface:** deep charcoal `#151515` (void `#020202`), warm chalk `#E4E2D8` (never stark `#FFFFFF`), and muted mineral slate `#A7B4BA` with neutral greys `#DBDBDB` / `#9B9B9B` / `#424242`.
- **Motion:** Three.js WebGL with **43 custom GLSL shaders**, **22 point-cloud / particle layers**, post-processing, and WebAudio ambience; camera path authored in **Theatre.js** (`/assets/theatre/topology/state.json`) and scrubbed smoothly with **Lenis + GSAP ScrollTrigger** using custom registered eases (`joe.inOut`, `joe.out`) plus CSS `cubic-bezier(0.65, 0, 0.35, 1)`.
- **Premium because:** (1) the 3D manifold *is* the investment thesis (topological dimension reduction), never random decoration; (2) giant thin type with zero neon immediately separates deep-tech from noisy AI templates; (3) editorial principles and open-source maps build intellectual authority.

### AI product / UGC platform (oriorai.com) — studio-white anatomical proof into pitch-black cinema
- **Vibe:** Apple-grade "show, don't explain" product proof — opens on stark `#FFFFFF` studio isolation (`bg-paper`, `data-header-theme="light"`) then flips cleanly to pitch-black `#000000` cinema (`bg-ink`) for the logo strip and multi-stage showcase.
- **Grid & spacing:** `300svh` sticky hero where the headline fades out (`0→0.25`) to hand the entire white canvas to the subject, followed by a desktop-only `560vh` sticky card-morphing stage (`hidden md:block`) with a `3 px × 80 px` left progress rail; collapses to a clean vertical stack on mobile.
- **Type:** single disciplined variable family (`Geist`, `100–900` with calibrated `Geist Fallback` `ascent-override: 95.94%`, `size-adjust: 104.76%` for zero CLS) plus system monospace for micro-labels.
- **Colour & surface:** pure studio white `#FFFFFF` + warm paper `#F5F3F0` (`#E6E4E2` 1 px hairlines) inverted into `#000000` / `#191919` (`#F5F5F2` text, `rgba(255,255,255,0.1)` borders); zero decorative brand accent — photography and motion reels carry 100% of the colour.
- **Motion:** **zero WebGL / Three.js / GSAP / Lenis** — built on Next.js + Tailwind v4 + `motion/react`. Hero preloads `/hero-scrub.mp4` into a `Blob` URL (`URL.createObjectURL`) for stutter-free scrubbing while a top Dynamic-Island pill tracks `0.28→0.78` and 5 **SVG anatomical leader-lines + sonar pulse rings** lock onto exact subject coordinates (`0.36→0.68`). In the `560vh` stage, `ResizeObserver` measures card geometry to morph the prompt result directly into Slot 1 of the 3-column video gallery, triggering `.play()` only when locked (`t >= 0.985`). Logo marquee pauses via pure CSS (`group-has-[:checked]/strip`).
- **Premium because:** (1) proves product fidelity visually on pure white before asking for a click; (2) full light-to-dark polarity flip gives the hero and cinema gallery completely distinct emotional temperatures; (3) zero-JS marquee pause and mobile sticky fallbacks show serious engineering discipline.

## Patterns across the library
- **Header on scroll:** hide on scroll down and return on scroll up (furniture); shrink and gain a solid background (clay); become frosted glass with a 12–28 px blur (web designer, sauna); fade while a full-screen scene plays (mansion).
- **Borders:** premium sites draw 1 px hairlines in their own ink colour at 7–20% opacity, rarely grey.
- **Shadows:** premium sites use one or two very soft, deep, offset shadows (0 24–30px 60–70px, often with a negative spread) or none at all; glow only for light sources (the clinic's gold). Hard offset shadows without blur signal play.
- **Nested radius:** the R − P rule is a sound default, but award sites often break it with pills inside rounded cards. Choose deliberately; never mix many radii at random.

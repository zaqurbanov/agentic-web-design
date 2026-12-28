# Before vs After: Anti-Template Training Pairs

Show agents concrete **bad → good** contrasts instead of abstract advice. Check every draft against these seven failure modes before running `design-critic`.

## 1. First screen (Hero)
- **Bad (generic):** Centered 42 px sans heading `"Keyfiyyətli xidmətə xoş gəlmisiniz"`, grey placeholder rectangle, small paragraph, 3 icon feature boxes directly below the fold.
- **Good:** Pick **one** archetype from `patterns/hero-archetypes.css` (`hero-split`, `hero-bleed`, or `hero-poster`). Display type at `clamp(2.8rem, 7vw, 6.2rem)` with `line-height: 0.98`, one concrete promise in the brand's own voice, one primary action, and Prototype Mode visual framing if real photos are missing.

## 2. Section rhythm
- **Bad (generic):** Every section repeats the exact same stack: uppercase eyebrow → heading → 1-line subtitle → 3-column bordered cards with identical padding and border-radius.
- **Good:** Alternate visual density and structure across consecutive sections:
  `[Dark atmospheric hero] → [Quiet light editorial statement] → [Asymmetric 60/40 detail] → [Hairline price/menu rows] → [Closing echo CTA]`.

## 3. Menus & price lists
- **Bad (generic):** 12 boxy rounded cards with stock icons, heavy drop shadows, and misaligned currency numbers.
- **Good:** Use `patterns/price-menu-list.css` — clean 1 px hairline rows, category filter tabs, `font-variant-numeric: tabular-nums` right-aligned prices, calm mobile stacking.

## 4. Azerbaijani / extended diacritics
- **Bad (broken):** `line-height: 0.9; overflow: hidden;` on masked headlines clips the tops and tails of `Ə, İ, ğ, Ş, Ç, Ü`.
- **Good:** Use `patterns/masked-headline.css` with vertical breathing room (`padding-block: 0.14em; margin-block: -0.14em;`) and verify the real headline text zoomed in at 1440 px and 390 px.

## 5. Booking & contact actions
- **Bad (friction):** Sending visitors to a blank separate page with a 10-field cold form.
- **Good:** Use `patterns/booking-drawer.css` + `.js` — an accessible slide-over panel with quick time-slot buttons (`>= 44 px`), `-`/`+` guest stepper, live summary line, and `Escape` close.

## 6. Mobile layout (390 px)
- **Bad (shrunk desktop):** Shrinking the desktop navbar and keeping hero elements side-by-side until text wraps awkwardly and the main CTA sits off-screen.
- **Good:** Stack hero intentionally (media above, copy below or subtle backdrop word at ~20% opacity), zero horizontal overflow, tap targets `>= 40 px`, and pin the primary action inside `patterns/mobile-action-bar.css`.

## 7. Copy & tone
- **Bad (AI slogan voice):** `"İnnovativ həllər. Maksimum keyfiyyət. Sizin üçün."` or invented reviews and fake discounts.
- **Good:** Plain, grounded words a real owner would say (origin, roast time, real address placeholder clearly marked, honest expectations). Never invent prices, testimonials, or addresses for a real client.

## 8. Photography vs fake SVG shapes (Postmortem lesson)
- **Bad (looks like AI wireframe):** Drawing geometric `<circle>` shapes or radial-gradient blobs inside `<svg>` to stand in for product or atmosphere photos.
- **Good:** Even in concept/test builds, use real editorial photography with cohesive lighting, natural shadows, and consistent grain. Reserve inline SVG strictly for real logos, charts, or intentional line art.

## 9. Realistic concept numbers vs repeated placeholder text
- **Bad (breaks realism):** Repeating `"Sample price"` or `"Nümunə qiymət"` on every menu or pricing row.
- **Good:** Use realistic sample numbers (`7 ₼`, `9 ₼`, `24 ₼`) so typography alignment (`tabular-nums`) and visual weight can be judged honestly, paired with one quiet footnote in the footer (`*Sample prices for concept preview`). For live client launches, replace with verified owner prices.

## 10. Zero internal meta-text leakage
- **Bad (looks like a dev demo):** Mentioning `palette_check.py`, `visual_audit.py`, `patterns/`, `ASSETS.md`, or "Benchmark #1" inside the visible page copy or footer.
- **Good:** Keep every visible word 100% inside the brand's world. Technical notes belong only in code comments or the chat handover.

## 11. Escaping LLM default font & palette clichés
- **Bad (instant AI signature):** Reaching for `Cormorant Garamond + Inter` with generic beige (`#F4EFE6`) and bright orange (`#D96B27`) on every hospitality or craft site.
- **Good:** Choose nuanced, distinctive surface tones (e.g. basalt `#121210`, raw travertine `#EFECE6`, oxidized copper `#A14624`) and full-diacritic pairings (`Literata` + `Golos Text`, `Instrument Serif` + `Manrope`, etc.).

## 12. Boxy HUD overlays & pill headers vs editorial restraint
- **Bad (obvious AI overlay):** Placing a dark frosted-glass control card with pill buttons on top of a hero/story photograph, or wrapping the top navbar inside a heavy floating `border-radius: 999px` pill bar.
- **Good:** Use a clean, full-width transparent top bar that transitions to a hairline light/dark bar once past the hero, and replace bulky HUD cards on cinema stages with a boxless, minimal vertical hairline index on the right edge (`01 / 04` + quiet telemetry text).

## 13. Multi-scroll sluggishness vs 1-scroll = 1-cinematic-act
- **Bad (tiring):** Requiring 3–4 mouse-wheel notches inside a tall `360vh` sticky container just to change one photograph.
- **Good:** Use `StoryStage.initSingleScrollCinema` from `patterns/effects/scroll-story-canvas.js` so **one** wheel tick (or swipe / arrow key) smoothly transitions to the next act with a directional `clip-path` wipe + scale motion and a ~700 ms lock, releasing cleanly into the next section after the final act.

## 14. Direct skip-to-content mouse cue
- **Bad (trapped in story):** Making the bottom scroll indicator only step forward by one slide instead of letting hurried visitors jump straight to the menu/pricing.
- **Good:** Place a minimal animated mouse scroll icon at bottom-center labelled with the destination (e.g. `"Menyuya keç"`) that scrolls **directly** to the menu/conversion section on click, while wheel scrolling advances the story acts.

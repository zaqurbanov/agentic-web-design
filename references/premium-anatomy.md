# How a premium feeling is made: measured values

These numbers were measured on award-winning sites at a 1440 px wide window (computed styles, not guesses). Use them as starting points and adjust to the brand.

## Measured examples

| Site (kind) | Display type | Body text | Labels / buttons | Section padding (top+bottom) | Colours | Easing (main) |
|---|---|---|---|---|---|---|
| Watchmaker (luxury) | serif 80 px, line height 1.0, letter-spacing −0.02em | 17 px, weight 300, line height 1.75, navy at 65% | 12 px capitals, +0.16em, pill, 67 px tall | ≈306 px | navy #0D0D25, cream #F4F0EA, copper #CFA07E | cubic-bezier(0.22, 1, 0.36, 1) |
| Furniture (premium) | light serif 145 px, weight 100, capitals, line height 0.97 | 20 px, line height 1.5 | 16 px | ≈256 px | off-white #F0EFEE, black | cubic-bezier(0.4, 0, 0.2, 1) |
| Dental clinic (premium) | sans 46 px, line height 1.15, −0.036em | 17 px, line height 1.55, warm grey on near-black | 14 px, radius 8, gold fill | ≈328 px | near-black brown #0E0D0B, gold #D4A374, cream #F3EDE0 | cubic-bezier(0.16, 1, 0.3, 1) |
| Brand studio (bold) | sans 153 px, weight 600, capitals, line height 0.86, −0.055em | 14 px | 16 px, square | ≈245 px | #EAEAE7, #111210 | cubic-bezier(0.16, 1, 0.3, 1), used 700 times |
| Web designer (bold) | sans 190 px, weight 900, capitals, line height 0.84, −0.035em | 19 px, line height 1.6 | 17 px, pill | ≈270 px | #F2F1EC, #0E0E0E, pink #FC1E89 | cubic-bezier(0.16, 1, 0.3, 1) |
| Sauna brand | sans 280 px logo word, −0.09em | 14 px | 12 px capitals, +0.04em | ≈152 px | cream #FCF6EC, #F3EDE2, dark #27221A | ease, 1 s reveals |
| Clay supplier (earthy) | condensed 70–86 px | 18 px, line height 1.6 | 18 px capitals, radius 5, 56 px tall | ≈120 px | cream #FAF5ED, deep brown #260F0D | ease 0.3–0.4 s |
| Mansion portfolio (story) | serif 92–104 px, weight 600 | serif 20 px, line height 1.42 | 13 px capitals, +0.2em, radius 2 | full-screen scenes | near-black, parchment, gold #ECD39B | ease 0.2–0.4 s |
| Family coach (warm) | sans 30 px, weight 700 | 15 px, line height 1.45 | 15 px, full pill, red #B9342D | ≈192 px | white, pink #FBE4EC, red, yellow #FFD23F | cubic-bezier(0.34, 1.56, 0.64, 1), overshoot |

## What the premium ones share

**Type**
- Two families at most: a display face with character and a calm text face.
- Display line height 0.84–1.0, with negative letter-spacing on big sans (−0.03 to −0.09em); serifs near 0 to −0.02em.
- Luxury does not always mean huge: the watchmaker uses 80 px, the furniture brand 145 px. What matters is contrast between the large type and very small, quiet text around it.
- Body 17–20 px, line height 1.5–1.75, reading width about 630–830 px.
- Labels and buttons small (12–14 px), in capitals with +0.04 to +0.2em tracking. Wide tracking only here.

**Space**
- Very generous section spacing: roughly 120–165 px above and below on desktop (240–330 px in total). Commerce sites use less (about 60 px each side).
- Few elements per screen. Empty space is the main material.

**Colour**
- Warm off-white instead of pure white (#F4F0EA, #FAF5ED, #F0EFEE).
- Tinted near-black instead of #000 (navy #0D0D25, brown #0E0D0B).
- One metal or earth accent (copper, gold, terracotta), used sparingly.
- Light and dark sections alternate to give rhythm.

**Shape**
- One radius family: square or 2 px corners, or full pills for buttons. Medium radii on everything look like a template.
- No heavy shadows or gradients; thin lines as dividers.

**Motion**
- One easing curve across the whole site, a strong ease-out: cubic-bezier(0.22, 1, 0.36, 1) or cubic-bezier(0.16, 1, 0.3, 1). Things start fast and settle slowly, which reads as calm and expensive.
- Durations: hover 0.2–0.3 s; reveals 0.6–0.9 s; large transitions 1–1.4 s.
- Overshoot curves such as cubic-bezier(0.34, 1.56, 0.64, 1) make things bounce: friendly and playful (the family coach, the art school), not premium.
- Two kinds of curve, used for different jobs (confirmed on 29 animation sites): a strong ease-out for things that enter or react (reveals, hovers), and an ease-in-out such as cubic-bezier(0.76, 0, 0.24, 1) or cubic-bezier(0.65, 0, 0.35, 1) for things that travel across the screen and settle (panels, page transitions, curtains). Some studios use their own sharp curves (cubic-bezier(0.625, 0.05, 0, 1), cubic-bezier(0.84, 0.21, 0.3, 1)) as a signature.
- On animation-led sites GSAP with ScrollTrigger plus Lenis smooth scrolling is the common stack, with Barba for page transitions; most also run a canvas (three.js) somewhere.
- Smooth scrolling (Lenis) on 5 of 12 sites, GSAP ScrollTrigger for scroll scenes, page transitions on some. Plain CSS covers most of it.

## Transitions seen frame by frame

- **Panel over panel.** The next section, in the opposite colour, slides up over the previous one; its text fades in, then the products rise into place one after another (watchmaker: dark hero, cream statement, dark collection).
- **A circle from a letter.** The O of the last headline word becomes a black circle that grows until it fills the screen and turns into the dark work section; the first project card then rises and grows (brand studio).
- **The hero turns into the product.** The huge headline shrinks and a website wireframe builds around it (frame, picture block, cards), showing what the business makes; the next line appears: "Built properly. Priced fairly." (web designer).
- **Staggered rise.** Items in a row enter about 0.08–0.12 s apart, moving 20–40 px up while fading in.

## Across 90 award-listed sites (measured)

- Main easing curve (the most used on each site): strong ease-outs lead. cubic-bezier(0.22, 1, 0.36, 1) and cubic-bezier(0.16, 1, 0.3, 1) were each the top curve on 8 sites, cubic-bezier(0.23, 1, 0.32, 1) on 6, cubic-bezier(0.25, 1, 0.5, 1) on 4; the Material curve cubic-bezier(0.4, 0, 0.2, 1) on 5.
- Smooth scrolling (Lenis) on 35 of 90; GSAP with ScrollTrigger on 16; a canvas element on 63 (often three.js or WebGL, sometimes only a small effect); Webflow interactions on 9; Barba page transitions on 8.
- Display type: median 102 px, line height 1.0, letter-spacing −0.018em. Body text median 16 px.
- Section spacing: median about 175 px top plus bottom (≈87 px each side); premium ones go to 120–165 px each side.
- Header after scrolling: stays transparent over the content on most (63), hides on 10, gains a solid background on 7, turns to frosted glass on 2.

## Starter tokens

```css
:root{
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);   /* premium, calm */
  --ease-playful: cubic-bezier(0.34, 1.56, 0.64, 1); /* friendly brands only */
  --t-hover: .25s; --t-reveal: .8s; --t-scene: 1.2s;
  --stagger: .1s;
  --space-section: clamp(80px, 11vw, 160px);
  --measure: 68ch;
}
```

Pick tokens per brand: calm and expensive (strong ease-out, slow, few colours), bold and confident (very large tight type, high contrast, same ease-out), friendly (overshoot, rounder shapes, brighter colours).

---
name: visual-effects
description: Adds high-craft, GPU-smooth visual effects (atmospheric mesh light, subtle film grain, cursor spotlight, magnetic CTA, scroll image unmask, frosted glass, and WebGL/3D guidance) without turning a site into noisy AI slop. Use whenever a page feels flat or static, or when the user asks for visual effects, micro-interactions, shaders, glassmorphism, or scroll polish.
---

# Visual Effects Skill

Great visual effects feel like **material, light, and physics** — never like filters pasted on top of a template.

## The Restraint Budget (non-negotiable)

Before adding any effect, enforce this budget per page:
- **1 signature effect** (e.g. scroll image unmask, living background, or hero light atmosphere).
- **At most 2 subtle micro-interactions** (e.g. cursor spotlight on key surfaces + gentle magnetic pull on the primary CTA).
- **Zero decorative noise:** never stack mesh gradients + neon glow + floating particles + 3D tilt + glassmorphism on the same screen.

## Performance & Accessibility Rules

1. **GPU-only animation:** Animate `transform`, `opacity`, and simple `clip-path` only. Never animate `width`, `height`, `top`, `left`, `margin`, or `filter: blur()` on scroll.
2. **Respect `prefers-reduced-motion: reduce`:** Every CSS/JS effect must cleanly fall back to static states or short opacity fades.
3. **Touch-safe by default:** Disable pointer-tracking effects (`spotlight`, `magnetic`) on `(hover: none)` devices so phones stay crisp and battery-friendly.
4. **Never compromise readability:** Film grain stays at `0.025–0.04` opacity; glass headers must preserve WCAG >= 4.5:1 text contrast over any scrolled image behind them.

## Effect Selection Guide (`patterns/effects/`)

| Need | Use primitive | Reference for deeper craft |
|---|---|---|
| Tactile warmth & atmospheric depth | `patterns/effects/film-grain-and-mesh.css` | `references/living-background.md` |
| Linear / Apple-style cursor light on borders & cards | `patterns/effects/spotlight-card.{css,js}` | `references/effects.md` |
| Tactile primary button pull | `patterns/effects/magnetic-cta.js` | `references/motion-craft.md` |
| Editorial image unmask & subtle scroll parallax | `patterns/effects/scroll-reveal-and-parallax.{css,js}` | `references/effects.md` |
| Crisp frosted floating header / overlay | `patterns/effects/glass-surface.css` | `references/premium-anatomy.md` |
| Adaptive dark/light chapter chrome | `patterns/effects/adaptive-nav-theme.js` | `references/dna-library.md` |
| Sticky 3-layer zoom-out & parallax depth | `patterns/effects/sticky-depth-stage.js` | `references/motion-craft.md` |
| Full WebGL / Three.js scene | Custom shader / canvas | `references/three-d.md` |

## Hard Anti-Slop Red Flags (remove immediately)

- Default purple-cyan-magenta neon mesh gradients on pitch-black `#000` backgrounds.
- Heavy drop shadows (`0 20px 60px rgba(139, 92, 246, 0.5)`) on every card.
- Continuous bouncing, pulsing, or floating idle animations on buttons or icons.
- Scroll hijacking that fights the user's trackpad or breaks mobile inertia.

## Kinetic Craft Tokens (from Shopify Editions Winter '26)

- **Signature spring overshoot:** `cubic-bezier(0.34, 1.56, 0.64, 1)` for tactile cards, command chips, and wing reveals.
- **Organic procedural variance:** assign staggered `--random-delay` (`0.04s–0.45s`) and `--random-duration` inline CSS variables so ambient elements never animate in robotic lockstep.
- **90/10 archival-to-accent ratio:** anchor 90% of the canvas in warm archival neutrals (e.g. `#F7F7EE` parchment / `#292919` olive ink) and reserve electric accents (`#8051FF`, `#FF1A8C`) strictly for 10% focal punctuation.
- **Long-form escape hatches:** pair chaptered `--index` side rails with a `Back to navigation` anchor at the end of every major section.

## Studio-White Product Proof & Lock-Playback (from Orior AI)

- **Anatomical SVG leader lines + sonar pulse:** Anchor callouts to exact `(anchorX, anchorY)` percentages on an isolated `#FFFFFF` studio subject; trigger a soft expanding sonar ring (`0.6 -> 2.4`) followed by a diagonal-to-horizontal SVG polyline draw.
- **Shared-element scroll morph (`ResizeObserver`):** Measure source card geometry dynamically so a result card can shrink and glide directly into Slot 1 of a 3-column motion gallery without hardcoded pixel offsets.
- **Pure-CSS marquee pause:** Prefer a hidden checkbox + `:checked` sibling selector (`animation-play-state: paused`) for zero-JS accessible logo strips.

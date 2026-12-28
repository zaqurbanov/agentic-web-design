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
| Full WebGL / Three.js scene | Custom shader / canvas | `references/three-d.md` |

## Hard Anti-Slop Red Flags (remove immediately)

- Default purple-cyan-magenta neon mesh gradients on pitch-black `#000` backgrounds.
- Heavy drop shadows (`0 20px 60px rgba(139, 92, 246, 0.5)`) on every card.
- Continuous bouncing, pulsing, or floating idle animations on buttons or icons.
- Scroll hijacking that fights the user's trackpad or breaks mobile inertia.

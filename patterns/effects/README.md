# Visual Effects Primitives (`patterns/effects/`)

Lightweight, zero-dependency CSS & JS visual effects built for 60 fps and `prefers-reduced-motion` safety. Follow the **Restraint Budget** in `skills/visual-effects/SKILL.md`: pick at most 1 signature effect + 2 micro-interactions per page.

| File | Effect | Notes |
|---|---|---|
| `film-grain-and-mesh.css` | Subtle tactile film grain + restrained ambient mesh light | Opacity 0.03 grain; muted warm/cool tones, never neon |
| `spotlight-card.css` + `.js` | Cursor-following 1 px border & surface spotlight | `rAF`-throttled, auto-disabled on touch devices |
| `magnetic-cta.js` | Gentle magnetic attraction on 1 primary CTA | Capped at 7 px travel; resets smoothly on leave |
| `scroll-reveal-and-parallax.css` + `.js` | Editorial `clip-path` image unmask + subtle parallax (`<= 8%`) | GPU-only transforms, `IntersectionObserver` driven |
| `glass-surface.css` | Frosted glass header/panel with 1 px specular top edge | Preserves text contrast over photography |
| `scroll-story-canvas.js` | Single-scroll cinema frame deck + scrubbed scroll story | 1 scroll tick = 1 crisp act; zero multi-scroll drag |
| `adaptive-nav-theme.js` | Automatic `data-nav-theme="dark"\|"light"` header & rail inversion | `IntersectionObserver` driven; flips chrome over dark/light chapters |
| `sticky-depth-stage.js` | Sticky 3-layer scroll-scrubbed zoom-out + peeling wings | GPU-only transforms; includes step-pill jump controls |
| `rive-or-canvas-slot.js` | Drop-in Rive `.riv` state-machine wrapper with 60 fps Canvas fallback | Shared `progress`/`stateIndex`/`isHovered` contract |

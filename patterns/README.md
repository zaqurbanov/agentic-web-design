# Reusable CSS & JS Patterns

Tested, plain-vanilla primitives distilled from high-craft websites. Copy only the 1–2 primitives that serve the project's central idea—never stack all of them on one page.

| File | Purpose | Solves |
|---|---|---|
| `tokens-template.css` | Fluid `:root` tokens for palette, scale, gutter, radius & motion | Keeps rhythm consistent across sections before writing HTML |
| `hero-archetypes.css` | 3 distinct hero layouts: Split Editorial, Full-Bleed Atmospheric, Focal Product Poster | Eliminates flat, repetitive first screens |
| `masked-headline.css` + `.js` | Rising-line display headline reveal | Prevents clipping on Azerbaijani diacritics (`Ə, ğ, İ, Ş, Ç, Ü`) |
| `asymmetric-editorial.css` | 60/40 editorial split with overlapping detail image | Breaks monotonous equal-card grids |
| `sticky-story.css` + `.js` | Sticky visual frame synced with scrolling narrative beats | Delivers smooth scroll storytelling without heavy libraries |
| `hover-reveal-list.css` + `.js` | Clean row list with lit underline & offset hover preview | Keeps menus/price lists readable while feeling alive |
| `price-menu-list.css` | Clean editorial price/menu rows with tabular numbers & category tabs | Replaces boxy pricing cards with calm scannable rows |
| `booking-drawer.css` + `.js` | Accessible slide-over reservation drawer (time slots, guest stepper, `Escape` close) | Turns booking into a calm, fast mobile-friendly flow |
| `mobile-action-bar.css` | Dedicated mobile bottom CTA bar with safe-area padding | Keeps primary booking/buy action reachable on 390 px screens |

All JS primitives automatically respect `prefers-reduced-motion: reduce`.

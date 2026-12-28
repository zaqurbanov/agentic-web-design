# UI/UX foundations

Effects sit on top of these. A page that fails them is a bad page however well it moves.

## Structure
- Decide the one action each page is for. It is visible on the first screen and repeated where the visitor is ready to act.
- The first screen answers: what is this, is it for me, what do I do next.
- Order content by what the visitor asks, not by how the company is organised.

## Hierarchy and spacing
- One focal point per screen. Show rank with size, weight and space before adding colour or boxes.
- Use one spacing scale (4, 8, 12, 16, 24, 32, 48, 64, 96 px). Related things sit closer than unrelated ones.
- Align to a grid. Do not put every block in its own card.
- Build page containers with explicit `padding-inline` (fluid gutter, e.g. `clamp(20px, 4vw, 64px)`) plus `max-width` and `margin-inline: auto`. Avoid creating side gutters solely with `width: min(100% - 64px, ...)` — any later utility or section class that sets `width: 100%` (common inside flex heroes or headers) silently wipes out both horizontal margins.

## Type
- At most two families: one with character for headings, one plain for text.
- Body text at least 16 px, line height about 1.5, lines of 45–75 characters.
- Check that the font has every letter of the site's language (for Azerbaijani: ə ğ ı İ ö ü ç ş; for Cyrillic: full Cyrillic subset; for German/French/Turkish: ä ö ü ß é ç ğ ı İ ş).
- **Multi-script pairing check:** Many stylish display serifs look refined in English but drop specific diacritics (such as `Ə/ə`, `İ/ı`, `ğ`, `ş`) or lack Cyrillic, causing mismatched fallback glyphs mid-word. Verify real sample headlines containing the hardest characters *before* locking the font pairing, load fonts with `preconnect` and `display=swap`, and pair wide-coverage text faces (e.g. `Inter`, `Noto Sans`, `Golos Text`) for UI and body copy.

## Colour
- A background, a text colour, one or two neutrals and one accent for actions.
- Contrast at least 4.5:1 for text and 3:1 for large text and control outlines. Check text over photos at its weakest spot.
- Never carry meaning by colour alone.

## Controls and forms
- Buttons say what happens ("Book a table", not "Submit").
- Touch targets about 44 px or more.
- Every control has hover, focus, pressed and disabled states; keyboard focus is visible.
- Ask only for what is needed. Labels stay visible (a placeholder is not a label). Errors appear beside the field and say how to fix it.
- Design the empty, loading, error and success states.

## Access and speed
- Semantic HTML, headings in order, alt text on meaningful images, everything usable by keyboard.
- Aim for largest content painted within 2.5 s, interaction response within 200 ms, layout shift under 0.1.
- Animate `transform` and `opacity`. Size images to their use, set width and height, lazy-load those below the first screen.
- Never take over the scroll speed or trap the visitor in an animation.

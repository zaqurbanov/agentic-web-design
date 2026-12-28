# agentic-web-design

An agentic web design skill, multi-agent workflow, reference library, and automated QA toolkit for designing and building distinctive, story-driven websites around one central idea per business.

## Architecture

```text
agentic-web-design/
├── SKILL.md                    # Core web-designer skill, workflow & reference routing
├── agents/
│   ├── client-researcher.md    # Researches real businesses (Maps, Instagram, competitors)
│   ├── ui-ux-designer.md       # Plans tokens, builds in HTML/CSS/JS, refines drafts
│   └── design-critic.md        # Audits desktop/mobile visuals & enforces quality gates
├── references/                 # Domain-specific design, motion, colour & UX guides (20 files)
└── scripts/
    ├── palette_check.py        # WCAG contrast & role checker for field/ink/spark palettes
    └── visual_audit.py         # Playwright desktop/mobile screenshot & DOM audit tool
```

## Multi-agent workflow

1. **`client-researcher`** — Studies a real business's public footprint (Google Maps photos/reviews, Instagram bio/posts/comments, nearby competitors) and produces a grounded client profile and media inventory.
2. **`ui-ux-designer`** — Follows `SKILL.md` and loads only the 3–4 relevant guides from `references/` via the Reference Routing table. Locks colours (`palette_check.py`) and tokens (`DESIGN_SPEC.md`) before coding, prepares `ASSETS.md`, and uses **Prototype Mode** when real photos/videos are not ready yet.
3. **`design-critic`** — Runs `scripts/visual_audit.py` (1440 px, 390 px, and `prefers-reduced-motion`), scores the draft across 6 visual & technical axes, and requires a refinement pass whenever any axis is below 4/5 or any layout/contrast/diacritic issue appears.

## Scripts

### 1. Palette contrast checker

Check a three-colour palette (`field`, `ink`, `spark`) for WCAG contrast ratios and button legibility:

```bash
python3 scripts/palette_check.py "#020930" "#F2F2F2" "#FF5A1F"
python3 scripts/palette_check.py --json references/palettes.json
```

### 2. Automated visual & DOM audit

Capture desktop (`1440×900`), mobile (`390×844`), and `prefers-reduced-motion` screenshots while checking for console errors, horizontal overflow, broken images, clipped headings/diacritics, and small mobile tap targets:

```bash
pip install playwright && playwright install chromium
python3 scripts/visual_audit.py index.html --out audit-output
```

## Usage

Load `SKILL.md` as a skill in your agentic coding environment (e.g. Claude Code or compatible agent runners) alongside the three agents in `agents/`. The skill routes automatically to the right files in `references/` based on the project type.

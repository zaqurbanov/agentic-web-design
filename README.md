# agentic-web-design

An agentic web design skill, multi-agent workflow, reference library, reusable CSS/JS pattern kit, and automated QA toolkit for designing and building distinctive, story-driven websites around one central idea per business.

## Architecture

```text
agentic-web-design/
├── SKILL.md                    # Core web-designer skill, workflow & reference routing
├── agents/
│   ├── client-researcher.md
│   ├── story-director.md       # 6-tier narrative & visual experience selector    # Researches real businesses (Maps, Instagram, competitors)
│   ├── ui-ux-designer.md       # Plans tokens, builds in HTML/CSS/JS, refines drafts
│   └── design-critic.md        # Audits desktop/mobile visuals & enforces quality gates
├── patterns/                   # Tested plain CSS/JS primitives (diacritic-safe, reduced-motion)
├── references/                 # Domain-specific design, motion, colour & UX guides (20 files)
├── examples/
│   └── BENCHMARKS.md           # 3 fixed benchmark briefs & postmortem log template
└── scripts/
    ├── video_to_frames.py      # Converts 4–8s MP4 to WebP frame sequence + manifest
    ├── palette_check.py        # WCAG contrast & role checker for field/ink/spark palettes
    ├── visual_audit.py         # Playwright desktop/mobile screenshot & DOM audit tool
    └── extract_dna.py          # Automated Design DNA + 5-frame scroll-filmstrip extractor
```

## Multi-agent workflow

1. **`client-researcher`** — Studies a real business's public footprint (Google Maps photos/reviews, Instagram bio/posts/comments, nearby competitors) and produces a grounded client profile and media inventory.
2. **`ui-ux-designer`** — Follows `SKILL.md` and loads only the 3–4 relevant guides from `references/` via the Reference Routing table. Locks colours (`palette_check.py`) and tokens (`DESIGN_SPEC.md`) before coding, reuses primitives from `patterns/`, prepares `ASSETS.md`, and uses **Prototype Mode** when real photos/videos are not ready yet.
3. **`design-critic`** — Runs `scripts/visual_audit.py` (1440 px, 390 px, and `prefers-reduced-motion`), scores the draft across 6 visual & technical axes, and requires a refinement pass whenever any axis is below 4/5 or any layout/contrast/diacritic issue appears.

## Scripts

### 1. Palette contrast checker
```bash
python3 scripts/palette_check.py "#020930" "#F2F2F2" "#FF5A1F"
python3 scripts/palette_check.py --json references/palettes.json
```

### 2. Automated visual & DOM audit
```bash
pip install playwright && playwright install chromium
python3 scripts/visual_audit.py index.html --out audit-output
```

### 3. Design DNA & scroll-filmstrip extractor
Extract computed typography, colour candidates, section rhythm, radii, `cubic-bezier(...)` curves, desktop/mobile folds, and a 5-frame scroll filmstrip from any reference URL:
```bash
python3 scripts/extract_dna.py https://example.com --out dna-output
```

## Continuous improvement loop

Use `examples/BENCHMARKS.md` to test skill updates against 3 fixed briefs (Baku coffee roaster, dental clinic, interior design studio). Promote repeatable layout or motion fixes into `patterns/` and log each run's critic scores in the postmortem template.

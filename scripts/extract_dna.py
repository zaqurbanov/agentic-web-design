#!/usr/bin/env python3
"""Extract Design DNA (tokens, typography, colours, spacing, motion, scroll filmstrip)
from a live website or local HTML file using Playwright.

Usage:
  python3 scripts/extract_dna.py https://example.com --out dna-output
  python3 scripts/extract_dna.py index.html --out dna-output

Outputs in --out:
  - desktop-1440-fold.png
  - mobile-390-fold.png
  - scroll-00.png, scroll-25.png, scroll-50.png, scroll-75.png, scroll-100.png
  - dna.json       (measured computed styles, colours, radii, sections, easing curves)
  - dna-report.md  (human- & agent-readable summary ready to paste into references/dna-library.md)

Requirements:
  pip install playwright && playwright install chromium
"""
import argparse
import json
import pathlib
import sys
from urllib.parse import urlparse


EXTRACT_JS = """
() => {
  const vw = window.innerWidth;
  const docHeight = document.documentElement.scrollHeight;

  const parseRGB = (str) => {
    if (!str) return null;
    const m = str.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([0-9.]+))?\\)/);
    if (!m) return null;
    const a = m[4] === undefined ? 1 : parseFloat(m[4]);
    if (a < 0.05) return null;
    const hex = '#' + [m[1], m[2], m[3]]
      .map(v => parseInt(v, 10).toString(16).padStart(2, '0'))
      .join('').toUpperCase();
    return { hex, a };
  };

  const countColors = (getter, limit = 10) => {
    const counts = {};
    for (const el of document.querySelectorAll('*')) {
      const rect = el.getBoundingClientRect();
      if (rect.width === 0 || rect.height === 0) continue;
      const c = parseRGB(getter(getComputedStyle(el)));
      if (!c) continue;
      counts[c.hex] = (counts[c.hex] || 0) + 1;
    }
    return Object.entries(counts)
      .sort((a, b) => b[1] - a[1])
      .slice(0, limit)
      .map(([hex, count]) => ({ hex, count }));
  };

  const typeSample = (selector) => {
    const el = document.querySelector(selector);
    if (!el) return null;
    const s = getComputedStyle(el);
    return {
      selector,
      fontFamily: s.fontFamily,
      fontSize: s.fontSize,
      fontWeight: s.fontWeight,
      lineHeight: s.lineHeight,
      letterSpacing: s.letterSpacing,
      textTransform: s.textTransform,
      color: s.color
    };
  };

  // Extract CSS easing curves & durations from stylesheets and computed styles
  const bezierSet = new Set();
  const durationSet = new Set();
  for (const el of Array.from(document.querySelectorAll('*')).slice(0, 400)) {
    const s = getComputedStyle(el);
    for (const val of [s.transitionTimingFunction, s.animationTimingFunction]) {
      const matches = (val || '').match(/cubic-bezier\\([^)]+\\)/g);
      if (matches) matches.forEach(m => bezierSet.add(m));
    }
    for (const val of [s.transitionDuration, s.animationDuration]) {
      (val || '').split(',').map(x => x.trim()).forEach(d => {
        if (d && d !== '0s') durationSet.add(d);
      });
    }
  }

  // Border-radius distribution
  const radiusCounts = {};
  for (const el of Array.from(document.querySelectorAll('a, button, div, section, article, img, input')).slice(0, 400)) {
    const r = getComputedStyle(el).borderRadius;
    if (r && r !== '0px') {
      radiusCounts[r] = (radiusCounts[r] || 0) + 1;
    }
  }
  const topRadii = Object.entries(radiusCounts)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 8)
    .map(([radius, count]) => ({ radius, count }));

  // Section rhythm blueprint
  const sections = Array.from(document.querySelectorAll('header, main > section, main > article, section, footer'))
    .filter(el => {
      const r = el.getBoundingClientRect();
      return r.height >= 120;
    })
    .slice(0, 14)
    .map((el, idx) => {
      const s = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      const heading = el.querySelector('h1, h2, h3');
      const bg = parseRGB(s.backgroundColor);
      return {
        index: idx + 1,
        tag: el.tagName.toLowerCase(),
        id: el.id || null,
        className: (el.className && typeof el.className === 'string') ? el.className.trim().slice(0, 60) : null,
        heightPx: Math.round(r.height),
        paddingTop: s.paddingTop,
        paddingBottom: s.paddingBottom,
        maxWidth: s.maxWidth,
        background: bg ? bg.hex : 'transparent',
        display: s.display,
        gridColumns: s.display.includes('grid') ? s.gridTemplateColumns : null,
        headingText: heading ? heading.textContent.trim().slice(0, 60) : null,
        imgCount: el.querySelectorAll('img, video').length,
        hasStickyChild: Array.from(el.querySelectorAll('*')).some(c => getComputedStyle(c).position === 'sticky')
      };
    });

  // Container max-width candidates
  const maxWidths = {};
  for (const el of Array.from(document.querySelectorAll('main, section > div, header > div, .container, [class*="container"], [class*="wrap"]')).slice(0, 200)) {
    const mw = getComputedStyle(el).maxWidth;
    if (mw && mw !== 'none' && parseFloat(mw) >= 600) {
      maxWidths[mw] = (maxWidths[mw] || 0) + 1;
    }
  }
  const topMaxWidths = Object.entries(maxWidths)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 5)
    .map(([maxWidth, count]) => ({ maxWidth, count }));

  const fontsLoaded = Array.from(document.fonts || [])
    .filter(f => f.status === 'loaded')
    .map(f => `${f.family} (${f.weight})`);

  const bodyS = getComputedStyle(document.body);
  const h1 = document.querySelector('h1');
  const h1Size = h1 ? parseFloat(getComputedStyle(h1).fontSize) : null;
  const bodySize = parseFloat(bodyS.fontSize);

  return {
    title: document.title,
    url: location.href,
    viewportWidth: vw,
    documentHeight: docHeight,
    ratioH1ToBody: (h1Size && bodySize) ? Number((h1Size / bodySize).toFixed(2)) : null,
    fontsLoaded: Array.from(new Set(fontsLoaded)),
    typography: {
      h1: typeSample('h1'),
      h2: typeSample('h2'),
      body: typeSample('body'),
      navLink: typeSample('header a, nav a'),
      button: typeSample('button, a[class*="btn"], a[class*="cta"]')
    },
    colors: {
      bodyBackground: parseRGB(bodyS.backgroundColor)?.hex || null,
      bodyText: parseRGB(bodyS.color)?.hex || null,
      topBackgrounds: countColors(s => s.backgroundColor, 8),
      topTextColors: countColors(s => s.color, 6)
    },
    layout: {
      topMaxWidths,
      topRadii,
      sectionCount: sections.length,
      sections
    },
    motion: {
      cubicBeziers: Array.from(bezierSet),
      durations: Array.from(durationSet).slice(0, 12)
    }
  };
}
"""


def resolve_target(target: str) -> str:
    parsed = urlparse(target)
    if parsed.scheme in ("http", "https", "file"):
        return target
    path = pathlib.Path(target).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Target not found: {path}")
    return path.as_uri()


def build_markdown_report(dna: dict) -> str:
    lines = [
        f"# Design DNA Report: {dna.get('title') or dna['url']}",
        "",
        f"- **URL:** {dna['url']}",
        f"- **Document height:** {dna['documentHeight']} px (at {dna['viewportWidth']} px wide)",
        f"- **H1 / Body scale ratio:** {dna['ratioH1ToBody']}×",
        f"- **Loaded fonts:** {', '.join(dna['fontsLoaded']) or 'none detected'}",
        "",
        "## Typography",
        "| Role | Font | Size | Weight | Line-height | Tracking |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for role in ("h1", "h2", "body", "navLink", "button"):
        t = dna["typography"].get(role)
        if not t:
            continue
        fam = t["fontFamily"].split(",")[0].strip().strip('"')
        lines.append(f"| {role} | {fam} | {t['fontSize']} | {t['fontWeight']} | {t['lineHeight']} | {t['letterSpacing']} |")

    lines.extend([
        "",
        "## Colours",
        f"- **Body background (`field` candidate):** `{dna['colors']['bodyBackground']}`",
        f"- **Body text (`ink` candidate):** `{dna['colors']['bodyText']}`",
        "- **Top surface/background colours:** " + ", ".join(f"`{c['hex']}` ({c['count']})" for c in dna["colors"]["topBackgrounds"][:6]),
        "- **Top text colours:** " + ", ".join(f"`{c['hex']}` ({c['count']})" for c in dna["colors"]["topTextColors"][:5]),
        "",
        "## Layout & Section Rhythm Blueprint",
        "- **Top container max-widths:** " + (", ".join(f"`{m['maxWidth']}`" for m in dna["layout"]["topMaxWidths"]) or "none"),
        "- **Common border-radii:** " + (", ".join(f"`{r['radius']}` ({r['count']})" for r in dna["layout"]["topRadii"][:5]) or "0px (sharp)"),
        "",
        "| # | Tag | Height | Padding (T / B) | Bg | Display | Media | Sticky | Heading |",
        "|---:|---|---:|---|---|---|---|---|---|",
    ])
    for s in dna["layout"]["sections"]:
        sticky = "yes" if s["hasStickyChild"] else "-"
        heading = (s["headingText"] or "-").replace("|", "/")
        lines.append(
            f"| {s['index']} | `{s['tag']}` | {s['heightPx']} px | {s['paddingTop']} / {s['paddingBottom']} | `{s['background']}` | {s['display']} | {s['imgCount']} | {sticky} | {heading} |"
        )

    lines.extend([
        "",
        "## Motion & Physics",
        "- **Cubic-bezier curves:** " + (", ".join(f"`{b}`" for b in dna["motion"]["cubicBeziers"]) or "none detected"),
        "- **Transition/animation durations:** " + (", ".join(f"`{d}`" for d in dna["motion"]["durations"]) or "none detected"),
        "",
        "## Captured Filmstrip",
        "- `desktop-1440-fold.png` — initial desktop view",
        "- `mobile-390-fold.png` — initial mobile view",
        "- `scroll-00.png` → `scroll-25.png` → `scroll-50.png` → `scroll-75.png` → `scroll-100.png` — scroll choreography filmstrip",
        "",
        "> **Next step:** Inspect the scroll filmstrip screenshots to record qualitative storytelling beats, hover behaviour, and anti-template moves before adding the entry to `references/dna-library.md`.",
    ])
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Extract Design DNA and a scroll filmstrip from a live URL or HTML file.")
    parser.add_argument("target", help="URL (https://...) or local HTML file path")
    parser.add_argument("--out", default="dna-output", help="Output directory (default: dna-output)")
    args = parser.parse_args(argv)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is not installed. Run:\n  pip install playwright && playwright install chromium", file=sys.stderr)
        return 2

    try:
        url = resolve_target(args.target)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()

        # Desktop context: extract DNA + scroll filmstrip
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        page.goto(url, wait_until="networkidle", timeout=45000)
        page.wait_for_timeout(800)

        page.screenshot(path=str(out_dir / "desktop-1440-fold.png"), full_page=False)
        dna = page.evaluate(EXTRACT_JS)

        max_scroll = max(0, dna["documentHeight"] - 900)
        for pct in (0, 25, 50, 75, 100):
            y = int(max_scroll * (pct / 100))
            page.evaluate(f"window.scrollTo({{ top: {y}, behavior: 'instant' }})")
            page.wait_for_timeout(500)
            page.screenshot(path=str(out_dir / f"scroll-{pct:02d}.png"), full_page=False)
        ctx.close()

        # Mobile context
        mctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        mpage = mctx.new_page()
        mpage.goto(url, wait_until="networkidle", timeout=45000)
        mpage.wait_for_timeout(600)
        mpage.screenshot(path=str(out_dir / "mobile-390-fold.png"), full_page=False)
        mctx.close()

        browser.close()

    (out_dir / "dna.json").write_text(json.dumps(dna, indent=2, ensure_ascii=False), encoding="utf-8")
    (out_dir / "dna-report.md").write_text(build_markdown_report(dna), encoding="utf-8")

    print(f"Design DNA extracted for: {dna['url']}")
    print(f"  Sections found: {dna['layout']['sectionCount']} | H1/Body: {dna['ratioH1ToBody']}x | Fonts: {len(dna['fontsLoaded'])}")
    print(f"  Saved report and scroll filmstrip to: {out_dir.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

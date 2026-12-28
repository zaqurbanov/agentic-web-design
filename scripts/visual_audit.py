#!/usr/bin/env python3
"""Automated visual & DOM audit for built websites at desktop (1440px) and mobile (390px).

Usage:
  python scripts/visual_audit.py index.html
  python scripts/visual_audit.py http://localhost:8000 --out ./audit

Checks:
  - Captures above-the-fold and full-page screenshots at 1440x900 and 390x844
  - Captures a prefers-reduced-motion screenshot at 1440x900
  - Reports console errors, uncaught page errors, horizontal overflow, broken images,
    loaded webfonts, clipped headings (e.g. Azerbaijani diacritics cut off by overflow:hidden),
    and undersized mobile tap targets (< 40px)
  - Writes a structured audit.json summary and exits non-zero when critical issues are found

Requirements:
  pip install playwright && playwright install chromium
"""
import argparse
import json
import pathlib
import sys
from urllib.parse import urlparse


DOM_AUDIT_JS = """
() => {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const docOverflow = document.documentElement.scrollWidth > vw + 1;

  const brokenImages = Array.from(document.images)
    .filter(img => !img.complete || img.naturalWidth === 0)
    .map(img => ({
      src: img.getAttribute('src') || '',
      alt: img.getAttribute('alt') || ''
    }));

  const missingAlt = Array.from(document.images)
    .filter(img => img.getAttribute('alt') === null)
    .map(img => img.getAttribute('src') || '');

  const clippedHeadings = Array.from(document.querySelectorAll('h1, h2, h3'))
    .map(el => {
      const style = getComputedStyle(el);
      const overflowY = style.overflowY;
      const clipped = (overflowY === 'hidden' || overflowY === 'clip') && (el.scrollHeight > el.clientHeight + 2);
      return clipped ? {
        tag: el.tagName.toLowerCase(),
        text: (el.textContent || '').trim().slice(0, 80),
        scrollHeight: el.scrollHeight,
        clientHeight: el.clientHeight
      } : null;
    })
    .filter(Boolean);

  const smallTapTargets = vw <= 480
    ? Array.from(document.querySelectorAll('a, button, input, select, textarea, [role="button"]'))
        .map(el => {
          const rect = el.getBoundingClientRect();
          if (rect.width === 0 || rect.height === 0) return null;
          if (rect.width < 40 || rect.height < 40) {
            return {
              tag: el.tagName.toLowerCase(),
              text: (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 40),
              width: Math.round(rect.width),
              height: Math.round(rect.height)
            };
          }
          return null;
        })
        .filter(Boolean)
        .slice(0, 15)
    : [];

  const fontsLoaded = Array.from(document.fonts || [])
    .filter(f => f.status === 'loaded')
    .map(f => `${f.family} (${f.weight})`);

  const bodyStyle = getComputedStyle(document.body);
  const h1 = document.querySelector('h1');
  const h1Style = h1 ? getComputedStyle(h1) : null;

  return {
    viewport: { width: vw, height: vh },
    documentHeight: document.documentElement.scrollHeight,
    horizontalOverflow: docOverflow,
    scrollWidth: document.documentElement.scrollWidth,
    brokenImages,
    missingAlt,
    clippedHeadings,
    smallTapTargets,
    fontsLoaded: Array.from(new Set(fontsLoaded)),
    typography: {
      bodyFont: bodyStyle.fontFamily,
      bodySize: bodyStyle.fontSize,
      h1Font: h1Style ? h1Style.fontFamily : null,
      h1Size: h1Style ? h1Style.fontSize : null,
      h1LineHeight: h1Style ? h1Style.lineHeight : null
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
        raise FileNotFoundError(f"Target file not found: {path}")
    return path.as_uri()


def audit_viewport(browser, url: str, name: str, width: int, height: int, out_dir: pathlib.Path, reduced_motion: bool = False):
    context = browser.new_context(
        viewport={"width": width, "height": height},
        reduced_motion="reduce" if reduced_motion else "no-preference",
        device_scale_factor=2 if width <= 480 else 1,
    )
    page = context.new_page()
    console_errors = []
    page_errors = []
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda err: page_errors.append(str(err)))

    page.goto(url, wait_until="networkidle", timeout=30000)
    page.wait_for_timeout(600)

    fold_path = out_dir / f"{name}-fold.png"
    page.screenshot(path=str(fold_path), full_page=False)

    full_path = None
    if not reduced_motion:
        full_path = out_dir / f"{name}-full.png"
        page.screenshot(path=str(full_path), full_page=True)

    dom = page.evaluate(DOM_AUDIT_JS)
    context.close()

    return {
        "name": name,
        "reducedMotion": reduced_motion,
        "screenshots": {
            "fold": str(fold_path),
            "full": str(full_path) if full_path else None,
        },
        "consoleErrors": console_errors,
        "pageErrors": page_errors,
        "dom": dom,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Run visual and DOM audit at desktop (1440px) and mobile (390px).")
    parser.add_argument("target", help="Local HTML file path (e.g. index.html) or URL (e.g. http://localhost:8000)")
    parser.add_argument("--out", default="audit-output", help="Directory for screenshots and audit.json (default: audit-output)")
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
        results = [
            audit_viewport(browser, url, "desktop-1440", 1440, 900, out_dir, reduced_motion=False),
            audit_viewport(browser, url, "mobile-390", 390, 844, out_dir, reduced_motion=False),
            audit_viewport(browser, url, "desktop-reduced-motion", 1440, 900, out_dir, reduced_motion=True),
        ]
        browser.close()

    report_path = out_dir / "audit.json"
    report_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    critical_issues = 0
    for r in results:
        dom = r["dom"]
        issues = []
        if r["consoleErrors"]:
            issues.append(f"{len(r['consoleErrors'])} console error(s)")
        if r["pageErrors"]:
            issues.append(f"{len(r['pageErrors'])} uncaught page error(s)")
        if dom["horizontalOverflow"]:
            issues.append(f"horizontal overflow ({dom['scrollWidth']}px > {dom['viewport']['width']}px)")
        if dom["brokenImages"]:
            issues.append(f"{len(dom['brokenImages'])} broken image(s)")
        if dom["clippedHeadings"]:
            issues.append(f"{len(dom['clippedHeadings'])} clipped heading(s)")

        critical_issues += len(issues)
        status = "PASS" if not issues else "FAIL: " + "; ".join(issues)
        print(f"[{r['name']:<22}] {status}")
        if dom["smallTapTargets"]:
            print(f"    note: {len(dom['smallTapTargets'])} mobile tap target(s) under 40px")
        if dom["missingAlt"]:
            print(f"    note: {len(dom['missingAlt'])} image(s) missing alt attribute")

    print(f"\nReport and screenshots saved to: {out_dir.resolve()}")
    return 1 if critical_issues > 0 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

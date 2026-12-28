#!/usr/bin/env python3
"""Check a three-colour palette (field, ink, spark) for contrast and usable roles.

Usage:
  python palette_check.py FIELD INK SPARK            e.g. python palette_check.py "#020930" "#F2F2F2" "#FF5A1F"
  python palette_check.py --json palettes.json       a list of {"name", "field", "ink", "spark"}

field = the dominant background colour, ink = text and the second colour,
spark = the one vivid accent. Prints WCAG contrast ratios, which text colour
reads on the spark, whether a spark button stands out from the field, and a
deeper or lighter spark for buttons when it does not.
"""
import colorsys, json, sys


def rgb(h):
    h = h.strip().lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def hexs(c):
    return '#%02X%02X%02X' % tuple(round(max(0, min(1, v)) * 255) for v in c)


def lum(c):
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def hue(c):
    return colorsys.rgb_to_hls(*c)[0] * 360


def shift(c, toward_dark, target_vs, need):
    """Move lightness of c until ratio(c, target_vs) >= need; return new colour or None."""
    h, l, s = colorsys.rgb_to_hls(*c)
    for _ in range(100):
        l = l - 0.01 if toward_dark else l + 0.01
        if not 0 <= l <= 1:
            return None
        n = colorsys.hls_to_rgb(h, l, s)
        if ratio(n, target_vs) >= need:
            return n
    return None


def check(name, field, ink, spark):
    F, I, S = rgb(field), rgb(ink), rgb(spark)
    white, black = (1, 1, 1), (0, 0, 0)
    out = {"name": name, "field": field, "ink": ink, "spark": spark}
    out["ink_on_field"] = round(ratio(I, F), 2)
    out["spark_vs_field"] = round(ratio(S, F), 2)
    # best text on the spark among ink, field, white, black
    cands = {"ink": I, "field": F, "white": white, "black": black}
    best = max(cands, key=lambda k: ratio(cands[k], S))
    out["text_on_spark"] = best
    out["text_on_spark_ratio"] = round(ratio(cands[best], S), 2)
    out["hue_gap"] = round(min(abs(hue(S) - hue(F)), 360 - abs(hue(S) - hue(F))))
    notes = []
    if out["ink_on_field"] < 4.5:
        notes.append("ink on field is below 4.5:1; use it for large text only or change it")
    if out["spark_vs_field"] < 3:
        dark_field = lum(F) < 0.2
        alt = shift(S, toward_dark=not dark_field, target_vs=F, need=3)
        notes.append("spark button does not stand out from the field (< 3:1)"
                     + (f"; for buttons try {hexs(alt)}" if alt else "; keep the spark for decoration and use ink for buttons"))
    if out["spark_vs_field"] >= 4.5:
        notes.append("spark can also be used for text on the field")
    out["notes"] = notes
    return out


def main(argv):
    if len(argv) >= 3 and argv[1] == '--json':
        rows = [check(p.get("name", ""), p["field"], p["ink"], p["spark"]) for p in json.load(open(argv[2], encoding='utf-8'))]
    elif len(argv) == 4:
        rows = [check("palette", *argv[1:4])]
    else:
        print(__doc__)
        return 1
    for r in rows:
        print(f'{r["name"]:<28} field {r["field"]} ink {r["ink"]} spark {r["spark"]} | ink/field {r["ink_on_field"]:>5} '
              f'| spark/field {r["spark_vs_field"]:>5} | on spark: {r["text_on_spark"]} {r["text_on_spark_ratio"]} | hue gap {r["hue_gap"]}°')
        for n in r["notes"]:
            print('    -', n)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

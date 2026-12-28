# Colour: two calm, one loud

## How to choose a palette (do this for every site)

Name three roles:
- **Field:** the colour that covers most of the page. It sets the mood. It may be dark (navy, plum, forest, graphite), pale (cream, bone, frost), or even a saturated colour (cobalt, clay red, butter yellow, bubblegum pink).
- **Ink:** text and the second colour. Usually a near-white on a dark or saturated field, or a near-black on a pale one.
- **Spark:** one vivid colour used in very few places.

Steps:
1. Take the field from the subject's world (the product, the place, the material, the time of day), not from a trend.
2. Pick the spark from the opposite side of the colour wheel. In the 21 collected palettes the hue gap between field and spark is usually 125–180°: navy with safety orange, cobalt with volt lime, forest with hot pink, butter yellow with cobalt, plum with coral. Smaller gaps (65–110°) still work when the spark is much brighter than the field (polar night with aurora green). A spark of the same hue works only as a light glow on a deep field (violet with pearl lilac: "it glows").
   - **Existing brand palette exception:** When a real business already owns recognizable brand colours that sit close on the colour wheel (`< 65°`, e.g., deep espresso with crimson, charcoal with amber, or forest green with moss), keep brand fidelity as long as contrast passes (`≥ 3:1` for buttons/graphics, `≥ 4.5:1` for text). On secondary accent zones where the spark fails contrast against a supporting colour, switch the primary button to the calm ink colour (cream, white, or near-black) instead of forcing the brand spark.
3. Put the spark on the hero object itself (the shoe, the jacket, the astronaut's suit, the northern lights, the pool water), then on one word of the headline and on the main button or badge. Nowhere else. The phrase in the reels is the method: "two colours look good, the third one makes it pop / fly / burn / bloom".
4. Run `scripts/palette_check.py FIELD INK SPARK`. Keep ink on field at 4.5:1 or more and spark against field at 3:1 or more; use the text colour it suggests on the spark. On bright sparks (lime, yellow, orange, coral, pink) that is almost always the dark colour, not white; white works on deep sparks such as cobalt.
5. If the spark fails against the field, use the deeper or lighter version the script suggests for buttons and keep the bright one for decoration.

Fashionable palettes fail too: in the collection, bubblegum pink with cherry red text measures 3.1:1 and its lemon spark 1.9:1 against the field; clay red with bone text 3.8:1. They look good in a reel and are hard to read on a page. Check, do not trust.

The same reels add one motion idea after the colour, matching the mood word: zero gravity so the cards float around the figure ("pops"), a tethered astronaut you can grab and throw ("flies"). Choose the mood word first; it guides both the spark and the motion.

The full collection with roles and where each spark sits is in `palettes.json`; use it for starting points, then adapt to the brand.

Two calm colours set the mood; a third, vivid one makes people stop.

1. **A deep colour** for the background, taken from the subject's world.
2. **A pale tint** related to it, for text and soft surfaces.
3. **One vivid accent** that contrasts with both.

Use the accent in only a few places, and make them belong together:
- the one word of the headline that carries the meaning,
- the main card or button,
- something real inside the photo (the flower, the water, the jacket).

The third one matters most: when the photo already contains the accent, page and picture read as one design. Choose or generate the photo with that in mind.

## Starting palettes

| Mood | Deep | Pale | Accent | Example |
|---|---|---|---|---|
| alive | `#12302A` forest | `#DDE6DA` sage | `#FF2E8A` hot pink | flower studio |
| escape | `#2B1710` cocoa | `#EAD8C8` sand | `#19D3C5` turquoise | canyon hotel |
| fearless | `#2C3540` storm | `#DCE7F0` pale sky | `#FFD21F` sun yellow | rain jackets |

| unstoppable | `#092742` navy | `#FEFFFA` ghost white | `#D4F800` neon pear | tennis club |
| fast | `#404147` cool grey | `#FEFFFA` ghost white | `#054861` freezing blue | ski school |
| electric | `#04183B` galactic | `#2C92E5` true blue | `#E01F9E` magenta | track cycling |

| fresh | cocoa | cream | aqua | winter jackets |
| fearless | cobalt | ice | hot pink | boxing gym |
| fast | aubergine | lilac | electric lime | grocery delivery |

(Colour values for the last three rows could not be read reliably from the video; choose and measure your own.)

- The strongest use: recolour the product itself (the jacket, the gloves, the shopping bag) to the accent, and repeat it in one headline word and the main card or badge.
- The page can be pale instead of dark: then the accent is the deep, saturated one (the ski school).
- A photo that is nearly one colour (black-and-white snow, a blue velodrome) lets one recoloured item, such as a jacket or a helmet, carry the accent.
- Neon pear reads well on navy (about 12:1) but vanishes on white (1.2:1). White on the magenta is about 4.3:1, so use it there only for large or bold text.

These are examples of the method, not a menu. Derive colours from the business, its brand first if it has one.

## The main button

Readable text is not enough: the button itself must stand out from the page, at least 3:1 against every background it sits on. A bright accent on a pale page often fails this (coral on pale mint is about 2.3:1) even when its label passes. Use a deeper shade of the accent for the button there, and keep the bright one for dark sections and decoration.

## Text on the accent

White text fails on bright accents: about 3.5:1 on the pink (large text only), under 2:1 on the turquoise and the yellow. Put the deep colour on the accent instead (about 4.1:1 on the pink, so large or bold text; 8.6:1 or better on the other two). Calculate the ratio for any new palette.

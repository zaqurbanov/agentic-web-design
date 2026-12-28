# Benchmark Briefs & Postmortem Loop

Use these three fixed briefs to test whether a change to `SKILL.md`, `agents/`, `references/` or `patterns/` actually improves output quality. Always compare new screenshots side-by-side against the previous run.

## Fixed benchmark briefs

### 1. Craft Hospitality — Baku Coffee Roaster (Azerbaijani)
- **Business:** Small-batch specialty coffee roaster & tasting bar in Baku.
- **Visitor:** Local coffee drinkers and tourists looking for roast origin, tasting hours, and beans to buy.
- **Primary action:** Reserve a tasting table or order a 250 g bag.
- **Why this tests the skill:** Tests Azerbaijani diacritics (`Ə, ğ, İ, Ş, Ç, Ü`), warm editorial rhythm, hover-reveal menu rows, and a single central idea drawn from roasting stages.

### 2. Service & Trust — Dental Clinic (Azerbaijani / Bilingual)
- **Business:** Modern aesthetic & family dental clinic.
- **Visitor:** Anxious first-time patient comparing prices, doctors, and hygiene before booking.
- **Primary action:** Book an initial consultation (WhatsApp or time-slot picker).
- **Why this tests the skill:** Tests `references/service-business.md`, calm honest hierarchy, upfront pricing tables, and mobile bottom CTA bar ergonomics at 390 px.

### 3. Quiet Premium — Interior Design Studio (English)
- **Business:** Residential & boutique hotel interior architecture studio.
- **Visitor:** Homeowners and developers evaluating past spaces and material craft.
- **Primary action:** Request a private consultation.
- **Why this tests the skill:** Tests `references/premium-editorial.md`, asymmetric 60/40 layouts, sticky scroll storytelling, and Prototype Mode when real photography is absent.

## Postmortem log template

Copy this block after every benchmark test run:

```markdown
### Run YYYY-MM-DD — [Benchmark #] — [Change tested]
- **Audit result:** `visual_audit.py` PASS/FAIL | `design-critic` verdict: PASS/FAIL
- **Axis scores:** Hero _/5 | Rhythm _/5 | Originality _/5 | Type/Diacritics _/5 | Contrast _/5 | Mobile/Motion _/5
- **What improved:**
  - ...
- **What still looked weak / generated:**
  - ...
- **Action taken (promote to rule or pattern):**
  - Updated `SKILL.md` / `patterns/<file>` / `agents/design-critic.md`
```

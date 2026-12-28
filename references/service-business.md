# Service businesses: clinics, coaches, studios, local trades

People choosing a dentist, a therapist or a web designer are often anxious or wary. The page earns trust by being specific, calm and honest, and by showing the visitor that their worry is understood.

## Tone
- Calm, plain promises the business can keep: "We do not rush decisions and do not promise the impossible." "We discuss your treatment plan and costs before we start."
- Name what people dislike about the trade and rule it out, for example as struck-through words under "What you won't get": ~~Jargon.~~ ~~Inflated prices.~~ ~~Chasing replies.~~
- For personal services, an empathy section ("Do you recognise this?") with short cards in the visitor's own words ("Lots of crying, little rest"), each leading to how the service helps.

## Specific facts, not slogans
- Numbers that mean something to the visitor and can be checked: "First visit: up to 60 min", "Microscope magnification: up to 25×", "684 m from the beach". A row of vague numbers ("5 steps", "100% care") reads as filler.
- Prices up front as "from …" per service, in a plain numbered list with a small icon each, and a note on what changes the price.
- Fixed packages with fixed prices where the business offers them.
- The team: real photos and names, and how they work together ("one plan, coordinated across specialists").

## Show the subject, explain it
A model of the thing being treated, repaired or built can teach: an engine, a roof, a joint or a tooth that rotates and can be cut open to show what is inside, with tabs per service changing what is shown, and "drag to rotate" hints. Keep a still image and plain text for phones that cannot run it.

## Near the main action
- One clear action ("Book an appointment") with a secondary one ("All specialties").
- Required notes close to it in small but readable text ("Contraindications apply. Specialist consultation required." where the law asks for it).
- Phone number tappable in the header on phones.
- **Upfront transparency removes friction:** Place unavoidable fees, surcharges, service charges, deposit rules, parking/access constraints, and peak-time booking warnings right beside prices and CTAs — never buried at checkout or in a footer. Examples: a clinic showing consultation fees before intake, a venue noting a service fee above the price list, a SaaS product showing seat minimums beside the pricing toggle, or a repair trade stating call-out fees up front.
- **Honest draft/unconfirmed states:** During concept or staging builds when real phone numbers, booking links, prices or legal quotes are still awaiting owner sign-off, mark them visibly (e.g., a quiet "To confirm" badge) and make unconfirmed action buttons honest (`aria-disabled="true"` with a brief explanation on click) rather than wiring fake numbers or silently broken links.

## Two strong examples (GSAP showcase, measured)

**A tattoo studio in London (Sonder).** A model for any business where people arrive nervous (medicine, beauty, therapy, first-time customers).
- The first promise is about feeling safe: "We started Sonder to bring a sense of safety, …", each word sharpening from a blur as it is read.
- A "Book a session" button stays fixed at the bottom centre of the screen through the whole page.
- Values as a stacked word list that scrolls through ("Bespoke / Culture / Collaboration / Precision"), the current word dark and the rest pale, with the studio's own tattoo drawings around it as decoration.
- Each artist gets a full section: the name in huge serif type with the artist's cut-out photo standing between first and last name, their styles in a line of italic serif ("Black & Grey · Illustrative · Fine Line"), a short calm bio, a quote in their words, and "View Alex's portfolio".
  - When the name is split into separate elements (first name, photo, last name) laid out with flex and `gap:0`, the words touch once the photo drops below them on a phone ("AnnaSmith"). Give the row a `column-gap` (about 0.8rem) in the narrow layout, or keep the two words in one element there.
- Palette: dusty pink field, deep green panels, plum for the opening screen; the header takes the tint of the section under it. Serif display 180 px, weight 700, line height 0.8; body 20 px. Easing cubic-bezier(0.22, 0.85, 0.3, 1).
- A small, polite cookie pill instead of a banner over the content.

**A general contractor in Philadelphia (One Worth).**
- The company name fills the first screen in huge letters; on scroll, a real house rises up from behind and through the letters. "One contractor for every trade." Two actions side by side: "Get my free estimate" and the phone number written out.
- The page then turns dark and the same house is redrawn as gold blueprint lines while a numbered list walks through the process (free estimate visit, fixed-price quote, permits, build, final walkthrough) with a large percentage counter showing how far along the walk is.
- The enquiry starts with an easy question: "What's the project? Pick any that apply", as large tappable cards with an icon each (kitchen, bathroom, basement, electrical, plumbing, something else). Beside it: what happens next in three plain steps (we call you back, we visit and measure, you get a fixed price) and the phone number in large type for those who prefer to talk.
- Services as numbered cards (/01 Kitchen remodelling …) that stack as you scroll, each with what is included and small tags.
- Easing: cubic-bezier(0.22, 1, 0.36, 1) for entrances, cubic-bezier(0.65, 0, 0.35, 1) for travel.

## Warm and personal (coaches, family services)
Tilted photo cards with a small icon, a round "free first talk" stamp, a slow marquee of the service's three verbs, soft shapes in the background, a friendly hand-drawn house as the logo. Warmth comes from the person's own photos and words.

## Failure seen in award-winning clinic work
Very wide letter-spacing on body text and headings looks refined on a large screen but breaks words and prices on a phone ("impla nts", "82,0…"). Keep letter-spacing near normal for anything longer than a short label, and check every price and word at 390 px.

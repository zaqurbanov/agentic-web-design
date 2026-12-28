# Multilingual sites, SEO and technical handover

Use this reference whenever a site serves more than one language, targets search traffic, or is preparing to go live.

## 1. Multilingual structure
- **URL strategy over hidden state:** For live, searchable sites, give each language its own URL path (`/en/`, `/az/`, `/de/`) so search engines index every locale and visitors can share a link in their own language. A client-side switcher (`localStorage` / in-memory dictionary) is fine for quick prototypes or single-page tests, but note this clearly during handover.
- **Document metadata:** Update `<html lang="...">`, `<title>`, and `<meta name="description">` when the language changes. Add `<link rel="alternate" hreflang="..." href="...">` plus `x-default` for multi-URL sites.
- **Logical CSS for RTL readiness:** When a site includes or may add right-to-left languages (Arabic, Hebrew, Persian), use logical properties (`padding-inline`, `margin-inline`, `inset-inline-start`, `border-inline-start`, `text-align: start`) instead of `left`/`right`, and set `dir="rtl"` on `<html>`.
- **Translation completeness audit:** Before handover, verify programmatically that every key present in the markup exists in *every* language dictionary, and check for stray hardcoded strings mixed into untranslated elements (review counts, dates, units, `aria-label`s, button states, toast messages).
- **Locale-aware formatting:** Format numbers, currencies, dates and live clocks with `Intl.DateTimeFormat` / `Intl.NumberFormat` and explicit `timeZone` when showing a business's local open/closed status (e.g., an international hotel, a clinic, a 24/7 support desk, a venue).

## 2. Search & sharing essentials (SEO)
- **One clear `<h1>` per page** matching the page's core promise, followed by semantic heading order (`h2` → `h3`).
- **Unique `<title>` (≤ 60 chars) and meta description (≤ 155 chars)** per page and language.
- **Open Graph & social cards:** `og:title`, `og:description`, `og:image` (1200×630), `og:url`, and `og:type` so links look intentional when shared in messengers.
- **Structured data (JSON-LD):** Match the business type honestly — `LocalBusiness` (address, openingHours, priceRange, telephone), `Organization`, `Product` (price, availability), `Service`, or `FAQPage`. Never put unconfirmed prices, fake ratings, or invented reviews inside schema markup.
- **Crawlability:** Include `canonical` links, `robots.txt`, and `sitemap.xml` before launch.

## 3. Technical handover checklist
Before declaring a site ready to launch, verify and list the status of each item:
- **Domain & HTTPS:** Custom domain connected, SSL certificate active, `www` / non-`www` redirect consistent.
- **Performance:** Oversized raw photos converted to WebP/AVIF at displayed sizes, `width` and `height` set on every image to prevent layout shift, below-the-fold media lazy-loaded, hero image prioritised (`fetchpriority="high"`).
- **Forms & contact links:** Every `tel:`, `mailto:`, WhatsApp or booking form tested end-to-end with real destinations (unconfirmed draft numbers stay clearly marked and non-deceptive).
- **Error & edge states:** Friendly 404 page, form validation/error/success messages, and confirmation that the site stays readable if JavaScript fails or loads slowly.
- **Analytics & privacy:** Minimal privacy-friendly analytics (only if requested) and a polite cookie/consent notice where laws require it.
- **Owner confirmation list:** Separate confirmed facts from items awaiting client approval (prices, hours, legal notices, logo vectors, real photos, review permissions).

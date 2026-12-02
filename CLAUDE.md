# CLAUDE.md — Banana Highland website

Context for Claude Code sessions working on this repo. Read it before changing anything.

## What this is

The sales and conversion website for **Banana Highland by Uvest** (Uvest Realty, uvest.homes), live at **https://bananahighland.africa** (deployed on Vercel from `main`). Banana Highland is a **residential estate** in Ilishan-Remo, Ogun State. Buyers own a titled plot. Joining the plantain farming programme is **optional**, and the farming earns harvest income while the land appreciates.

The page's single job is **converting visitors into leads and buyers**. Every section should push towards "Reserve my plot" or "Book inspection".

- Owner: Adeniyi Babajide (adeniyi@uvest.homes)
- Sales Lead (receives leads): Godwin Akinkunmi (godwin@uvest.homes)
- Sales phone: 0810 038 5559
- Office: 14B HiTech Estate, Lagos Business School, Eti-Osa, Lekki, Lagos

## SEO and sharing

`<head>` sets the canonical URL and Open Graph tags to `https://bananahighland.africa/`, with `img/hero.jpg` as the share image (WhatsApp, Facebook and LinkedIn previews). If the domain changes, update them together.

## Structure

- `index.html` is the whole site: HTML, CSS and JS in one file, with no framework and no build step
- `img/` holds the photos (from the official BH brochure) and logos
- `scripts/build-preview.py` builds `dist/preview.html` with images embedded as data URIs (for previews only)

Keep it a dependency-free static page unless asked otherwise. Fonts come from Google Fonts.

## The SETTINGS block (top of the main script)

`CFG` and `PLOTS` hold every editable business value: offer end date, calculator starting values, inflation, survey fee, Zoho keys, plot sizes and prices. **Never hard-code these anywhere else.** Derive everything from these objects. (The only exception is the `<meta>` description and Open Graph text in `<head>`, which can't run script: update them by hand when prices change.)

Current values (December 2026 campaign):
- **Special offer until 20 Dec 2026, 23:59 WAT** (`CFG.offerEnds`): 300 sqm ₦1,620,000 · 500 sqm ₦2,000,000
- **List prices from 21 Dec 2026** (`list`): 300 sqm ₦2,835,000 · 500 sqm ₦3,500,000. After `offerEnds` the page switches to list prices by itself and hides the countdown.
- **Bulk** sizes are priced from the 500 sqm plot: plots × 500 sqm price × (1 − `disc`), rounded to ₦50,000. 1 acre (6 plots, 5% off) ₦11,400,000 offer / ₦19,950,000 list; 1 hectare (15 plots, 7.5% off) ₦27,750,000 offer / ₦48,550,000 list. The discounts are a recommendation pending Finance (see open items).
- Survey fee: ₦450,000 per 300–700 sqm plot. The development fee is communicated when development starts.
- Calculator starting values (buyers can move every one): land growth 15% a year (presets 8% / 15% / 25%, slider 0–40%), harvest income 5% a year of the price paid from year 2 (slider 0–20%, **placeholder, awaiting Finance**), holding 5 years (1–15)
- Inflation: 14.06%, NBS headline inflation for October 2026 (`CFG.inflation`). Update it monthly when NBS publishes. The chart's "cost of living" line and the side-by-side comparison (cash, needed to keep up, Banana Highland) use it; the page shows the inflation effect and never claims the plot "beats inflation" or is an investment.

## Hard rules

### Compliance (non-negotiable)
- Banana Highland is a **residential estate**, not an agricultural investment scheme. Never describe the farming as an investment product, and never promise, guarantee or imply fixed returns.
- Farming income is always "illustrative", "varies with harvest and market", "not guaranteed". Keep the calculator disclaimer and the footer disclaimer intact.
- Wording around farming returns must stay conservative: a written opinion from securities counsel on collective investment scheme (CIS) classification is a gate before pushing yield figures publicly.
- Don't invent testimonials, sales figures, buyer names, purchase notifications, awards or credentials. The recent-sales line in the strip under the hero (`CFG.recentSales`) shows real sales only: Closed Won deals from Zoho CRM, first name and last initial, approved by the owner before they go up. Never pad the list or assign dates Sales hasn't confirmed. It stays hidden while the list is empty. The only proof points are Uvest's stated figures (15+ projects, 2,113 clients served (counts up from 10 when scrolled into view), 500+ sales partners) and sales claims the owner supplies.

### Formatting
- Currency is always Naira with the ₦ sign and thousand separators (₦1,350,000), never `$` and never `N`. Use the `N()` helper.

### Brand (Banana Highland identity)
- Greens: `#027E41` (primary), `#13592D` (deep), `#7FC241` (lime). Plantain yellow only for harvest and income accents.
- Typography: DaCherry (brush, primary) and Avenir per the brand book. On the web we use **Caveat Brush** as the DaCherry stand-in (short accent phrases only) and **Nunito Sans** for Avenir.
- Uvest purple `#6f349c` is the parent brand; use it only for small "by Uvest" marks, never as the page's main colour.
- Tone: confident, warm, plain English, no hype.

## Zoho CRM lead form

The form posts to Zoho CRM's `WebToLeadForm` (crm.zoho.com, US data centre):
- Webform: **"Banana Highland Website"**, ID `6139783000005560001`, module Leads, layout Standard
- Record owner: Godwin Akinkunmi; Zoho emails the owner on every submission
- Field names sent: `First Name`, `Last Name`, `Phone` (the Leads module has no Mobile field), `Email`, `Description`, `LEADCF5` (the "product name" custom field = "Banana Highland (website)"), `Lead Status` = New, honeypot `aG9uZXlwb3Q` (must stay empty)
- `Description` carries the plot choice, inspection date, location, referral code, calculator result and message
- After submitting, the buyer is redirected to `https://uvest.homes` (change the webform's return URL in Zoho and in `CFG.zoho.returnURL` together)
- **Location URLs:** Zoho silently drops submissions from pages not listed as the form's location URLs. The list is currently `https://bananahighland.africa` and `https://www.bananahighland.africa` (each with and without a trailing slash), `https://bananahighland.vercel.app` (both forms), `https://uvest.homes` and Zoho's smart URL. **Add every new domain or path that hosts the page** (Setup > Channels > Webforms > Banana Highland Website > Form location) before going live there.
- **Keys change when the form is edited:** updating the webform regenerated `xnQsjsdp` / `xmIwtLD`. After any change to the webform in Zoho, copy the fresh values from its source code into `CFG.zoho`.
- If the browser never leaves the page (submission blocked, e.g. in a sandboxed preview), the WhatsApp backup appears after 6 seconds
- If the Zoho keys are missing or the post fails, the form falls back to a pre-filled WhatsApp message to the sales line, so no lead is lost

The `xnQsjsdp` / `xmIwtLD` keys are public form identifiers, so committing them is fine.

## Testing

Before every merge:
1. Serve locally and check widths of 1280px, 720px and 390px. There must be no horizontal scroll, and every image must load.
2. Test the lead form **without creating real CRM records**: intercept the POST to `crm.zoho.com/**` with Playwright, check the fields above are present, then abort the request.
3. Check the calculator against a hand-worked case. 1 × 500 sqm at the ₦2,000,000 offer, 15% growth, 5% harvest, 5 years, farming on: land value ₦4,022,714 + harvest income ₦400,000 = **₦4,422,714** (+121%). "Where your money could be" box at 14.06% inflation: kept as cash ₦2,000,000 (buys what ₦1,036,008 buys today), needed to keep up with prices ₦3,861,xxx, in Banana Highland ₦4,422,714. During the offer, results, chart and box also show the day-one gain against the list price (same land from 21 Dec ₦3,500,000, +₦1,500,000); projections still grow from the price paid, never from the list price.
4. Check that light and dark themes both read well.

## Open items

- [ ] Finance to confirm the calculator starting values (land growth and harvest income %) in `CFG.calc`
- [ ] Finance (Lola) to approve the bulk discounts (acre 5%, hectare 7.5%) against the internal pricing model before they're promoted
- [ ] Update `CFG.inflation` when NBS publishes November 2026 inflation (mid-December)
- [ ] Securities counsel sign-off on public farming-return figures (CIS gate) before any paid promotion
- [ ] Confirm the hero sales claims ("12 plots gone before pre-launch", "7 sold in the first 48 hours") are still current
- [ ] Add a "Banana Highland Website" option to Zoho's Lead Source picklist, then send `Lead Source` from the form
- [ ] Add acre and hectare to Zoho's "Preferred Plot Size" field, then map the plot choice to it
- [ ] Thank-you page on uvest.homes, then point the webform return URL to it
- [ ] Web-sized logo exports from the designer (the source PNGs are 24,150 px wide)
- [ ] Analytics (GA4 or Meta Pixel) and a Uvest favicon, once the owner provides IDs
- [ ] Payment-plan details (deposit, months) once Sales confirms them; currently "ask for the estate pack"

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

`CFG` and `PLOTS` hold every editable business value: deadline, calculator scenario rates, survey fee, Zoho keys, plot sizes and prices. **Never hard-code these anywhere else.** Derive everything from these objects.

Current values:
- Pre-launch prices: 300 sqm ₦850,000 · 500 sqm ₦1,350,000 · 1 acre ₦7,500,000 (6 × 500 sqm) · 1 hectare ₦19,000,000 (15 × 500 sqm)
- Deadline: 31 Dec 2026 23:59 WAT
- Survey fee: ₦450,000 per 300–700 sqm plot. The development fee is communicated when development starts.
- Calculator scenarios (**placeholders, awaiting Finance**): land growth 8% / 15% / 25% per year; net harvest profit ₦60 / ₦140 / ₦240 per sqm per year, paid from year 2

## Hard rules

### Compliance (non-negotiable)
- Banana Highland is a **residential estate**, not an agricultural investment scheme. Never describe the farming as an investment product, and never promise, guarantee or imply fixed returns.
- Farming income is always "illustrative", "varies with harvest and market", "not guaranteed". Keep the calculator disclaimer and the footer disclaimer intact.
- Wording around farming returns must stay conservative: a written opinion from securities counsel on collective investment scheme (CIS) classification is a gate before pushing yield figures publicly.
- Don't invent testimonials, sales figures, awards or credentials. The only proof points are Uvest's stated figures (15+ projects, 1,000+ clients, 4,000+ realtors) and sales claims the owner supplies.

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
3. Check the calculator against a hand-worked case. Base scenario, 1 × 500 sqm, 5 years, farming on: land value ₦2,715,332 + harvest income ₦280,000 = **₦2,995,332** (+122%).
4. Check that light and dark themes both read well.

## Open items

- [ ] Finance to confirm the calculator scenario rates; replace the placeholders in `CFG.scen`
- [ ] Securities counsel sign-off on public farming-return figures (CIS gate) before any paid promotion
- [ ] Confirm the hero sales claims ("12 plots gone before pre-launch", "7 sold in the first 48 hours") are still current
- [ ] Add a "Banana Highland Website" option to Zoho's Lead Source picklist, then send `Lead Source` from the form
- [ ] Add acre and hectare to Zoho's "Preferred Plot Size" field, then map the plot choice to it
- [ ] Thank-you page on uvest.homes, then point the webform return URL to it
- [ ] Web-sized logo exports from the designer (the source PNGs are 24,150 px wide)
- [ ] Analytics (GA4 or Meta Pixel) and a Uvest favicon, once the owner provides IDs
- [ ] Payment-plan details (deposit, months) once Sales confirms them; currently "ask for the estate pack"

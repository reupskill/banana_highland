# Banana Highland — sales website

The conversion website for **Banana Highland by Uvest**, a residential estate in Ilishan-Remo, Ogun State. Each plot is titled to its owner, and until they build, professional farmers can grow plantain on it.

The page sells plots at pre-launch prices and captures leads straight into Zoho CRM.

## What's on the page

- Hero with pre-launch prices and a countdown to **31 December 2026**
- "Watch your plot go to work": a season-by-season story (buy → plant → grow → harvest → build)
- **Returns calculator**: land appreciation plus harvest income, with cautious, base and strong scenarios, year by year
- Location: drive times to Babcock University, Gateway Agro-Cargo Airport, Industrial Platform Remo and Gateway Aviation Village
- Pricing drawn to true scale (300 sqm, 500 sqm, 1 acre, 1 hectare)
- Who it's for, Uvest track record, FAQ
- Lead form → **Zoho CRM** (Leads module, "Banana Highland Website" webform)

## Run it

It's a static site: one HTML file plus the `img/` folder, with no build step and no dependencies.

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

To deploy, upload `index.html` and `img/` to the web root (e.g. `uvest.homes/banana-highland/`).

## Edit prices, rates or dates

Everything Finance or Sales may need to change is in **one block** at the top of the script in `index.html`. Search for `SETTINGS`:

| Setting | What it controls |
|---|---|
| `deadline` | End of pre-launch pricing (countdown) |
| `scen` | Calculator scenarios: `appr` = land growth per year, `farm` = net harvest profit per sqm per year from year 2 |
| `surveyFee` | Registered survey fee per 300–700 sqm plot |
| `zoho` | Zoho CRM webform keys (already connected) |
| `PLOTS` | Plot sizes, prices and bulk savings |

> The calculator rates are **illustrative placeholders** until Finance confirms them.

## Single-file preview

```bash
pip install pillow
python3 scripts/build-preview.py   # writes dist/preview.html with images embedded
```

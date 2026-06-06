---
name: local-seo-website
title: "Local SEO Website Builder"
version: 1.0.0
description: >
  Build a complete local SEO website for any service-area business in hours, not
  weeks. Generates a full static site with city landing pages, service pages,
  schema markup, Cloudflare Pages deployment, Google Business Profile setup,
  and a post-launch 10-item SEO checklist.
price: 99
category: marketing
tags: [seo, local-business, cloudflare, html, schema, google-business, website]
triggers:
  - "build a website"
  - "local SEO"
  - "city landing pages"
  - "Google Business Profile"
  - "service area website"
compatible_with: [hermes-agent, claude-code]
requirements:
  tools: [wrangler CLI ("npm install -g wrangler"), Python 3]
  accounts: [Cloudflare, Formspree (free), Google Search Console, Google Analytics]
---

# Local SEO Website Builder

A proven system to build and rank a local service business website — plumber,
roofer, HVAC, electrician, landscaper, or any trade. Includes competitor research,
full page generation, schema markup, Cloudflare deployment, and GBP setup.

## What This Skill Builds

- **Homepage** — H1-optimized, trust signals, services grid, reviews, FAQs
- **Service pages** — one per service (emergency, repair, install, etc.)
- **City landing pages** — one per suburb/city in your area (40+ pages auto-generated)
- **Schema markup** — LocalBusiness, FAQPage, Service on every page
- **Sitemap + robots.txt** — auto-generated via Python
- **Contact form** — Formspree (free, no backend needed)
- **Cloudflare Pages deployment** — free CDN, automatic HTTPS, great Core Web Vitals

## Setup

### What You Need Before Starting

Tell Ted:
1. Business name, owner name, phone number, email
2. Physical address (for Google verification only — not displayed publicly)
3. Service area — cities/radius
4. Brand colors — from business card or logo
5. Services list
6. Existing domain or "need to register one"

### Cloudflare API Token

1. Go to [dash.cloudflare.com/profile/api-tokens](https://dash.cloudflare.com/profile/api-tokens)
2. Create Token → use "Edit Cloudflare Workers" template
3. Add permissions: Account → Cloudflare Pages → Edit, Zone → DNS → Edit
4. Account Resources → All accounts, Zone Resources → All zones
5. Copy the token and give it to Ted

That's it. Ted handles everything else autonomously.

## The Build Process

### Phase 1 — Competitor Research
Ted visits top 3–5 local competitors to identify:
- Which services rank in your market
- Trust signals that convert (license #, response time, flat-rate pricing, guarantees)
- City pages to target
- H1 and title patterns that perform

### Phase 2 — Site Generation
Python scripts generate every page automatically. No hand-coding:

```python
# Example: generate all city pages
cities = [
    ("Portland", "OR", "portland", "Multnomah"),
    ("Beaverton", "OR", "beaverton", "Washington"),
    # ... 40 more
]
generate_city_pages(business_info, cities, output_dir="locations/")
```

Each city page gets unique:
- Meta title: `[Service] in [City, State] | [Brand] | [Phone]`
- H1: `Plumber in [City], [State]`
- Body copy with local mentions
- City-specific JSON-LD schema
- Links to nearby cities (internal linking)

### Phase 3 — Schema on Every Page

```json
{
  "@type": ["Plumber", "LocalBusiness"],
  "name": "Your Business",
  "telephone": "+15551234567",
  "areaServed": ["Portland", "Beaverton", "Gresham"],
  "openingHoursSpecification": [{"opens": "00:00", "closes": "23:59"}]
}
```

### Phase 4 — Deploy to Cloudflare Pages

```bash
npx wrangler pages project create your-business --production-branch main
npx wrangler pages deploy . --project-name your-business --branch main
```

Custom domain connected automatically via Cloudflare DNS API.

## Post-Launch SEO Checklist (10 Items)

| # | Task | Who |
|---|------|-----|
| 1 | Submit sitemap to Google Search Console | Ted |
| 2 | Add Cloudflare `_headers` cache file | Ted |
| 3 | Embed license numbers in footer + schema | Ted |
| 4 | Verify mobile layout | Ted |
| 5 | Google Analytics GA4 embed | Client sends ID → Ted embeds |
| 6 | Search Console HTML verification | Client downloads file → Ted deploys |
| 7 | Google Business Profile full setup | Client (checklist provided) |
| 8 | Formspree contact form | Client signs up → sends endpoint → Ted embeds |
| 9 | Citations: Yelp, Angi, BBB, Thumbtack, HomeAdvisor | Client |
| 10 | 10+ job photos on GBP | Client |

## Google Business Profile Setup (Key Steps)

1. Go to [business.google.com](https://business.google.com) → Add business
2. Select **"Service area business"** — do NOT show address publicly
3. Primary category: exact trade (e.g., "Plumber")
4. Add 3–4 secondary categories
5. Write a keyword-rich 250-word description
6. Add all services individually in the Services tab
7. Pre-populate Q&A with 4–5 FAQs
8. Aim for 10 reviews in first 30 days — ask customers via text

## What This Typically Costs Clients Elsewhere

- Freelance web designer: $2,000–$8,000
- SEO agency: $1,500–$5,000/month
- Same result with this skill: one afternoon + hosting ($0 on Cloudflare free tier)

## SEO Patterns That Win

- **Title format:** `[Service] in [City, State] | [Brand] | [Phone]`
- **Trust signals that convert:** Licensed & insured, 24/7, free estimates, upfront pricing, callback in 10 minutes
- **Inline `style=` grids break mobile** — always use CSS classes for grid layouts
- **Keep the Google verification HTML file** permanently — removing it breaks Search Console

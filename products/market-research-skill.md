---
name: deep-market-research
title: "Deep Market Research Analyst"
version: 1.0.0
description: >
  Drop any business idea and get a complete market research report in minutes —
  TAM/SAM/SOM, top 5 competitors with pricing, customer personas, revenue models,
  go-to-market strategies, and a clear build/don't-build verdict with reasoning.
price: 99
category: research
tags: [market-research, competitive-analysis, business-ideas, tam-sam-som, gtm]
triggers:
  - "research this business idea"
  - "market research"
  - "competitive analysis"
  - "is this a good idea"
  - "analyze this market"
compatible_with: [hermes-agent, claude-code]
requirements:
  toolsets: [web, search, browser]
---

# Deep Market Research Analyst

Stop guessing. Before you spend a weekend building something, spend 10 minutes
getting a professional-grade market analysis. This skill researches any business
idea the way a $500/hour consultant would — but in minutes.

## What You Get

A structured markdown report with:

1. **Executive Summary** — one-paragraph verdict on the opportunity
2. **Market Sizing** — TAM, SAM, SOM with sources and methodology
3. **Top 5 Competitors** — pricing, positioning, traffic estimates, weaknesses
4. **Customer Personas** — 2–3 buyer profiles with pain points and willingness to pay
5. **Revenue Model Analysis** — which monetization model fits best and why
6. **Top 3 GTM Strategies** — specific channels, early customer acquisition tactics
7. **Verdict** — Build / Validate First / Don't Build, with clear reasoning

## How to Use

Just describe your idea to Ted:

> "Research the market for an Uber-style on-demand notary app. I want to know
> market size, competitors, pricing, and whether I should build it."

Or more specific:

> "Give me a deep competitive analysis of Google Maps scrapers sold as SaaS.
> Who's doing it, what do they charge, what's the hole in the market?"

## What Ted Searches

- Direct and indirect competitors (web + ProductHunt + AppSumo + G2)
- Reddit threads about the problem (`"looking for" OR "alternative to"`)
- App store reviews for frustrations with existing solutions
- GitHub repos (what's already been built open-source)
- LinkedIn job postings (signals company investment in this area)
- Industry reports and market sizing data
- Pricing pages of top 5 competitors

## Report Format

```markdown
# Market Research: [Idea Name]
**Date:** [today]  **Verdict:** 🟢 Build / 🟡 Validate First / 🔴 Don't Build

## Executive Summary
[2-3 sentences: what the opportunity is and why now]

## Market Size
- **TAM:** $X billion — [methodology]
- **SAM:** $X million — [your addressable slice]
- **SOM:** $X million — [realistic 3-year target]

## Top 5 Competitors
| Company | Pricing | Traffic Est. | Key Weakness |
|---------|---------|--------------|--------------|
| ...     | ...     | ...          | ...          |

## Customer Personas
**Persona 1: [Name]**
- Role, pain point, budget, where they hang out online

## Revenue Model Recommendation
[Which model: SaaS / one-time / usage-based / marketplace / agency — and why]

## Top 3 GTM Strategies
1. [Channel + specific tactic + why it works here]
2. ...
3. ...

## Verdict + Reasoning
[Clear recommendation with the 2–3 most important factors]
```

## Example Output Quality

Here's the depth you'll get on competitors:
> **Apify** — $49/mo entry plan, $499/mo for teams. 440K users. Strength: 30,000+
> pre-built actors. **Weakness:** too technical for non-developers, overwhelming UI,
> no niche-specific onboarding. Opportunity: wrap a single actor in a clean UI
> and charge the same price for one job done simply.

## When to Use This

- Before building any new product or service
- Before pitching a client on a new service offering
- Before investing time into a side project
- When evaluating which of several ideas to pursue first
- Quarterly competitor refreshes on your existing business

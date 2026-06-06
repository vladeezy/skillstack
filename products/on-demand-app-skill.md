---
name: on-demand-app-planner
title: "On-Demand App MVP Planner"
version: 1.0.0
description: >
  Plan, scope, and roadmap any Uber-style on-demand service app — from idea to
  App Store submission. Covers market validation, tech stack, feature lists,
  user flows, cost estimates, city-by-city launch strategy, and a Kanban board
  to track every milestone.
price: 99
category: product
tags: [app, mvp, product-planning, on-demand, react-native, app-store, kanban]
triggers:
  - "plan my app"
  - "MVP plan"
  - "on-demand app"
  - "uber for"
  - "build an app"
  - "app roadmap"
compatible_with: [hermes-agent, claude-code]
requirements:
  tools: [Hermes Kanban (built-in)]
---

# On-Demand App MVP Planner

The hardest part of building an app isn't the code — it's knowing exactly what
to build, in what order, with what stack, and how to get your first 100 users.
This skill answers all of that before you write a single line of code.

## What You Get

1. **Market validation checklist** — 10 questions to answer before building anything
2. **Recommended tech stack** — specific libraries, services, and why
3. **MVP feature list** — customer app, provider app, admin dashboard
4. **User flow diagrams** — text-based, shareable with developers
5. **App Store submission checklist** — Apple + Google requirements
6. **Build cost estimate** — DIY vs. freelancer vs. agency
7. **Launch strategy** — city-by-city supply/demand acquisition playbook
8. **Kanban board** — every milestone tracked in your Hermes board

## How to Use

> "Plan an MVP for a mobile notary on-demand app. Customers book same-day notary
> appointments; notaries set their own schedule and accept jobs nearby."

Or:

> "I want to build an Uber for dog walkers in Miami. Give me the full MVP plan,
> tech stack, feature list, cost estimate, and launch strategy."

## Market Validation First (Don't Skip This)

Before planning the build, Ted validates:

- **TAM/SAM:** Is this market big enough to matter?
- **Existing players:** What are Thumbtack, TaskRabbit, and niche apps missing?
- **Unit economics:** Can this business be profitable at city scale?
- **Supply or demand problem?** (Most on-demand apps die from supply shortage)
- **Regulatory risk:** Any licensing or insurance requirements?

## Recommended Tech Stack (On-Demand Apps)

| Layer | Technology | Why |
|-------|-----------|-----|
| Mobile | React Native + Expo | One codebase, iOS + Android |
| Backend | Node.js + Express | Fast to build, huge ecosystem |
| Database | PostgreSQL + Prisma | Relational data fits this model perfectly |
| Auth | Clerk or Auth0 | 30-minute setup, handles everything |
| Payments | Stripe Connect | Built for marketplace payouts |
| Maps | Google Maps SDK | Directions, distance, geocoding |
| Push notifications | Expo + FCM/APNs | Free, reliable |
| Hosting | Railway or Render | $0–20/mo to start |
| Admin | Retool or custom React | Internal ops dashboard |

## MVP Feature List

### Customer App
- [ ] Sign up / sign in (phone number or email)
- [ ] Browse available providers nearby (map view)
- [ ] Book appointment (date, time, location, service type)
- [ ] Real-time provider tracking
- [ ] In-app messaging with provider
- [ ] Stripe payment at booking
- [ ] Ratings and reviews after completion
- [ ] Booking history

### Provider App
- [ ] Sign up + identity verification (Stripe Identity)
- [ ] Set availability and service radius
- [ ] Accept / decline job requests
- [ ] Navigation to customer location
- [ ] Mark job complete
- [ ] View earnings + payout schedule (Stripe Connect)
- [ ] Ratings received

### Admin Dashboard
- [ ] User management (customers + providers)
- [ ] Booking overview + status
- [ ] Revenue and payout reporting
- [ ] Manual dispute resolution
- [ ] Push notification broadcast
- [ ] Promo code management

## User Flow (Customer Booking)

```
Open app → Enter location → See available providers
→ Select provider → Choose time slot → Enter job details
→ Payment info (Stripe) → Confirm booking
→ Provider notified → Provider accepts
→ Customer gets ETA + tracking → Job done
→ Customer rates provider → Payout to provider (T+2)
```

## Build Cost Estimate

| Approach | Cost | Timeline |
|----------|------|---------|
| Vibe code yourself (Claude/Codex) | $0–200 | 4–8 weeks |
| Freelancer (Upwork) | $5,000–15,000 | 8–16 weeks |
| Boutique agency | $30,000–80,000 | 4–6 months |
| Top-tier agency | $100,000+ | 6–12 months |

**Recommended path:** Vibe code the MVP yourself to validate, then hire a
freelancer to clean it up before App Store submission.

## App Store Submission Checklist

### Apple (App Store)
- [ ] Apple Developer account ($99/year)
- [ ] App icons: 1024×1024px + all sizes
- [ ] Screenshots for every device size (iPhone 6.7", 6.5", iPad)
- [ ] App description (first 3 lines most important)
- [ ] Keywords field (100 char max)
- [ ] Privacy policy URL (required)
- [ ] Age rating questionnaire
- [ ] Review guidelines compliance (especially payments — must use Apple IAP for in-app purchases, but Stripe for services is fine)
- [ ] TestFlight beta testing before submission

### Google (Play Store)
- [ ] Google Play Developer account ($25 one-time)
- [ ] Feature graphic (1024×500px)
- [ ] Same screenshots + descriptions
- [ ] Content rating questionnaire
- [ ] Data safety section (must disclose all data collected)

## City-by-City Launch Strategy

**Never launch nationally first.** Win one city, then expand.

**Week 1–2: Supply acquisition (providers)**
- Post on local Facebook groups, Nextdoor, Craigslist
- Partner with professional associations (notary, dog walker, cleaner groups)
- Offer guaranteed income for first 30 days (absorb the cost)
- Target: 20–30 active providers in your launch city

**Week 3–4: Demand (customers)**
- Local Reddit + Nextdoor posts
- Google Ads targeting "[service] near me" in your city
- Offer first booking free or heavily discounted
- Target: 50 completed bookings in first month

**Month 2: Retention**
- Push notifications for re-booking
- Referral program ($10 credit for both sides)
- Provider quality program — incentivize top ratings

## Kanban Board

Ted automatically creates a Kanban board with:
- **Discovery** — validation, competitor research, user interviews
- **Design** — wireframes, user flows, brand
- **Build** — features by milestone (MVP → Beta → Launch)
- **App Store** — submission prep, review, approval
- **Launch** — supply acquisition, demand gen, first 100 bookings
- **Growth** — city 2, referral program, retention

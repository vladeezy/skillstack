---
name: daily-ai-briefing
title: "Daily AI News Briefing"
version: 1.0.0
description: >
  A personalized daily AI news briefing delivered to Telegram (or any messaging
  platform) at 10am. Covers top AI stories, new tools, trending GitHub repos,
  Hermes skills to consider, and a hand-picked tool recommendation tailored to
  your specific workflows and business.
price: 49
category: productivity
tags: [ai-news, daily-briefing, cron, telegram, github, productivity]
triggers:
  - "set up daily AI briefing"
  - "AI news"
  - "morning briefing"
  - "daily digest"
compatible_with: [hermes-agent]
requirements:
  tools: [Hermes Agent with gateway (Telegram, Discord, Slack, etc.)]
  toolsets: [web, search]
---

# Daily AI News Briefing

Wake up (or sit down at your desk) to a crisp, 90-second briefing on everything
happening in AI — curated for your specific business and workflows, not generic
tech news.

## What You Get Every Morning

```
🧠 Daily AI Briefing — Friday, June 6

📰 Top Stories
• [5 real headlines with 1-2 sentence summaries]

🔧 New Tools on the Radar
• [3 tools most people haven't heard of yet]

🛠 Hermes Skills to Consider
• [2-3 skills trending in the Hermes ecosystem]

📦 Top 10 Trending GitHub Repos Right Now
1-10. [repo, stars, language, one-liner]

🆕 Top 10 Newest Repos Gaining Traction
1-10. [repo, stars, language, one-liner]

⭐ Ted's Pick: [Tool Name]
[Why YOU specifically should use this — based on your workflows]
```

## Setup

### Step 1 — Make Sure Your Gateway Is Running

Your Hermes gateway must be connected to Telegram (or Discord/Slack).
Run `hermes gateway status` to confirm.

### Step 2 — Create the Cron Job

Tell Ted: *"Set up my daily AI briefing cron job at 10am."*

Or create it manually:

```python
cronjob(
    action="create",
    name="Daily AI Briefing",
    schedule="0 10 * * *",
    model={"model": "gemini-2.5-flash", "provider": "gemini"},
    enabled_toolsets=["web", "search"],
    deliver="origin",
    prompt="""[paste the full prompt from this skill's templates/briefing-prompt.md]"""
)
```

### Step 3 — Personalize Your Briefing

Edit the prompt to match your workflows. Key section to customize:

```
YOUR CONTEXT:
- [Your business type and what you do]
- [Tools you currently use]
- [Business goals / what you want to sell or build]
- [Industries you care about]
```

The more specific your context, the more relevant Ted's Pick will be.

## Personalization Examples

**Real estate investor:**
> Focus on AI tools for deal sourcing, CRM automation, real estate tech disruptions,
> and anything that helps find off-market deals or analyze properties faster.

**Marketing agency:**
> Focus on AI content tools, SEO automation, social media scheduling, client
> reporting, and tools I can white-label to sell to my clients.

**Local business owner:**
> Focus on AI tools for customer communication, appointment booking, local SEO,
> and anything a plumber/contractor/service business can use.

## Delivery Options

Works with any platform Hermes supports:
- **Telegram** — default, shows as a formatted message in your DM
- **Discord** — post to any channel
- **Slack** — post to any workspace
- **Email** — via Gmail integration
- **SMS** — via Twilio

Change the `deliver` setting when creating the cron job.

## Model Recommendation

Use **Gemini 2.5 Flash** (free Google credits) or **GPT-4o-mini** via OpenRouter
(~$0.02/run). Do not use a local model — this job needs live web search.

## What Makes Ted's Pick Valuable

Ted doesn't just recommend trending tools. He cross-references the tool against
your specific stack, your existing automations, your revenue model, and your
target customers — then gives you one concrete way to use it or sell it as a
service. That's the 60 seconds that pays for itself.

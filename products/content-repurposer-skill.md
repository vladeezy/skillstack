---
name: youtube-to-blog
title: "YouTube → SEO Blog Post Engine"
version: 1.0.0
description: >
  Turn any YouTube video into a fully SEO-optimized blog post that actually ranks.
  Extracts the transcript, targets a keyword, structures the post for Google and
  LLMs, adds schema markup, and can batch-convert your entire channel backlog.
  Reads like a human wrote it — not AI slop.
price: 99
category: marketing
tags: [seo, content, youtube, blog, repurpose, content-marketing]
triggers:
  - "turn this YouTube video into a blog post"
  - "repurpose this video"
  - "SEO blog from video"
  - "convert video to article"
  - "repurpose content"
compatible_with: [hermes-agent, claude-code]
requirements:
  python: ["youtube-transcript-api"]
  tools: [Python 3]
  optional: [Cloudflare Pages (for hosting), WordPress MCP (for publishing)]
---

# YouTube → SEO Blog Post Engine

Every YouTube video you publish is also a blog post waiting to rank on Google.
Most people never make that connection. This skill closes the loop — one prompt
turns any video into a search-optimized article that drives organic traffic
forever.

## What This Skill Does

1. **Extracts the transcript** from any YouTube video URL
2. **Identifies the best target keyword** based on the content
3. **Structures a full blog post** with proper H1, H2s, intro, body, FAQs, conclusion
4. **Adds schema markup** — Article + FAQPage JSON-LD
5. **Generates meta title and description** optimized for CTR
6. **Strips all AI slop** — reads like a real person wrote it
7. **Optionally publishes** to your site via Cloudflare Pages or WordPress

## How to Use

Simplest possible prompt:

> "Turn this YouTube video into an SEO blog post targeting 'best AI marketing tools 2026':
> https://youtube.com/watch?v=XXXXXX"

With more context:

> "Convert this video into a blog post for my plumbing website. Target keyword:
> 'water heater replacement Portland'. Internal links: /services/water-heater.html
> and /locations/portland.html. Match my site's tone — direct, no fluff."

## Batch Mode (Convert Your Whole Channel)

```
"Convert all videos from my YouTube channel @YourChannel into blog posts.
Save each one as a markdown file in ~/blog/posts/. Use the video title as the
filename. Target the most logical keyword for each video."
```

Ted will process them in sequence — typically 2–3 minutes per post.

## Anti-Slop Rules (Built In)

Every post is automatically checked against these rules before delivery:

**Never use:**
- "delve into" / "dive deep" / "it's worth noting"
- "robust" / "comprehensive" / "leverage" (as a verb)
- "in the realm of" / "landscape" / "at the end of the day"
- Em-dash overuse (max 1 per post)
- Consecutive sentences starting with "I"
- Paragraphs over 4 lines

**Always do:**
- Write the intro like you're talking to one specific person
- Use short sentences. Especially for important points.
- Put the most valuable information first, not last
- Earn every transition — don't just say "furthermore"

## Post Structure

```
[Meta title — 55 chars, keyword first]
[Meta description — 155 chars, benefit-driven]

# H1: [Keyword-Optimized Title]

[Hook paragraph — 2-3 sentences, no preamble]

## [H2: First Main Point]
[Content...]

## [H2: Second Main Point]
[Content...]

## Frequently Asked Questions

**Q: [Question]**
A: [Answer]

[Repeat 3-5 FAQs]

## [Conclusion H2]
[Summary + CTA]

[Article schema JSON-LD]
[FAQPage schema JSON-LD]
```

## SEO Patterns That Rank

- Lead with the keyword naturally in the first 100 words
- H2s that match related search queries ("How to...", "What is...", "Best...")
- FAQs pulled from Google's "People Also Ask" for the target keyword
- Internal links to 2–3 related pages on your site
- External link to one authoritative source
- Images with keyword-rich alt text

## Setup

Install the transcript library:
```bash
pip3 install youtube-transcript-api
```

That's the only dependency. Everything else is handled by the AI agent.

## Publishing Options

**Cloudflare Pages** (static HTML):
> "Save the post as an HTML file and deploy it to my Cloudflare Pages project."

**WordPress** (via MCP):
> "Publish this post directly to my WordPress site."

**Save locally:**
> "Save the post as a markdown file at ~/blog/posts/[slug].md"

## Real Results

One marketer converted 300 YouTube videos into blog posts in a single weekend
using this workflow. Within 3 months, the content was driving 8,000+ organic
visitors/month with zero ad spend. The videos already existed — the content just
needed to be in the right format for Google.

## Pricing for Agencies

This skill is highly productizable. Offer a "Content Repurposing Service":
- Convert 10 videos/month → $500/month per client
- Your cost: ~2 hours + AI API fees (~$2)
- Margin: ~99%

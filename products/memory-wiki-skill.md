---
name: memory-wiki
title: "Personal Memory Wiki Builder"
version: 1.0.0
description: >
  Builds a beautiful, searchable website from all your AI conversation history.
  Every session organized by topic and date, with chat-bubble detail views.
  Rebuilds automatically every 6 hours. Dark-themed, fast, runs locally.
price: 49
category: productivity
tags: [memory, wiki, conversation-history, productivity, hermes, sessions]
triggers:
  - "build my memory wiki"
  - "show me our conversation history"
  - "memory wiki"
  - "searchable history"
compatible_with: [hermes-agent]
requirements:
  tools: [Python 3, Hermes Agent]
  python: []
---

# Personal Memory Wiki Builder

Your AI agent has worked with you on dozens (or hundreds) of projects. But
finding that one conversation where you figured something out? Basically
impossible without this. The Memory Wiki turns your entire session history into
a browsable, searchable website — organized by topic and day.

## What Gets Built

```
memory-wiki/
├── index.html          ← Homepage: stats, all subjects, recent sessions
├── topics.html         ← All 10 subject categories
├── timeline.html       ← Every day you worked together, newest first
├── topics/
│   ├── deal-pipeline.html
│   ├── local-seo.html
│   └── ...             ← One page per topic
├── days/
│   ├── 2026-06-05.html ← Every active day
│   └── ...
└── sessions/
    └── [id].html       ← Full conversation in chat bubbles
```

## What You See

**Homepage:**
- Stats: total conversations, active days, total messages, subjects
- All subjects as clickable cards with descriptions and session counts
- Recent sessions
- Recent days

**Topic pages:**
- Every conversation tagged to that topic, sorted by date
- Click any to read the full conversation

**Daily log:**
- Every day you had a conversation, newest first
- All sessions from that day with timestamps and message counts

**Session detail:**
- Full conversation in chat bubbles (you on the right, AI on the left)
- Date, time, platform, topic tags

## Auto-Topic Detection

The skill automatically categorizes every conversation into topics based on
what was discussed — no manual tagging needed:

- Deal Pipeline & CRM
- Local Business & SEO
- AI Models & Config
- SMS & Communications
- Business Ideas & Research
- App Development
- (and more — fully customizable)

## Setup

> "Build my memory wiki."

That's it. Ted handles everything:
1. Extracts and parses all sessions from `~/.hermes/sessions/`
2. Detects topics from message content
3. Generates smart titles (not raw message dumps)
4. Builds 100+ HTML files
5. Starts a local server
6. Sets up a cron job to rebuild every 6 hours

**Access at:** `http://localhost:8765` (open on your Mac)

## Auto-Rebuild

A cron job runs every 6 hours to pick up new conversations automatically.
You never have to rebuild manually — new sessions appear on their own.

## Customization

**Add your own topics:**
Edit `TOPIC_RULES` in `rebuild.py`:

```python
TOPIC_RULES = {
    "My New Topic": ["keyword1", "keyword2", "specific phrase"],
    ...
}
```

**Change the port:**
```bash
python3 -m http.server 9000  # instead of 8765
```

**Change rebuild frequency:**
```
# Every 2 hours instead of 6
cronjob(action="update", job_id="...", schedule="every 2h")
```

## Design

- **Dark theme** — easy on the eyes, looks professional
- **Sticky navigation** — Home / Subjects / Daily Logs always accessible
- **Hover effects** — cards lift on hover, border highlights
- **Chat bubbles** — you on the right (blue), AI on the left (dark)
- **Responsive** — works on mobile too
- **Fast** — pure static HTML, no JavaScript frameworks

## Privacy

Everything runs locally on your machine. No data leaves your computer.
The wiki is only accessible on `localhost` — not public to the internet
unless you explicitly deploy it somewhere.

## What This Is Worth

Imagine trying to find a specific conversation from 3 months ago about how
you set up your Twilio relay. Without this, you'd scroll through dozens of
sessions or ask the AI to remember (it can't). With the Memory Wiki, you open
a browser, click "SMS & Twilio," and find it in 10 seconds.

---
name: sms-lead-responder
title: "SMS Lead Auto-Responder"
version: 1.0.0
description: >
  Never miss a lead again. Sets up a Twilio-powered SMS relay that auto-replies
  to every inbound text, forwards calls to your phone, and logs every interaction.
  Built for service businesses — plumbers, roofers, real estate agents, notaries,
  anyone who gets leads via phone.
price: 99
category: automation
tags: [twilio, sms, automation, leads, small-business, relay, inbound]
triggers:
  - "set up SMS auto-reply"
  - "twilio relay"
  - "auto-respond to texts"
  - "missed leads"
  - "inbound SMS"
compatible_with: [hermes-agent, claude-code]
requirements:
  accounts: [Twilio (pay-as-you-go, ~$1/mo for a number)]
  tools: [Twilio CLI (optional)]
---

# SMS Lead Auto-Responder

Set up once, runs forever. Every inbound text gets an instant professional reply.
Every call gets forwarded to your real phone. No missed leads, no manual work.

## What This Skill Sets Up

1. **Twilio phone number** — local or toll-free, $1–2/month
2. **Auto-reply SMS** — instant response to every inbound text, custom message
3. **Call forwarding** — all inbound calls ring your actual phone
4. **OpenPhone / mobile bridge** — forward to any number you choose
5. **Number registration** — freecallregistry.com (required for SMS compliance)
6. **Optional: AI triage** — classify leads and respond differently based on keywords

## Setup

### Step 1 — Get a Twilio Account
1. Sign up at [twilio.com](https://twilio.com)
2. Add a credit card (pay-as-you-go, ~$0.008/text)
3. Buy a phone number: Console → Phone Numbers → Buy a Number
   - Toll-free (`+1-8XX`) = better deliverability for bulk outreach
   - Local number = more personal for inbound

### Step 2 — Environment Variables

```
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_FROM_NUMBER=+18005551234
FORWARD_TO_NUMBER=+17865551234
AUTO_REPLY_MESSAGE=Thanks for reaching out! We'll get back to you within 30 minutes. For urgent help call: (786) 555-1234
```

### Step 3 — Deploy the Relay

Tell Ted: *"Set up my Twilio SMS relay, forward to [your number], auto-reply: [your message]"*

Ted deploys a Twilio Serverless Function that:
- Receives all inbound SMS → sends your auto-reply → forwards message to your real number
- Receives all inbound calls → rings your real number

### Step 4 — Register Your Number

Go to [freecallregistry.com](https://freecallregistry.com) and register your Twilio number.
This prevents your messages from being flagged as spam. Required step.

## Auto-Reply Examples

**Plumber:**
> "Thanks for contacting ABC Plumbing! We're available 24/7. Someone will call you back within 30 minutes. For emergencies: (503) 555-0100"

**Real Estate:**
> "Hi! Thanks for your interest. I'll review your message and respond within 2 hours. — Jane Smith, Buyer's Agent"

**Notary:**
> "Thanks for reaching out to QuickSign Notary! We offer same-day mobile notary service. I'll confirm your appointment within 15 minutes."

## AI Triage (Advanced)

Keyword-based smart replies — different response per lead type:

```python
TRIAGE_RULES = [
    (["emergency", "urgent", "flood", "burst"], EMERGENCY_REPLY),
    (["price", "cost", "how much", "quote"],    QUOTE_REPLY),
    (["schedule", "appointment", "available"],   SCHEDULE_REPLY),
]
```

## Monthly Cost Breakdown

| Item | Cost |
|------|------|
| Twilio phone number | ~$1.15/mo |
| SMS received | $0.0075/message |
| SMS sent (auto-reply) | $0.0079/message |
| Calls forwarded | $0.022/min |
| Serverless hosting | Free (included) |

For a typical small business (50 inbound texts/month): **~$3–5/month total.**

## What This Replaces

- Answering service: $200–$500/month
- Virtual receptionist: $300–$1,000/month
- Missed leads: priceless

## Use Cases

- **Trade contractors** — capture every inbound call/text lead 24/7
- **Real estate investors** — auto-respond to broker texts while you sleep
- **Notaries** — instant response drives booking conversion
- **Any service business** — speed-to-lead is the #1 conversion factor

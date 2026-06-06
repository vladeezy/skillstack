---
name: cre-deal-pipeline
title: "CRE Deal Pipeline Automation"
version: 1.0.0
description: >
  Fully automated commercial real estate deal pipeline. Scrapes Crexi daily for
  multifamily and mobile home park listings, applies a seller-financing formula,
  syncs a Google Sheets CRM, generates LOI PDFs with your signature, and blasts
  outreach via Twilio SMS — all hands-free.
price: 99
category: real-estate
tags: [real-estate, automation, crm, twilio, google-sheets, loi, crexi, cron]
triggers:
  - "deal pipeline"
  - "scrape crexi"
  - "find deals"
  - "send LOIs"
  - "run outreach"
compatible_with: [hermes-agent, claude-code]
requirements:
  python: ["requests", "playwright", "reportlab", "twilio", "google-api-python-client", "pytz", "python-dotenv"]
  accounts: [Crexi, Twilio, Google Cloud (Sheets + Drive APIs), Gmail]
---

# CRE Deal Pipeline Automation

Automate your entire commercial real estate acquisition funnel from discovery to
first contact. No brokers, no cold calls — just a system that runs itself daily
and puts motivated sellers in front of you.

## What This Skill Does

1. **Scrapes Crexi** every day at a time you set — pulls multifamily and mobile
   home park listings across any US states you choose, filtered by price, days on
   market, and unit count.
2. **Applies your seller financing formula** — calculates offer price, down
   payment, loan amount, monthly payment, and investor yield for every deal with
   available NOI.
3. **Syncs a Google Sheets CRM** — Pipeline, Outreach, Follow-Up Queue, and Off
   Market tabs. Deduplicates automatically. Moves disappeared listings to Off
   Market (less competition).
4. **Generates LOI PDFs** with your signature embedded, uploads to Google Drive,
   and creates a shareable link per deal.
5. **Blasts Twilio SMS** to every broker with a written LOI link attached — 87%
   phone number hit rate on Crexi listings.
6. **Runs follow-up sequences** automatically — Day 3, Day 7, Day 10, then every
   21 days until a broker responds.

## Setup

### 1. Environment Variables

Create a file at `~/.hermes/credentials/deal_pipeline.env`:

```
CREXI_EMAIL=your@email.com
CREXI_PASSWORD=yourpassword
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_FROM_NUMBER=+18882664787
SENDER_EMAIL=your@gmail.com
SENDER_APP_PASSWORD=xxxx xxxx xxxx xxxx
REPORT_RECIPIENT=your@email.com
GOOGLE_CLIENT_SECRET_PATH=~/.hermes/google_client_secret.json
```

### 2. Google Cloud Setup

1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a project → enable **Google Sheets API** and **Google Drive API**
3. Create OAuth 2.0 credentials → download as `google_client_secret.json`
4. Place at `~/.hermes/google_client_secret.json`
5. Run the auth flow once: `python3 -c "from crm import get_sheets_service; get_sheets_service()"`
   — follow the browser prompt, token saves to `~/.hermes/google_token.json`

### 3. Twilio Setup

1. Create a Twilio account at twilio.com
2. Buy a toll-free number (~$2/mo) — toll-free gets better deliverability
3. Register the number at [freecallregistry.com](https://freecallregistry.com) (required for SMS compliance)
4. For inbound relay: set up a Serverless Function to forward replies to your phone

### 4. Install Python Dependencies

```bash
pip3 install requests playwright reportlab twilio google-api-python-client pytz python-dotenv python-docx
playwright install chromium
```

### 5. Add Your Signature

Place a PNG of your signature at `~/deal_pipeline/my_signature.png`.
To extract from a Word doc: `python3 extract_signature.py`

## The Seller Financing Formula

```
Offer Price     = Asking Price × 1.20   (20% above asking — seller wins)
Down Payment    = Offer Price × 0.10    (10% down — you win)
Loan Amount     = Offer Price - Down
Monthly Payment = Monthly NOI × 0.70   (cash flows at 70% NOI)
Balloon         = 72 months
Yield           = (Annual Payment / Loan Amount) × 100
```

Why it works: seller gets above-market price. You get in for 10% (vs. 20% with a
bank). Payment cash-flows. Balloon forces resolution in 6 years.

## CRM Structure

| Tab | Purpose |
|-----|---------|
| Pipeline | All deals found, formula applied, status = New |
| Outreach | Deals contacted — broker info, SMS status, responses |
| Follow-Up Queue | Non-responders scheduled for follow-up |
| Off Market | Listings that disappeared from Crexi (prime targets) |

## Cron Job Setup

Ask Ted to set up the cron jobs once your credentials are in place:

> "Set up the deal pipeline cron jobs — daily scrape at 5pm, follow-up sender at
> noon, response sync at 9am and 6pm, GRI follow-up at 10am and 3pm."

## Outreach Strategy

**Why SMS + LOI upfront:** Brokers are 3× more likely to present a written offer
than a verbal inquiry. You skip the back-and-forth and signal you're a serious
buyer from the first touch.

**LOI SMS format:**
```
Hi [Name], my name is [Your Name] with [Your Company].
I've prepared a written Letter of Intent for [Address] at an offer price of [Price].
Please review and present to your seller: [Drive Link]
— [Your Name] | [Your Phone]
```

## Customization

- **States:** Edit `STATES` list in `scraper.py` — currently FL, GA, AL, TN, OH, MI, AZ, TX, ID, MT, MO
- **Price range:** Edit `MAX_PRICE` (default $3M) and `MIN_UNITS` (default 5)
- **Days on market:** Edit `MIN_DOM` (default 90 days — motivated sellers)
- **Cron time:** Change to match your schedule
- **Your branding:** Edit LOI header in `loi_generator.py`

## Files Included

```
deal_pipeline/
├── scraper.py              # Crexi login + API scrape
├── crm.py                  # Google Sheets CRM sync
├── loi_generator.py        # ReportLab PDF generator
├── build_outreach_queue.py # Generates LOI queue from Pipeline tab
├── outreach_sender.py      # Reads queue, sends Twilio SMS
├── followup_sender.py      # Follow-up sequence runner
├── log_response.py         # Sync broker replies from Twilio
├── interested_followup.py  # Send GRI/T-12 request to interested brokers
├── psa_generator.py        # Generate Purchase & Sale Agreement
├── run_pipeline.py         # Main cron runner
└── extract_signature.py    # One-time signature PNG extractor
```

## Underwriting Philosophy

**Never ask for an OM as a first step.** Offering Memorandums are sales pitches
that hide expenses and inflate income. The only two numbers you need:

- **GRI** — gross monthly rent (actual, current)
- **T-12** — trailing 12 months of rental income

Estimate operating expenses from your own standard ratios. When a broker says
"interested," your auto-responder asks for exactly these two numbers and nothing
else.

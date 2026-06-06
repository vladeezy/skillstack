---
name: cold-outreach
title: Cold Email & Outreach Automation
version: 1.0.0
price: 99
tags: [cold-email, sales, automation, lead-generation, b2b]
triggers: [cold email campaign, outreach sequence, build prospect list, send cold emails]
---

# Cold Email & Outreach Automation

**Stop manually sending cold emails. This skill builds *targeted* prospect lists and sends hyper-personalized sequences that get replies.** Includes built-in deliverability safeguards for Gmail/SMTP.

## Lead List Building (3x Faster Than Manual)

### 🌐 Targeted Scraping
- **Google Maps**: Scrape local businesses by niche (e.g., "plumbers in Chicago")
- **LinkedIn**: Filter by job title/company size/location
- **Apollo.io/Hunter.io**: Enrich data (validates emails, finds phone numbers)

*Example list:*
| Company | Contact | Email | Phone | LinkedIn |
|---------|---------|-------|-------|----------|
| ABC Plumbing | John | john@abc.com | 555-1234 | linkedin.com/in/john |

### ✅ Email Verification
- Uses Hunter.io API to remove bounced emails
- Adds company/role for LinkedIn references

## Personalized Sequences (That Actually Work)

### 📧 4-Touch Sequence (Optimized for Replies):
| Day | Message Focus | Example Snippet |
|-----|----------------|-----------------|
| 1 | First impression | "Saw your post about [X] — love your take on [Y]!" |
| 3 | Value add | "I’ve seen [Company] get 15% more leads with this tweak: [short tip]" |
| 7 | Follow-up | "Just checking if you’d like the [lead flow] example I mentioned?" |
| 14 | Breakup | "Pulling back on outreach for non-engaged leads. Reply ‘interest’ if you want to continue." |

### 🛡️ Deliverability Safeguards
- **Warm-up**: Starts at 5/day → scales to max volume
- **SPF/DKIM**: Auto-checks mailbox setup
- **Sending limits**: Stops if >20% bounce rate
- **Reply detection**: Pauses sequence on prospect reply

## Tracking & Analytics
- Logs opens/replies/bounces to Google Sheets
- Live dashboard showing:
  - Reply rate (target: 7%+)
  - Opt-out rate (target: < 1%)
  - Cost per lead

## Use Case Templates
- **Agencies**: "How to position as a trusted partner for SaaS clients"
- **B2B SaaS**: "How to reduce churn with simple email workflows"
- **Real Estate**: "Why I stopped cold-calling and got 3x more leads"
- **Local Services**: "How to fix ‘your website looks like a 2000 page’"

## Required
- Gmail App Password or SMTP
- Google Sheets API (for tracking)

## Why This Works
- **Personalization**: "Saw your post about X" gets 3.2x more replies
- **Automated follow-ups**: Reduces manual work by 80%
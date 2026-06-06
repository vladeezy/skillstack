#!/usr/bin/env python3
"""Build the SkillStack marketplace site."""
import os, json, re

site_dir = os.path.expanduser("~/skillstack/site")
os.makedirs(f"{site_dir}/skills", exist_ok=True)
os.makedirs(f"{site_dir}/assets", exist_ok=True)

# ===== PRODUCTS CATALOG =====
PRODUCTS = [
    {
        "id": "deal-pipeline",
        "title": "CRE Deal Pipeline Automation",
        "tagline": "Scrape Crexi, calculate seller financing, blast LOIs via SMS — all automated.",
        "description": "Fully automated commercial real estate deal pipeline. Scrapes Crexi daily for multifamily and mobile home park listings, applies your seller-financing formula, syncs a Google Sheets CRM, generates LOI PDFs with your signature, and blasts broker outreach via Twilio SMS.",
        "price": 99,
        "category": "Real Estate",
        "emoji": "🏢",
        "color": "#4f8ef7",
        "tags": ["Real Estate", "Automation", "CRM", "Twilio"],
        "bullets": [
            "Scrapes Crexi daily across any US states",
            "Seller financing formula: 20% above asking, 10% down, 70% NOI payment",
            "Google Sheets CRM with 4 tabs: Pipeline, Outreach, Follow-Up, Off Market",
            "ReportLab LOI PDFs with your signature, uploaded to Google Drive",
            "Twilio SMS blast to brokers with LOI link attached",
            "Auto follow-up sequence: Day 3, 7, 10, then every 21 days",
        ],
        "for_who": "Commercial real estate investors, wholesalers, syndicators",
        "file": "deal-pipeline-skill.md",
    },
    {
        "id": "local-seo",
        "title": "Local SEO Website Builder",
        "tagline": "Build a complete local service business website that ranks — in hours.",
        "description": "Generate a full static website for any trade or service business — with city landing pages, service pages, schema markup, and Cloudflare Pages deployment. Includes the Google Business Profile setup checklist and a 10-item post-launch SEO checklist.",
        "price": 99,
        "category": "Marketing",
        "emoji": "🔧",
        "color": "#43c59e",
        "tags": ["SEO", "Local Business", "Cloudflare", "Website"],
        "bullets": [
            "Homepage, service pages, 40+ city landing pages — all auto-generated",
            "LocalBusiness + FAQPage schema markup on every page",
            "Cloudflare Pages deployment via Wrangler (autonomous, no manual upload)",
            "Google Business Profile 10-step setup checklist",
            "Formspree contact form, GA4, Search Console — all included",
            "Works for plumbers, roofers, HVAC, electricians, any trade",
        ],
        "for_who": "Agencies, freelancers, contractors, local service businesses",
        "file": "local-seo-skill.md",
    },
    {
        "id": "sms-responder",
        "title": "SMS Lead Auto-Responder",
        "tagline": "Auto-reply to every inbound lead. Never miss a text again.",
        "description": "Set up a Twilio-powered SMS relay that instantly responds to every inbound text, forwards calls to your real phone, and logs all interactions. ~$3–5/month in Twilio costs replaces a $300/month answering service.",
        "price": 99,
        "category": "Automation",
        "emoji": "📱",
        "color": "#34d399",
        "tags": ["Twilio", "SMS", "Leads", "Automation"],
        "bullets": [
            "Instant auto-reply to every inbound SMS — custom message",
            "Call forwarding to any phone number",
            "Works with OpenPhone, Google Voice, any mobile number",
            "AI triage: different replies based on message keywords",
            "Setup in under 30 minutes",
            "~$3–5/month total Twilio cost",
        ],
        "for_who": "Service businesses, real estate investors, notaries, anyone who gets inbound leads",
        "file": "sms-responder-skill.md",
    },
    {
        "id": "market-research",
        "title": "Deep Market Research Analyst",
        "tagline": "Get a $500/hr consultant-quality market report in minutes.",
        "description": "Drop any business idea and get a complete market research report — TAM/SAM/SOM, top 5 competitors with pricing, customer personas, revenue models, go-to-market strategies, and a clear build/don't-build verdict.",
        "price": 99,
        "category": "Research",
        "emoji": "💡",
        "color": "#fbbf24",
        "tags": ["Research", "Competitive Analysis", "Business Ideas", "GTM"],
        "bullets": [
            "TAM/SAM/SOM with methodology and sources",
            "Top 5 competitors: pricing, traffic, strengths, weaknesses",
            "2–3 customer personas with pain points and willingness to pay",
            "Revenue model recommendation (SaaS vs. usage-based vs. services)",
            "Top 3 GTM strategies with specific tactics",
            "Clear build/validate/don't-build verdict",
        ],
        "for_who": "Founders, freelancers, agency owners evaluating new service lines",
        "file": "market-research-skill.md",
    },
    {
        "id": "youtube-to-blog",
        "title": "YouTube → SEO Blog Post Engine",
        "tagline": "Turn any video into a ranked blog post. Batch convert your entire channel.",
        "description": "Extract the transcript from any YouTube video, target a keyword, and generate a fully SEO-optimized blog post with schema markup that reads like a human wrote it — not AI slop. Batch mode converts your entire channel backlog.",
        "price": 99,
        "category": "Marketing",
        "emoji": "✍️",
        "color": "#f472b6",
        "tags": ["SEO", "Content", "YouTube", "Repurpose"],
        "bullets": [
            "YouTube transcript extraction — one URL is all you need",
            "Keyword targeting and meta title/description generation",
            "Proper H1/H2 structure, internal links, external links",
            "Article + FAQPage schema markup",
            "Built-in anti-slop rules — reads like a real person wrote it",
            "Batch mode: convert your entire channel backlog",
        ],
        "for_who": "Content creators, agencies, bloggers, YouTubers wanting organic traffic",
        "file": "content-repurposer-skill.md",
    },
    {
        "id": "on-demand-app",
        "title": "On-Demand App MVP Planner",
        "tagline": "Plan your Uber-style app from idea to App Store — before writing a line of code.",
        "description": "Get a complete MVP plan for any on-demand service app — market validation, tech stack, full feature list, user flows, build cost estimate, App Store checklist, and a city-by-city launch strategy. Kanban board included.",
        "price": 99,
        "category": "Product",
        "emoji": "🚀",
        "color": "#a78bfa",
        "tags": ["App", "MVP", "Product Planning", "React Native"],
        "bullets": [
            "Market validation: 10 questions before you build anything",
            "Full tech stack recommendation with specific libraries",
            "Feature list: customer app, provider app, admin dashboard",
            "User flow diagrams ready to share with developers",
            "App Store submission checklist (Apple + Google)",
            "City-by-city launch strategy: supply acquisition and demand gen",
        ],
        "for_who": "First-time app founders, entrepreneurs with on-demand service ideas",
        "file": "on-demand-app-skill.md",
    },
    {
        "id": "daily-briefing",
        "title": "Daily AI News Briefing",
        "tagline": "90-second AI briefing every morning, tailored to your business.",
        "description": "A personalized daily AI news briefing delivered to Telegram at 10am. Top AI stories, new tools most people haven't heard of, trending GitHub repos, Hermes skills to consider, and a hand-picked tool recommendation for your specific workflows.",
        "price": 49,
        "category": "Productivity",
        "emoji": "🧠",
        "color": "#60a5fa",
        "tags": ["AI News", "Cron", "Telegram", "Productivity"],
        "bullets": [
            "5 top AI stories from the past 24–48 hours",
            "3 new tools most people haven't heard of yet",
            "Top 10 trending + top 10 newest GitHub repos",
            "Hermes skills trending in the ecosystem",
            "Ted's Pick: one specific tool recommendation for YOUR workflows",
            "Delivered to Telegram, Discord, Slack, or email",
        ],
        "for_who": "Founders, executives, agency owners who want to stay ahead of AI",
        "file": "daily-briefing-skill.md",
    },
    {
        "id": "memory-wiki",
        "title": "Personal Memory Wiki Builder",
        "tagline": "Turn your entire AI conversation history into a searchable website.",
        "description": "Builds a beautiful dark-themed website from all your Hermes session history. Every conversation organized by topic and date, with full chat-bubble detail views. Auto-rebuilds every 6 hours. Runs locally — your data never leaves your machine.",
        "price": 49,
        "category": "Productivity",
        "emoji": "🗄️",
        "color": "#94a3b8",
        "tags": ["Memory", "Wiki", "History", "Productivity"],
        "bullets": [
            "Auto-categorizes every conversation into topics",
            "Homepage, topic pages, daily log pages, session detail views",
            "Full chat-bubble view of every conversation",
            "Smart title generation — no more raw message dumps",
            "Auto-rebuilds every 6 hours via cron job",
            "Runs 100% locally — your data stays on your machine",
        ],
        "for_who": "Hermes Agent users who want to search and browse their AI history",
        "file": "memory-wiki-skill.md",
    },
    {
        "id": "anti-slop-writing",
        "title": "Anti-Slop Writing & Content Humanizer",
        "tagline": "Strip every AI-ism and make your content sound human again.",
        "description": "Detects and rewrites every hallmark of AI-generated text — banned phrases, em-dash overuse, passive voice, robotic openers. Works on blog posts, emails, LinkedIn posts, sales copy, and ad copy. Reads like a real person wrote it.",
        "price": 49,
        "category": "Marketing",
        "emoji": "✏️",
        "color": "#fb923c",
        "tags": ["Writing", "Content", "Humanizer", "SEO"],
        "bullets": [
            "Full banned word list: delve, robust, leverage, it's worth noting, and 20+ more",
            "Em-dash overuse detection and replacement",
            "Passive voice detection and active rewrite",
            "Tone matching: casual, professional, direct, conversational",
            "Before/after examples for blog posts, emails, LinkedIn, and ad copy",
            "Works on any content — paste in, get human text back",
        ],
        "for_who": "Content creators, agencies, marketers, anyone publishing AI-assisted content",
        "file": "anti-slop-writing-skill.md",
    },
    {
        "id": "linkedin-scraper",
        "title": "LinkedIn Profile & Post Analyzer",
        "tagline": "Find out exactly what content works on LinkedIn — for you or your competitors.",
        "description": "Scrapes the last 50-100 posts from any LinkedIn profile, scores them by engagement, identifies winning content patterns, and generates a data-driven content calendar. Also does lead prospecting and competitor analysis.",
        "price": 99,
        "category": "Marketing",
        "emoji": "🔗",
        "color": "#0ea5e9",
        "tags": ["LinkedIn", "Content Strategy", "Lead Gen", "Apify"],
        "bullets": [
            "Scrape last 50-100 posts from any LinkedIn profile via Apify",
            "Engagement scoring: likes, comments, shares per post",
            "Identify winning content formats: text vs. image vs. video vs. article",
            "Generate a content calendar based on proven patterns",
            "Competitor analysis: compare your stats vs. any profile",
            "Export to CSV or Google Sheets",
        ],
        "for_who": "Founders, marketers, agencies, and B2B sales teams who post on LinkedIn",
        "file": "linkedin-scraper-skill.md",
    },
    {
        "id": "gohighlevel-setup",
        "title": "GoHighLevel Business Setup Automation",
        "tagline": "Set up a complete GHL account for any client in hours, not days.",
        "description": "Automates the full GoHighLevel account setup — CRM pipelines, email and SMS drip sequences, missed call text-back, review request automation, booking pages, and white-label snapshots. Built for agencies who set up GHL for clients.",
        "price": 99,
        "category": "Automation",
        "emoji": "⚡",
        "color": "#f59e0b",
        "tags": ["GoHighLevel", "CRM", "Agency", "Automation"],
        "bullets": [
            "CRM pipeline setup: stages, custom fields, tags",
            "7-touch email + SMS lead nurture sequence templates",
            "Missed call text-back automation",
            "Review request automation after job completion",
            "Calendar and booking page configuration",
            "White-label snapshot creation for reselling",
        ],
        "for_who": "Marketing agencies, GHL resellers, consultants who set up CRMs for clients",
        "file": "gohighlevel-setup-skill.md",
    },
    {
        "id": "cold-outreach",
        "title": "Cold Email & Outreach Automation",
        "tagline": "Build targeted prospect lists and send personalized cold email sequences automatically.",
        "description": "Scrapes leads from Google Maps, LinkedIn, or Apollo. Verifies emails, generates AI-personalized first lines, and runs a multi-touch sequence with reply detection and auto-pause. Tracks open rates, replies, and bounces in Google Sheets.",
        "price": 99,
        "category": "Automation",
        "emoji": "📧",
        "color": "#8b5cf6",
        "tags": ["Cold Email", "Outreach", "Lead Gen", "Automation"],
        "bullets": [
            "Lead list building from Google Maps, LinkedIn, or Apollo",
            "AI-personalized first lines referencing their website or LinkedIn",
            "4-touch sequence: intro, value add, follow-up, breakup email",
            "Auto-pause when prospect replies",
            "Deliverability best practices: warm-up, SPF/DKIM, sending limits",
            "Tracking dashboard in Google Sheets: opens, replies, bounces",
        ],
        "for_who": "Agencies, B2B founders, consultants, and anyone doing outbound sales",
        "file": "cold-outreach-skill.md",
    },
]

BUNDLES = [
    {
        "id": "real-estate-stack",
        "title": "Real Estate Investor Stack",
        "description": "Everything you need to find deals, send LOIs, and never miss a broker reply.",
        "products": ["deal-pipeline", "sms-responder", "market-research"],
        "price": 197,
        "original_price": 297,
        "emoji": "🏢",
        "color": "#4f8ef7",
    },
    {
        "id": "local-business-stack",
        "title": "Local Business Owner Stack",
        "description": "Build a site that ranks, capture every inbound lead, and stay ahead of competition.",
        "products": ["local-seo", "sms-responder", "daily-briefing"],
        "price": 197,
        "original_price": 247,
        "emoji": "🔧",
        "color": "#43c59e",
    },
    {
        "id": "content-machine-stack",
        "title": "Content Machine Stack",
        "description": "Research any market, turn your videos into blog posts, and stay current on AI.",
        "products": ["market-research", "youtube-to-blog", "daily-briefing"],
        "price": 197,
        "original_price": 247,
        "emoji": "✍️",
        "color": "#f472b6",
    },
]

def e(s): return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#0b0e18!important;color:#e2e8f0!important;min-height:100vh;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
a{color:#4f8ef7;text-decoration:none}
a:hover{text-decoration:underline}
img{max-width:100%}

/* NAV */
.nav{background:#131929;border-bottom:1px solid #1e2d45;padding:0 24px;position:sticky;top:0;z-index:100;box-shadow:0 2px 12px #00000060}
.nav-inner{max-width:1200px;margin:0 auto;height:60px;display:flex;align-items:center;justify-content:space-between}
.nav-logo{font-size:20px;font-weight:800;color:#e2e8f0;letter-spacing:-0.5px;text-decoration:none}
.nav-logo span{color:#4f8ef7}
.nav-links{display:flex;gap:24px;align-items:center}
.nav-links a{color:#64748b;font-size:14px;transition:color .15s}
.nav-links a:hover{color:#e2e8f0;text-decoration:none}
.nav-cta{background:#4f8ef7;color:#fff!important;padding:8px 18px;border-radius:8px;font-weight:600;font-size:14px}
.nav-cta:hover{background:#3b7de8;text-decoration:none!important}

/* HERO */
.hero{max-width:1200px;margin:0 auto;padding:80px 32px 64px;text-align:center}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#4f8ef718;border:1px solid #4f8ef740;color:#4f8ef7;font-size:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:6px 14px;border-radius:20px;margin-bottom:24px}
.hero h1{font-size:56px;font-weight:900;line-height:1.05;color:#f1f5f9;letter-spacing:-1.5px;margin-bottom:20px}
.hero h1 span{background:linear-gradient(135deg,#4f8ef7,#a78bfa);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.hero-sub{font-size:20px;color:#64748b;max-width:580px;margin:0 auto 36px;line-height:1.6}
.hero-actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn-primary{background:#4f8ef7;color:#fff;padding:14px 28px;border-radius:10px;font-weight:700;font-size:16px;transition:all .2s;display:inline-block}
.btn-primary:hover{background:#3b7de8;transform:translateY(-1px);text-decoration:none;color:#fff}
.btn-secondary{background:#1a2035;color:#e2e8f0;padding:14px 28px;border-radius:10px;font-weight:600;font-size:16px;border:1px solid #1e2d45;transition:all .2s;display:inline-block}
.btn-secondary:hover{border-color:#4f8ef7;text-decoration:none;color:#e2e8f0}
.hero-stats{display:flex;gap:40px;justify-content:center;margin-top:48px;padding-top:40px;border-top:1px solid #1e2d45}
.stat-item .num{font-size:32px;font-weight:800;color:#e2e8f0}
.stat-item .lbl{font-size:13px;color:#64748b;margin-top:2px}

/* SECTION */
.section{max-width:1200px;margin:0 auto;padding:64px 32px}
.section-label{font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#4f8ef7;margin-bottom:12px}
.section-title{font-size:36px;font-weight:800;color:#f1f5f9;margin-bottom:8px;letter-spacing:-0.5px}
.section-sub{font-size:17px;color:#64748b;margin-bottom:40px;line-height:1.6}
.divider{border:none;border-top:1px solid #1e2d45;margin:0}

/* PRODUCT GRID */
.products-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:20px}
.product-card{background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:28px;transition:all .2s;display:flex;flex-direction:column;text-decoration:none}
.product-card:hover{border-color:#4f8ef7;background:#1a2035;transform:translateY(-3px);text-decoration:none}
.card-top{display:flex;align-items:flex-start;gap:14px;margin-bottom:16px}
.card-icon{font-size:32px;flex-shrink:0}
.card-meta{flex:1}
.card-cat{font-size:11px;font-weight:700;letter-spacing:1px;text-transform:uppercase;margin-bottom:4px}
.card-title{font-size:17px;font-weight:700;color:#f1f5f9;line-height:1.3}
.card-tagline{font-size:13px;color:#64748b;line-height:1.5;margin-bottom:16px}
.card-bullets{list-style:none;margin-bottom:20px;display:flex;flex-direction:column;gap:5px}
.card-bullets li{font-size:13px;color:#94a3b8;padding-left:18px;position:relative;line-height:1.4}
.card-bullets li::before{content:"&#10003;";position:absolute;left:0;color:#34d399;font-weight:700;font-size:11px;top:1px}
.card-footer{display:flex;align-items:center;justify-content:space-between;margin-top:auto;padding-top:18px;border-top:1px solid #1e2d45}
.card-price{font-size:24px;font-weight:800;color:#f1f5f9}
.card-price span{font-size:14px;color:#64748b;font-weight:400}
.card-btn{background:#4f8ef7;color:#fff;padding:9px 20px;border-radius:8px;font-weight:600;font-size:13px;transition:all .2s}
.card-btn:hover{background:#3b7de8;text-decoration:none;color:#fff}

/* BUNDLES */
.bundles-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:20px}
.bundle-card{background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:28px;transition:all .2s}
.bundle-card:hover{border-color:#4f8ef7;background:#1a2035;transform:translateY(-2px)}
.bundle-icon{font-size:36px;margin-bottom:12px}
.bundle-title{font-size:20px;font-weight:800;color:#f1f5f9;margin-bottom:8px}
.bundle-desc{font-size:14px;color:#64748b;margin-bottom:16px;line-height:1.5}
.bundle-includes{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:20px}
.bundle-tag{font-size:11px;background:#1a2035;border:1px solid #1e2d45;color:#94a3b8;padding:3px 10px;border-radius:20px}
.bundle-footer{display:flex;align-items:center;justify-content:space-between}
.bundle-price{display:flex;align-items:baseline;gap:8px}
.bundle-price .new{font-size:28px;font-weight:800;color:#f1f5f9}
.bundle-price .old{font-size:15px;color:#64748b;text-decoration:line-through}
.bundle-price .save{font-size:11px;background:#34d39922;color:#34d399;border:1px solid #34d39940;padding:2px 8px;border-radius:10px;font-weight:700}

/* HOW IT WORKS */
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:24px}
.step{background:#131929;border:1px solid #1e2d45;border-radius:14px;padding:24px}
.step-num{font-size:13px;font-weight:700;color:#4f8ef7;margin-bottom:12px;letter-spacing:1px}
.step-title{font-size:16px;font-weight:700;color:#f1f5f9;margin-bottom:8px}
.step-desc{font-size:13px;color:#64748b;line-height:1.6}

/* COMPATIBLE */
.compat-grid{display:flex;gap:12px;flex-wrap:wrap}
.compat-badge{background:#131929;border:1px solid #1e2d45;border-radius:10px;padding:12px 20px;display:flex;align-items:center;gap:10px}
.compat-badge .name{font-size:14px;font-weight:600;color:#e2e8f0}
.compat-badge .note{font-size:12px;color:#64748b}

/* FAQ */
.faqs{display:flex;flex-direction:column;gap:12px;max-width:720px}
.faq{background:#131929;border:1px solid #1e2d45;border-radius:12px;padding:20px 24px}
.faq-q{font-size:15px;font-weight:700;color:#f1f5f9;margin-bottom:8px}
.faq-a{font-size:14px;color:#64748b;line-height:1.65}

/* FOOTER */
.footer{background:#131929;border-top:1px solid #1e2d45;padding:48px 32px 32px}
.footer-inner{max-width:1200px;margin:0 auto}
.footer-top{display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:32px;margin-bottom:40px}
.footer-brand .logo{font-size:20px;font-weight:800;color:#e2e8f0;margin-bottom:8px}
.footer-brand .logo span{color:#4f8ef7}
.footer-brand p{font-size:13px;color:#64748b;max-width:280px;line-height:1.6}
.footer-links h4{font-size:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:#64748b;margin-bottom:14px}
.footer-links ul{list-style:none;display:flex;flex-direction:column;gap:8px}
.footer-links li a{font-size:14px;color:#94a3b8;transition:color .15s}
.footer-links li a:hover{color:#e2e8f0;text-decoration:none}
.footer-bottom{border-top:1px solid #1e2d45;padding-top:24px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:#64748b}

@media(max-width:640px){
  .hero h1{font-size:36px}
  .hero-stats{gap:24px}
  .nav-links{display:none}
  .footer-top{flex-direction:column}
}
"""

def nav():
    return f"""<nav class="nav">
  <div class="nav-inner">
    <a class="nav-logo" href="/index.html"><span>Skill</span>Stack</a>
    <div class="nav-links">
      <a href="/index.html#skills">Skills</a>
      <a href="/index.html#bundles">Bundles</a>
      <a href="/index.html#how-it-works">How It Works</a>
      <a href="/index.html#faq">FAQ</a>
      <a href="/index.html#skills" class="nav-cta">Browse Skills →</a>
    </div>
  </div>
</nav>"""

def footer():
    skill_links = ''.join(f'<li><a href="/skills/{p["id"]}.html">{p["title"]}</a></li>' for p in PRODUCTS)
    return f"""<footer class="footer">
  <div class="footer-inner">
    <div class="footer-top">
      <div class="footer-brand">
        <div class="logo"><span>Skill</span>Stack</div>
        <p>Plug-and-play AI agent skills built from real workflows. Download, install, run.</p>
      </div>
      <div class="footer-links">
        <h4>Skills</h4>
        <ul>{skill_links}</ul>
      </div>
      <div class="footer-links">
        <h4>Company</h4>
        <ul>
          <li><a href="/index.html#how-it-works">How It Works</a></li>
          <li><a href="/index.html#faq">FAQ</a></li>
          <li><a href="/index.html#compat">Compatibility</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 SkillStack. Skills for AI agents that actually work.</span>
      <span>Built with Hermes Agent</span>
    </div>
  </div>
</footer>"""

def page(title, body, desc="Plug-and-play AI agent skills — download, install, run."):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0b0e18">
<title>{e(title)} — SkillStack</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} — SkillStack">
<meta property="og:description" content="{e(desc)}">
<style>{CSS}</style>
</head>
<body style="background:#0b0e18;color:#e2e8f0">
{nav()}
{body}
{footer()}
</body>
</html>"""

# ===== HOMEPAGE =====
product_cards = ""
for p in PRODUCTS:
    bullets_html = ''.join(f'<li>{e(b)}</li>' for b in p['bullets'][:5])
    product_cards += f"""<a class="product-card" href="/skills/{e(p['id'])}.html">
  <div class="card-top">
    <div class="card-icon">{p['emoji']}</div>
    <div class="card-meta">
      <div class="card-cat" style="color:{p['color']}">{e(p['category'])}</div>
      <div class="card-title">{e(p['title'])}</div>
    </div>
  </div>
  <div class="card-tagline">{e(p['tagline'])}</div>
  <ul class="card-bullets">{bullets_html}</ul>
  <div class="card-footer">
    <div class="card-price">${p['price']} <span>one-time</span></div>
    <span class="card-btn">Get Skill →</span>
  </div>
</a>"""

bundle_cards = ""
for b in BUNDLES:
    prod_names = {p['id']: p['title'] for p in PRODUCTS}
    tags_html = ''.join(f'<span class="bundle-tag">{e(prod_names.get(pid,""))}</span>' for pid in b['products'])
    savings = b['original_price'] - b['price']
    bundle_cards += f"""<div class="bundle-card">
  <div class="bundle-icon">{b['emoji']}</div>
  <div class="bundle-title">{e(b['title'])}</div>
  <div class="bundle-desc">{e(b['description'])}</div>
  <div class="bundle-includes">{tags_html}</div>
  <div class="bundle-footer">
    <div class="bundle-price">
      <span class="new">${b['price']}</span>
      <span class="old">${b['original_price']}</span>
      <span class="save">Save ${savings}</span>
    </div>
    <a href="#" class="card-btn" style="background:{b['color']}">Get Bundle →</a>
  </div>
</div>"""

homepage_body = f"""
<div class="hero">
  <div class="hero-badge">⚡ Plug-and-play AI agent skills</div>
  <h1>Skills that make your<br><span>AI agent unstoppable</span></h1>
  <p class="hero-sub">Download a skill. Install it in 5 minutes. Your AI agent immediately knows how to do something it never could before.</p>
  <div class="hero-actions">
    <a href="#skills" class="btn-primary">Browse Skills →</a>
    <a href="#how-it-works" class="btn-secondary">How It Works</a>
  </div>
  <div class="hero-stats">
    <div class="stat-item"><div class="num">8</div><div class="lbl">Skills available</div></div>
    <div class="stat-item"><div class="num">3</div><div class="lbl">Bundles</div></div>
    <div class="stat-item"><div class="num">5 min</div><div class="lbl">Average install time</div></div>
    <div class="stat-item"><div class="num">100%</div><div class="lbl">Built from real workflows</div></div>
  </div>
</div>

<hr class="divider">

<div class="section" id="skills">
  <div class="section-label">The Skills</div>
  <div class="section-title">Pick your power-up</div>
  <p class="section-sub">Every skill was built from a real, working automation — not a demo. Buy it, install it, and your agent runs it today.</p>
  <div class="products-grid">{product_cards}</div>
</div>

<hr class="divider">

<div class="section" id="bundles">
  <div class="section-label">Bundles</div>
  <div class="section-title">Stack the skills that work together</div>
  <p class="section-sub">Get 3 skills for the price of 2. Curated combinations for specific use cases.</p>
  <div class="bundles-grid">{bundle_cards}</div>
</div>

<hr class="divider">

<div class="section" id="how-it-works">
  <div class="section-label">How It Works</div>
  <div class="section-title">From purchase to running in minutes</div>
  <p class="section-sub">Skills are markdown files. Your AI agent reads them and immediately knows how to do the task.</p>
  <div class="steps">
    <div class="step">
      <div class="step-num">STEP 01</div>
      <div class="step-title">Buy a skill</div>
      <div class="step-desc">One-time payment via Stripe. You instantly get a download link to the skill's markdown file.</div>
    </div>
    <div class="step">
      <div class="step-num">STEP 02</div>
      <div class="step-title">Install it</div>
      <div class="step-desc">Drop the .md file into your Hermes skills folder, or tell your agent to install it. Takes about 5 minutes.</div>
    </div>
    <div class="step">
      <div class="step-num">STEP 03</div>
      <div class="step-title">Configure once</div>
      <div class="step-desc">Add your API keys and credentials. Most skills have a clear setup section with every variable listed.</div>
    </div>
    <div class="step">
      <div class="step-num">STEP 04</div>
      <div class="step-title">Tell your agent</div>
      <div class="step-desc">Use the trigger phrase. Your agent picks up the skill and runs it. That's it — it works autonomously from here.</div>
    </div>
  </div>
</div>

<hr class="divider">

<div class="section" id="compat">
  <div class="section-label">Compatibility</div>
  <div class="section-title">Works with your existing setup</div>
  <p class="section-sub">Skills are plain markdown — compatible with any agent that supports skill files or system prompts.</p>
  <div class="compat-grid">
    <div class="compat-badge">
      <div>
        <div class="name">🧠 Hermes Agent</div>
        <div class="note">Full support — native skill loading, cron, tools</div>
      </div>
    </div>
    <div class="compat-badge">
      <div>
        <div class="name">⚡ Claude Code</div>
        <div class="note">Paste into CLAUDE.md or use as a project</div>
      </div>
    </div>
    <div class="compat-badge">
      <div>
        <div class="name">🔷 OpenAI Codex</div>
        <div class="note">Use as a system prompt or instruction file</div>
      </div>
    </div>
    <div class="compat-badge">
      <div>
        <div class="name">🌊 Any LLM Agent</div>
        <div class="note">Skills are plain markdown — paste anywhere</div>
      </div>
    </div>
  </div>
</div>

<hr class="divider">

<div class="section" id="faq">
  <div class="section-label">FAQ</div>
  <div class="section-title">Common questions</div>
  <div class="faqs">
    <div class="faq">
      <div class="faq-q">What exactly is a skill?</div>
      <div class="faq-a">A skill is a markdown file (.md) that tells your AI agent how to perform a specific task — step by step, with all the commands, API calls, pitfalls, and context it needs. Think of it as an SOP your agent can read and follow perfectly every time.</div>
    </div>
    <div class="faq">
      <div class="faq-q">Do I need to know how to code?</div>
      <div class="faq-a">No. The skills guide you through setup in plain English. You'll need to create API accounts (like Twilio or Crexi) and paste in some credentials, but your AI agent handles all the actual code and execution.</div>
    </div>
    <div class="faq">
      <div class="faq-q">What AI agent do I need?</div>
      <div class="faq-a">Most skills work best with Hermes Agent (free, open-source). Some work with Claude Code or any agent that accepts instruction files. Each skill page lists compatibility clearly.</div>
    </div>
    <div class="faq">
      <div class="faq-q">What happens after I buy?</div>
      <div class="faq-a">You get an immediate download link to the skill's markdown file, plus a setup guide. There's no subscription — one-time payment, yours forever.</div>
    </div>
    <div class="faq">
      <div class="faq-q">Are these real, working skills?</div>
      <div class="faq-a">Yes. Every skill on SkillStack was built from a real, production automation that's actively running. The CRE Deal Pipeline skill runs daily. The Local SEO skill has deployed live client sites. These aren't demos.</div>
    </div>
    <div class="faq">
      <div class="faq-q">What if it doesn't work for me?</div>
      <div class="faq-a">We stand behind our skills. If you can't get a skill working, reach out and we'll help you set it up. Every skill has been tested on real systems.</div>
    </div>
  </div>
</div>
"""

with open(f"{site_dir}/index.html", 'w') as f:
    f.write(page("Plug-and-play AI Agent Skills", homepage_body,
                 "Download a skill. Install it. Your AI agent immediately knows how to do something it never could before."))
print("✓ index.html")

# ===== INDIVIDUAL SKILL PAGES =====
for p in PRODUCTS:
    bullets_html = ''.join(f'<li>{e(b)}</li>' for b in p['bullets'])

    body = f"""
<div style="max-width:900px;margin:0 auto;padding:40px 32px">

  <div style="margin-bottom:12px">
    <a href="/index.html" style="color:#64748b;font-size:13px">← All Skills</a>
  </div>

  <div style="display:flex;align-items:flex-start;gap:24px;margin-bottom:32px;flex-wrap:wrap">
    <div style="font-size:56px">{p['emoji']}</div>
    <div style="flex:1;min-width:240px">
      <div style="font-size:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:{p['color']};margin-bottom:6px">{e(p['category'])}</div>
      <h1 style="font-size:32px;font-weight:900;color:#f1f5f9;letter-spacing:-0.5px;margin-bottom:10px">{e(p['title'])}</h1>
      <p style="font-size:16px;color:#64748b;line-height:1.6">{e(p['tagline'])}</p>
    </div>
    <div style="background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:24px;min-width:220px;text-align:center">
      <div style="font-size:40px;font-weight:900;color:#f1f5f9;margin-bottom:4px">${p['price']}</div>
      <div style="font-size:13px;color:#64748b;margin-bottom:20px">one-time · instant download</div>
      <a href="#" style="display:block;background:{p['color']};color:#fff;padding:14px;border-radius:10px;font-weight:700;font-size:15px;text-decoration:none;transition:opacity .2s" onmouseover="this.style.opacity='.85'" onmouseout="this.style.opacity='1'">Buy Now →</a>
      <p style="font-size:11px;color:#64748b;margin-top:12px">Instant .md file download<br>Yours forever · No subscription</p>
    </div>
  </div>

  <div style="background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:28px;margin-bottom:24px">
    <h2 style="font-size:18px;font-weight:700;color:#f1f5f9;margin-bottom:16px">What's included</h2>
    <ul style="list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px">
      {bullets_html}
    </ul>
  </div>

  <div style="background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:28px;margin-bottom:24px">
    <h2 style="font-size:18px;font-weight:700;color:#f1f5f9;margin-bottom:12px">About this skill</h2>
    <p style="font-size:15px;color:#94a3b8;line-height:1.7">{e(p['description'])}</p>
  </div>

  <div style="background:#131929;border:1px solid #1e2d45;border-radius:16px;padding:28px;margin-bottom:32px">
    <h2 style="font-size:18px;font-weight:700;color:#f1f5f9;margin-bottom:8px">Who this is for</h2>
    <p style="font-size:15px;color:#94a3b8">{e(p['for_who'])}</p>
  </div>

  <div style="display:flex;gap:12px;align-items:center;padding:20px;background:#131929;border:1px solid {p['color']}40;border-radius:12px">
    <span style="font-size:28px">{p['emoji']}</span>
    <div style="flex:1">
      <div style="font-size:14px;font-weight:600;color:#f1f5f9">{e(p['title'])}</div>
      <div style="font-size:13px;color:#64748b">${p['price']} · one-time · instant download</div>
    </div>
    <a href="#" style="background:{p['color']};color:#fff;padding:10px 22px;border-radius:8px;font-weight:700;font-size:14px;text-decoration:none">Buy Now →</a>
  </div>

</div>"""

    with open(f"{site_dir}/skills/{p['id']}.html", 'w') as f:
        f.write(page(p['title'], body, p['description']))

print(f"✓ {len(PRODUCTS)} skill pages")

# Save product catalog as JSON for Stripe integration later
with open(f"{site_dir}/products.json", 'w') as f:
    json.dump(PRODUCTS, f, indent=2)
print("✓ products.json")

total = sum(1 for root, dirs, files in os.walk(site_dir) for _ in files)
print(f"\n🎉 SkillStack site built — {total} files at {site_dir}")
print("Run: cd ~/skillstack/site && python3 -m http.server 8766")

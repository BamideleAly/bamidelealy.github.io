---
schema: "page"
title: "Applied AI Projects for Finance & Risk | Bamidele Aly"
description: "Explore Bamidele Aly’s applied AI projects: Ile Owo, an eight-agent IFRS and IAS accounting policy system, and geospatial credit and collateral risk analysis."
layout: "page"
date: "2026-11-24"
eyebrow: "Projects"
headline: "Applied AI systems for finance and risk."
lead: "These projects connect accounting policy, credit risk, geospatial methods and the practical realities of regulated financial institutions."
translation_key: "projects"
en_url: "/projects/"
fr_url: "/fr/projets/"
de_url: "/de/projekte/"
og_image: "bamidele-aly.jpg"
og_image_alt: "Ile Owo eight-agent IFRS architecture by Bamidele Aly"
nav_projects: "true"
# --- brand keys (scripts/brand_sync.py) ---
name: "Bamidele Aly"
short_name: "BA"
alt_base_url: "https://bamidelealy.com"
brand_label: "BAMIDELE ALY"
hero_image: "bamidele-aly-studio.webp"
studio_image: "bamidele-studio.webp"
og_image_type: "image/jpeg"
favicon_ico: "favicon.ico"
icon_apple: "assets/icons/apple-touch-icon.png"
csp_connect: "https://formspree.io https://analytics.bamidelealy.com"
analytics_endpoint: "https://analytics.bamidelealy.com/"
social_url: "https://www.linkedin.com/in/bamidelealy/"
maker_url: "https://sebastienrousseau.com/"
maker_label: "Website by Sébastien Rousseau"
form_mailto_b64: "ZGVsZV9hbHlAeWFob28uZnI="
person_gender: "Female"
person_job_title: "Automation and Innovation SME, Product Control"
person_knows_about: "[\"AI Model Risk Governance\", \"Product Control\", \"Finance Transformation\", \"Credit Risk\", \"West African Economic History\"]"
has_de: "true"
has_pdf: "true"
author: "Bamidele Aly"
copyright_year: "2026"
base_path: "/"
form_origin: "https://formspree.io"
form_action: "https://formspree.io/f/mvojvaej"
og_type: "website"
news_publication_date: "2026-11-24"
language: "en-GB"
locale_root: ""
lang_code: "EN"
lang_change: "Change language"
en_current: " aria-current=\"true\""
fr_current: ""
de_current: ""
label_made_with: "Made with SSG"
label_skip: "Skip to main content"
label_nav: "Primary navigation"
label_open_nav: "Open navigation"
label_to_dark: "Switch to dark theme"
label_home: "Home"
label_langs: "Language"
label_projects: "Projects"
label_historian: "Historian"
label_studio: "Studio"
label_notes: "Notes"
label_contact: "Contact"
label_accessibility: "Accessibility"
label_privacy: "Privacy"
slug_projects: "projects/"
slug_historian: "historian/"
slug_studio: "studio/"
slug_notes: "notes/"
slug_contact: "contact/"
slug_accessibility: "accessibility/"
slug_privacy: "privacy/"
footer_writing: "Writing & Work"
footer_hub: "Profile"
footer_trust: "Governance"
footer_feeds: "Feeds"
footer_sitemap: "Sitemap"
footer_licence: "All rights reserved."
footer_colophon: "WCAG 2.2 AAA and PDF/A-4f verified in CI."
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_by: "By"
label_published: "Published"
label_download_pdf: "Download PDF (PDF/A-4f)"
label_print_digital: "Accessible digital version"
label_print_scan: "Scan the QR code to open the canonical article with links, updates and citations."
label_figure: "Figure"
label_diagram_legend: "Diagram colour and connector legend"
label_terms_units: "Terms & units:"
slug_thanks: "thanks/"
form_subject: "Bamidele Aly — site enquiry"
form_honeypot: "Leave blank"
form_required: "required"
form_name: "Name"
form_name_ph: "Your name"
form_org: "Organisation"
form_org_ph: "Optional"
form_email: "Email"
form_email_ph: "you@example.com"
form_purpose: "Purpose"
form_purpose_ph: "Choose a fit…"
form_purpose_speaking: "Speaking or panel"
form_purpose_advisory: "Advisory conversation"
form_purpose_academic: "Academic collaboration"
form_purpose_press: "Press or media"
form_purpose_other: "Other"
form_timeline: "Timeline"
form_timeline_ph: "When?"
form_tl_q1: "This quarter"
form_tl_q2: "Next quarter"
form_tl_6m: "Within 6 months"
form_tl_open: "Exploratory — no fixed date"
form_message: "What would you like to discuss?"
form_message_hint: "A few sentences is plenty — the clearer the framing, the faster I can respond."
form_message_ph: "Tell me a little about the context, the audience and what success looks like."
form_submit: "Send message"
form_linkedin: "Connect on LinkedIn"
form_fallback: "Prefer not to use the form?"
form_reveal: "Show email"
form_reveal_aria: "Reveal email address"
---

<section class="project-detail" aria-labelledby="ile-owo-heading" id="ile-owo">
<div class="container grid grid-cols-12 split-grid">
<div class="col-span-5">
<p class="section-eyebrow">Featured Project</p>
<h2 id="ile-owo-heading">Ile Owo</h2>
<p class="project-kicker">An eight-agent IFRS advisory system.</p>
</div>
<div class="col-span-7 rich-text">
<p>Ile Owo, meaning "house of money" in <span lang="yo">Yoruba</span>, is a multi-agent accounting policy advisor built on the Anthropic Claude API. Rather than a single chatbot, it mirrors how a real policy team works.</p>
<p>The architecture includes an Orchestrator, Filter, Summaryan, Historian, Insider, Outsider, Auditor and Scribe. Sources span the UK Endorsement Board, BIS, Big 4 technical libraries and internal repositories.</p>
<p>The architecture expanded from an earlier five-agent prototype to capture the adversarial review structure that gives professional policy advice its rigour. Built in Python on Ubuntu. Active development.</p>
<p><a class="text-link" href="/notes/ile-owo-design/">Read the design rationale <span aria-hidden="true">→</span></a></p>
<ul class="tag-list">
<li>Python</li>
<li>Anthropic Claude API</li>
<li>IFRS</li>
<li>IAS</li>
<li>Accounting policy</li>
<li>Multi-agent systems</li>
</ul>
</div>
</div>
</section>

<section class="agents-section" aria-labelledby="architecture-heading" id="ile-owo-architecture">
<div class="container">
<p class="section-eyebrow">Architecture</p>
<h2 id="architecture-heading">The eight agents of Ile Owo.</h2>
<p>The Orchestrator routes each enquiry through three stages — sourcing, adversarial review and synthesis — to produce a defensible policy answer.</p>

<figure class="agent-diagram-wrap">
<figcaption class="visually-hidden">Architecture diagram of the Ile Owo eight-agent system. The Orchestrator coordinates Filter and Summaryan in the sourcing stage; Historian, Insider and Outsider in the adversarial review stage; and Auditor and Scribe in the synthesis stage.</figcaption>
<img class="mermaid-svg" src="/assets/diagrams/ile-owo-en.svg" alt="Architecture diagram of the Ile Owo eight-agent system" width="1104" height="533" loading="lazy" decoding="async">
</figure>

<h3 class="visually-hidden" id="agent-legend-heading">Agent roles</h3>
<ul class="agent-legend">
<li><strong>Orchestrator</strong> — routes work between stages.</li>
<li><strong>Filter</strong> — scopes the question to relevant sources.</li>
<li><strong>Summaryan</strong> — extracts the load-bearing claims.</li>
<li><strong>Historian</strong> — situates the issue in standard-setting history.</li>
<li><strong>Insider</strong> — argues the preparer's position.</li>
<li><strong>Outsider</strong> — argues the auditor/regulator's position.</li>
<li><strong>Auditor</strong> — resolves the exchange against the standard.</li>
<li><strong>Scribe</strong> — produces the final advisory note.</li>
</ul>
</div>
</section>

<section class="project-detail alt" aria-labelledby="geo-heading">
<div class="container grid grid-cols-12 split-grid">
<div class="col-span-5">
<p class="section-eyebrow">Hackathon Project</p>
<h2 id="geo-heading">Geospatial Risk Analysis</h2>
<p class="project-kicker">Collateral value and balance sheet resilience.</p>
</div>
<div class="col-span-7 rich-text">
<p>This project applied geospatial analysis to credit risk. It used location-aware data to assess collateral value and model balance sheet resilience, combining geographic data science methods with traditional credit risk frameworks.</p>
<p>The work explored how spatially correlated shocks, including climate, regional economic stress and infrastructure risk, propagate through a bank's collateral portfolio in ways that aggregate-level models tend to miss.</p>
<ul class="tag-list">
<li>Credit risk</li>
<li>Collateral valuation</li>
<li>Geospatial analysis</li>
<li>Balance sheet resilience</li>
<li>Climate and regional stress</li>
</ul>
</div>
</div>
</section>

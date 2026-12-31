---
schema: "page"
title: "Why Eight AI Agents Beat One IFRS Chatbot | Bamidele Aly"
description: "Design rationale for Ile Owo showing why a single chatbot fails accounting policy review and how eight specialised adversarial agents create an auditable trail."
layout: "article"
is_article: "true"
og_type: "article"
nav_notes: "true"
date: "2026-05-16"
news_publication_date: "2026-05-16"
date_human: "May 2026"
reading_time: "7 min read"
pdf_stem: "notes-ile-owo-design"
eyebrow: "Applied AI"
headline: "Why eight agents, and not one chatbot"
lead: "The single-chatbot pattern fails the specific tests an accounting policy team puts a junior member through. Eight agents pass them."
translation_key: "note-ile-owo-design"
en_url: "/notes/ile-owo-design/"
fr_url: "/fr/notes/conception-ile-owo/"
de_url: "/de/notizen/ile-owo-konzept/"
og_image: "ile-owo-design.jpg"
og_image_alt: "Why eight agents, and not one chatbot — Bamidele Aly"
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

<nav aria-label="In this article" class="article-toc"><p class="article-toc-label">In this article</p><ol class="article-toc-list"><li><a aria-label="Jump to The shape of policy work" href="#shape">The shape of policy work</a></li><li><a aria-label="Jump to What each of the eight does" href="#cast">What each of the eight does</a></li><li><a aria-label="Jump to Why this beats one large model" href="#beats">Why this beats one large model</a></li><li><a aria-label="Jump to What this does not solve" href="#limits">What this does not solve</a></li></ol></nav>

<section class="essay-chapter" id="shape">
<h2>The shape of policy work</h2>
<p>Policy advisory work, in a Big 4 firm or an in-house accounting team, is not question-and-answer. It is adversarial reasoning under uncertainty. Two readings of the same paragraph in IAS 36 can both be defensible. The question is which one the auditor will accept and the regulator will not contest. That is not a fact-retrieval problem.</p>
<p>A real policy team plays this out structurally. The preparer drafts the position. A reviewer challenges it from the perspective of a sceptical auditor. A senior partner sits above both and decides which framing is robust. The output is not the answer the preparer gave first; it is the answer that survived the exchange.</p>
<p>A single chatbot has none of this. It generates one plausible response and stops. Plausibility is the failure mode. The reader cannot tell, from the output alone, which of three or four equally plausible alternative readings the model considered and rejected. So you are forced to repeat the prompt with variations to surface what should have been visible the first time.</p>
</section>
<section class="essay-chapter" id="cast">
<h2>What each of the eight does</h2>
<p>Ile Owo names the roles explicitly and routes work between them. The <strong>Orchestrator</strong> holds the working context and decides which agent runs next. The <strong>Filter</strong> narrows the enquiry against the corpus — UK Endorsement Board endorsements, BIS publications, Big 4 technical libraries, internal policy memos — and discards out-of-scope material. The <strong>Summaryan</strong> extracts the load-bearing claims from each source.</p>
<p>The middle stage is where the adversarial structure lives. The <strong>Historian</strong> situates the question against prior standard-setting decisions: when was this paragraph last interpreted, by whom, with what subsequent amendments? The <strong>Insider</strong> argues the preparer's position — where the standard gives discretion, where it gives a hard rule. The <strong>Outsider</strong> argues the auditor's or regulator's position, surfacing the challenges the Insider would prefer to avoid.</p>
<p>Synthesis is two more agents. The <strong>Auditor</strong> adjudicates the Insider/Outsider exchange against the standard text and the Historian's analogues, and writes the resolved position. The <strong>Scribe</strong> produces the final advisory note in the house style — citations, working, summary.</p>
</section>
<p class="essay-pull">Plausibility is the failure mode. A single chatbot generates one plausible answer and stops; the reader cannot see what was considered and rejected.</p>
<section class="essay-chapter" id="beats">
<h2>Why this beats one large model</h2>
<p>Three reasons, in order of importance. <strong>Specialisation</strong> first: each agent's prompt is tuned for its role. The Outsider's prompt rewards finding the position the Insider missed; the Insider's prompt rewards the cleanest defensible drafting. A single chatbot averaged across both roles writes neither well.</p>
<p><strong>Context isolation</strong> second: each agent runs with its own working memory. The Outsider does not see the Insider's draft until it has formed its own challenges. That removes the politeness compression that happens when a single model writes the response and the critique in one pass — it always ends up moderating the critique to match the draft.</p>
<p><strong>Audit trail</strong> third, and this is the one the regulator cares about. Each agent's output is logged with timestamps, source citations and intermediate reasoning. When a supervisor asks "how did this position arise?", the answer is not a chat transcript: it is a structured record of which sources were considered, which positions were tested, and which review surfaced which counter-argument. That is a reviewable artefact. A single chatbot produces only the final answer and the prompt; everything in between is implicit.</p>
</section>
<section class="essay-chapter" id="limits">
<h2>What this does not solve</h2>
<p>Ile Owo does not certify completeness. The Filter might have missed a relevant source; the Historian might have missed a precedent; the Auditor might have under-weighted a regulator's known concern. The system is a draft accelerator and a structured first reviewer, not a decision authority.</p>
<p>It also does not replace the human judgement call on genuinely novel questions — the ones where the answer is "we should ask the standard-setter directly". For those cases the most useful output of the agents is not their conclusion; it is the inventory of considerations they raised, which becomes the briefing pack for the conversation that follows.</p>
<p>Treat it as a senior associate's first draft, written under twenty minutes instead of three days. Then read it like you would any first draft from someone you do not yet fully trust: looking for what is missing rather than what is there.</p>
</section>
<footer class="essay-footer">
<span><a href="/notes/">← All notes</a></span>
<span><a href="/projects/#ile-owo">Read the Ile Owo project page →</a></span>
</footer>

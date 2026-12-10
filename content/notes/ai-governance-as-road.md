---
schema: "page"
title: "AI Governance Is the Road, Not the Speed Bump | Bamidele Aly"
description: "Why regulated financial institutions stall when treating AI governance as friction, and how risk-tiered controls enable safe production deployment at scale."
layout: "article"
is_article: "true"
og_type: "article"
nav_notes: "true"
date: "2026-05-16"
news_publication_date: "2026-05-16"
date_human: "May 2026"
reading_time: "6 min read"
pdf_stem: "notes-ai-governance-as-road"
eyebrow: "AI Governance"
headline: "Governance is the road, not the speed bump"
lead: "The most common failure mode in regulated AI adoption is treating governance as friction to be reduced. The framing flip that makes it work."
translation_key: "note-ai-governance-road"
en_url: "/notes/ai-governance-as-road/"
fr_url: "/fr/notes/gouvernance-ia-comme-route/"
de_url: "/de/notizen/ki-governance-als-strasse/"
og_image: "ai-governance-as-road.jpg"
og_image_alt: "Governance is the road, not the speed bump — Bamidele Aly"
# --- brand keys (scripts/brand_sync.py) ---
name: "Bamidele Aly"
short_name: "BA"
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

<section class="essay-chapter" id="camps">
<h2>Two camps that cannot work together</h2>
<p>Most "AI for finance" advice falls into one of two camps. The first is engineers who do not understand why regulators are nervous. They write proofs of concept that show what is technically possible and assume the deployment problem is "managing change". The second is risk professionals who do not understand what the technology can actually do. They write frameworks that prohibit categories of use the technology has already moved past.</p>
<p>Both camps then publish frameworks the other camp cannot use. The first camp's frameworks treat every model as a single deployable artefact and ignore the supervisory pipeline. The second camp's frameworks treat every model as a black box and demand controls that, applied literally, prohibit the use of any non-deterministic system. Both fail at the first regulator visit, in opposite ways.</p>
<p>The way through is neither speed nor caution; it is the right framing of what the controls are for.</p>
</section>
<section class="essay-chapter" id="question">
<h2>The actual question</h2>
<p>The question that matters when generative AI enters a regulated finance workflow is not "is this model good enough?" It is "can a supervisor follow what happened?". That changes the control surface.</p>
<p>In a pre-AI workflow, controls live around the human. The reviewer's name is on the file; the file references the source documents; the source documents are versioned. A supervisor can reconstruct, after the fact, what was considered and what was decided. Re-reviewing the human's work is the unit of control.</p>
<p>When a model drafts the disclosure, this breaks. The model's output is not the model's reasoning. The prompt is one input among many; the corpus the model was fine-tuned on is another; the system prompt is a third; the temperature setting is a fourth. None of these are visible in the disclosure itself. So the control surface has to shift from reviewing the work to reviewing the model's behaviour around the work.</p>
<p>Three things have to become traceable: input provenance, decision path, output revision history. Anything short of that fails the first time a supervisor sits down with the artefact and asks "how did this paragraph come to read this way?"</p>
</section>
<p class="essay-pull">The question is not "is this model good enough?" It is "can a supervisor follow what happened?"</p>
<section class="essay-chapter" id="instruments">
<h2>Practical instruments</h2>
<p>Three that are doing real work right now. <strong>Risk-tiered classification</strong>: not all AI is equal. An LLM that drafts a memo for a senior to approve sits in a different risk class than a model that scores credit, which sits in a different class again than one that influences capital adequacy. The first needs draft-and-review controls; the second needs ongoing performance monitoring; the third needs model risk governance proper. The error is to design one set of controls and apply it everywhere.</p>
<p><strong>The AI Project Canvas</strong>: a one-page artefact that forces the team to declare, before code is written, what the model will do, who will check it, what the auditable trail looks like, and what happens when it gets the answer wrong. It is not novel as a document type — every regulator has something analogous — but the discipline of completing it as the <em>first</em> design step, not the last compliance step, changes which projects start at all.</p>
<p><strong>Supervisory alignment</strong>: design controls that match what supervisors are already looking for, in the language they already use. The PRA, the FCA, the ECB and the OCC each have published expectations on model risk that pre-date generative AI by a decade. The controls for an LLM-based advisory tool should map cleanly onto SS1/23 or SR 11-7 vocabulary. If they do not, the gap between what the team thinks it has built and what the supervisor expects to see is the gap the audit will land in.</p>
</section>
<footer class="essay-footer">
<span><a href="/notes/">← All notes</a></span>
<span><a href="/#approach-heading">Read the approach overview →</a></span>
</footer>

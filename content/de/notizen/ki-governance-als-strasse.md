---
schema: "page"
title: "KI-Governance ist die Straße, keine Bremse | Bamidele Aly"
description: "Warum regulierte Banken scheitern, wenn sie KI-Governance als Hindernis betrachten, und wie risikogestufte Kontrollen skalierbare Finanz-KI ermöglichen."
layout: "article"
is_article: "true"
og_type: "article"
nav_notes: "true"
date: "2026-05-16"
news_publication_date: "2026-05-16"
date_human: "Mai 2026"
reading_time: "6 Min. Lesezeit"
pdf_stem: "de-notizen-ki-governance-als-strasse"
eyebrow: "KI-Governance"
headline: "Governance ist die Straße, nicht die Bremsschwelle"
lead: "Der häufigste Fehlerfall bei der Einführung regulierter KI ist, Governance als Reibung zu behandeln. Der Rahmenwechsel, der es zum Laufen bringt."
translation_key: "note-ai-governance-road"
en_url: "/notes/ai-governance-as-road/"
fr_url: "/fr/notes/gouvernance-ia-comme-route/"
de_url: "/de/notizen/ki-governance-als-strasse/"
og_image: "ai-governance-as-road.jpg"
og_image_alt: "Governance ist die Straße, nicht die Bremsschwelle — Bamidele Aly"
# --- brand keys (scripts/brand_sync.py) ---
name: "Bamidele Aly"
short_name: "BA"
author: "Bamidele Aly"
copyright_year: "2026"
base_path: "/"
form_origin: "https://formspree.io"
form_action: "https://formspree.io/f/mvojvaej"
language: "de-DE"
locale_root: "de/"
lang_code: "DE"
lang_change: "Sprache wechseln"
en_current: ""
fr_current: ""
de_current: " aria-current=\"true\""
label_made_with: "Erstellt mit SSG"
label_skip: "Zum Hauptinhalt springen"
label_home: "Startseite"
label_langs: "Sprache"
label_projects: "Projekte"
label_historian: "Historikerin"
label_studio: "Atelier"
label_notes: "Notizen"
label_contact: "Kontakt"
label_accessibility: "Barrierefreiheit"
label_privacy: "Datenschutz"
slug_projects: "projekte/"
slug_historian: "historikerin/"
slug_studio: "atelier/"
slug_notes: "notizen/"
slug_contact: "kontakt/"
slug_accessibility: "barrierefreiheit/"
slug_privacy: "datenschutz/"
footer_writing: "Texte & Projekte"
footer_hub: "Profil"
footer_trust: "Governance"
footer_feeds: "Feeds"
footer_sitemap: "Sitemap"
footer_licence: "Alle Rechte vorbehalten."
footer_colophon: "WCAG 2.2 AAA und PDF/A-4f in CI geprüft."
label_theme: "Design"
label_theme_system: "System"
label_theme_light: "Hell"
label_theme_dark: "Dunkel"
label_by: "Von"
label_published: "Veröffentlicht am"
label_download_pdf: "PDF herunterladen (PDF/A-4f)"
label_print_digital: "Barrierefreie digitale Version"
label_print_scan: "Scannen Sie den QR-Code, um den kanonischen Artikel mit Links und Quellen zu öffnen."
slug_thanks: "danke/"
form_subject: "Bamidele Aly — Anfrage über die Website (DE)"
form_honeypot: "Leer lassen"
form_required: "erforderlich"
form_name: "Name"
form_name_ph: "Ihr Name"
form_org: "Organisation"
form_org_ph: "Optional"
form_email: "E-Mail"
form_email_ph: "sie@beispiel.de"
form_purpose: "Anliegen"
form_purpose_ph: "Bitte wählen…"
form_purpose_speaking: "Vortrag oder Panel"
form_purpose_advisory: "Beratungsgespräch"
form_purpose_academic: "Akademische Zusammenarbeit"
form_purpose_press: "Presse oder Medien"
form_purpose_other: "Sonstiges"
form_timeline: "Zeitraum"
form_timeline_ph: "Wann?"
form_tl_q1: "Dieses Quartal"
form_tl_q2: "Nächstes Quartal"
form_tl_6m: "Innerhalb von 6 Monaten"
form_tl_open: "Sondierend — ohne festes Datum"
form_message: "Worüber möchten Sie sprechen?"
form_message_hint: "Ein paar Sätze reichen — je klarer der Rahmen, desto schneller die Antwort."
form_message_ph: "Schildern Sie kurz Kontext, Zielgruppe und gewünschtes Ergebnis."
form_submit: "Nachricht senden"
form_linkedin: "Auf LinkedIn vernetzen"
form_fallback: "Lieber kein Formular?"
form_reveal: "E-Mail anzeigen"
form_reveal_aria: "E-Mail-Adresse anzeigen"
---

<section class="essay-chapter" id="camps">
<h2>Zwei Lager, die nicht zusammenarbeiten können</h2>
<p>Der Großteil der „KI für die Finanzwelt"-Ratschläge zerfällt in zwei Lager. Im ersten sind Ingenieure, die nicht verstehen, warum die Aufseher nervös sind. Sie schreiben Proofs of Concept, die zeigen, was technisch möglich ist, und gehen davon aus, dass die Bereitstellungsfrage „Change Management" sei. Im zweiten sind Risikoprofis, die nicht verstehen, was die Technik tatsächlich kann. Sie schreiben Rahmen, die Anwendungsklassen verbieten, die die Technik längst hinter sich gelassen hat.</p>
<p>Beide Lager veröffentlichen dann Rahmen, die das jeweils andere Lager nicht nutzen kann. Das erste behandelt jedes Modell als einzelnes auslieferbares Artefakt und ignoriert die aufsichtliche Pipeline. Das zweite behandelt jedes Modell als Blackbox und verlangt Kontrollen, die — wörtlich angewandt — den Einsatz jedes nicht-deterministischen Systems verbieten. Beide scheitern bei der ersten Aufsichtsbegehung, nur in entgegengesetzter Richtung.</p>
<p>Der Weg hindurch ist weder Tempo noch Vorsicht; es ist der richtige Rahmen dafür, wozu die Kontrollen dienen.</p>
</section>
<section class="essay-chapter" id="question">
<h2>Die eigentliche Frage</h2>
<p>Die Frage, die zählt, wenn generative KI in einen regulierten Finanzprozess eintritt, ist nicht „Ist das Modell gut genug?". Sie lautet „Kann ein Aufseher nachvollziehen, was geschehen ist?". Das verschiebt die Kontrollfläche.</p>
<p>In einem KI-freien Ablauf sitzen die Kontrollen am Menschen. Der Name des Reviewers steht auf der Akte; die Akte verweist auf die Quelldokumente; die Quelldokumente sind versioniert. Ein Aufseher kann im Nachhinein rekonstruieren, was bedacht und entschieden wurde. Die Re-Review der menschlichen Arbeit ist die Kontrolleinheit.</p>
<p>Wenn ein Modell die Offenlegung entwirft, bricht das. Die Ausgabe des Modells ist nicht sein Reasoning. Der Prompt ist eine Eingabe unter vielen; das Fine-Tuning-Korpus eine zweite; der Systemprompt eine dritte; die Temperatur eine vierte. Nichts davon ist in der Offenlegung selbst sichtbar. Die Kontrollfläche muss sich also verschieben: vom Prüfen der Arbeit zum Prüfen des Modellverhaltens um die Arbeit herum.</p>
<p>Drei Dinge müssen nachvollziehbar werden: Herkunft der Eingaben, Entscheidungspfad, Versionsgeschichte der Ausgaben. Alles andere scheitert, sobald ein Aufseher sich mit dem Artefakt hinsetzt und fragt: „Wie kam dieser Absatz zustande?".</p>
</section>
<p class="essay-pull">Die Frage lautet nicht „Ist das Modell gut genug?". Sie lautet „Kann ein Aufseher nachvollziehen, was geschehen ist?".</p>
<section class="essay-chapter" id="instruments">
<h2>Praktische Instrumente</h2>
<p>Drei, die wirklich Arbeit leisten. <strong>Risikobasierte Klassifizierung</strong>: Nicht jede KI ist gleich. Ein LLM, das ein Memo zur Freigabe durch einen Senior entwirft, gehört in eine andere Risikoklasse als ein Modell, das Kreditrisiken scort, das wiederum in eine andere Klasse als eines, das die Eigenmittel beeinflusst. Das Erste braucht Entwurfs-Review-Kontrollen; das Zweite laufende Performance-Überwachung; das Dritte vollwertige Modellrisiko-Governance. Der Fehler ist, ein einziges Kontrollset überall anzuwenden.</p>
<p><strong>Das AI Project Canvas</strong>: ein einseitiges Artefakt, das das Team zwingt, vor der ersten Codezeile zu erklären, was das Modell tun wird, wer es prüft, wie der auditierbare Pfad aussieht und was geschieht, wenn es falsch antwortet. Als Dokumenttyp ist es nicht neu — jede Aufsicht hat ein Pendant —, aber die Disziplin, es als <em>ersten</em> Designschritt auszufüllen, statt als letzten Compliance-Schritt, ändert, welche Projekte überhaupt starten.</p>
<p><strong>Aufsichtliche Anschlussfähigkeit</strong>: Kontrollen so entwerfen, dass sie zu dem passen, wonach Aufseher bereits suchen, in deren Vokabular. PRA, FCA, EZB und OCC haben Erwartungen an Modellrisiken veröffentlicht, die der generativen KI um ein Jahrzehnt vorausgehen. Die Kontrollen eines LLM-basierten Beratungswerkzeugs müssen sauber auf SS1/23 oder SR 11-7 abbilden. Tun sie das nicht, ist die Lücke zwischen dem, was das Team meint gebaut zu haben, und dem, was die Aufsicht erwartet, exakt die Lücke, in der der Audit landen wird.</p>
</section>
<footer class="essay-footer">
<span><a href="/de/notizen/">← Alle Notizen</a></span>
<span><a href="/de/#approach-heading">Den Ansatzüberblick lesen →</a></span>
</footer>

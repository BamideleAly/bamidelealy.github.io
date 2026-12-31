/*!
 * SPDX-License-Identifier: MIT
 */
/* Counsel — site interactions */
(function () {
  "use strict";

  document.querySelectorAll("#year").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Move SSG search button into header slot when needed
  var searchSlot = document.querySelector("[data-ssg-search]");
  var searchButton = document.getElementById("ssg-search-btn");
  if (searchSlot && searchButton) {
    searchSlot.replaceWith(searchButton);
  }

  // Print: expand disclosures for print and restore afterwards
  var printOpenedDetails = [];
  var openDetailsForPrint = function () {
    printOpenedDetails = [];
    document.querySelectorAll("details").forEach(function (details) {
      if (!details.open) {
        printOpenedDetails.push(details);
        details.open = true;
        details.setAttribute("data-print-opened", "true");
      }
    });
  };
  var restoreDetailsAfterPrint = function () {
    printOpenedDetails.forEach(function (details) {
      details.open = false;
      details.removeAttribute("data-print-opened");
    });
    printOpenedDetails = [];
  };
  if ("onbeforeprint" in window) {
    window.addEventListener("beforeprint", function () {
      openDetailsForPrint();
      trackEvent("article_print_start", { url: canonicalUrl() });
    });
    window.addEventListener("afterprint", restoreDetailsAfterPrint);
  }
  if (window.matchMedia) {
    var printMedia = window.matchMedia("print");
    var onPrintMediaChange = function (event) {
      if (event.matches) openDetailsForPrint();
      else restoreDetailsAfterPrint();
    };
    if (printMedia.addEventListener) printMedia.addEventListener("change", onPrintMediaChange);
    else if (printMedia.addListener) printMedia.addListener(onPrintMediaChange);
  }

  var hLang = (document.documentElement.getAttribute("lang") || "en").slice(0, 2).toLowerCase();
  var L = hLang === "fr" ? {
    openNav: "Ouvrir la navigation",
    closeNav: "Fermer la navigation"
  } : hLang === "de" ? {
    openNav: "Navigation öffnen",
    closeNav: "Navigation schließen"
  } : {
    openNav: "Open navigation",
    closeNav: "Close navigation"
  };

  var trackEvent = function (name, data) {
    var payload = {
      event: name,
      path: window.location.pathname,
      title: document.title,
      ts: new Date().toISOString()
    };
    Object.keys(data || {}).forEach(function (key) { payload[key] = data[key]; });
    window.dispatchEvent(new CustomEvent("site:analytics", { detail: payload }));
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(payload);
    var analyticsEndpoint = (document.body && document.body.getAttribute("data-analytics")) || "";
    if (analyticsEndpoint && navigator.sendBeacon) {
      navigator.sendBeacon(analyticsEndpoint, JSON.stringify(payload));
    }
  };

  var canonicalUrl = function () {
    var canonical = document.querySelector('link[rel="canonical"]');
    return canonical ? canonical.getAttribute("href") : window.location.href;
  };

  var buildArticleToc = function () {
    var article = document.querySelector('article[role="article"]');
    var hero = article && article.querySelector(".essay-hero");
    var body = article && article.querySelector(".essay-body .container");
    if (!article || !hero || !body || article.querySelector(".article-toc")) return;
    var headings = Array.prototype.slice.call(body.querySelectorAll(".report-nav h2, .programme-map h2, .essay-chapter > h2"));
    if (headings.length < 4) return;
    var tocLabels = hLang === "fr" ? { title: "Dans cet article", jump: "Aller à " }
      : hLang === "de" ? { title: "In diesem Artikel", jump: "Springen zu " }
      : { title: "In this article", jump: "Jump to " };
    var nav = document.createElement("nav");
    nav.className = "article-toc";
    nav.setAttribute("aria-label", tocLabels.title);
    var inner = document.createElement("div");
    inner.className = "container article-toc-inner";
    var heading = document.createElement("p");
    heading.className = "article-toc-label";
    heading.textContent = tocLabels.title;
    var list = document.createElement("ol");
    list.className = "article-toc-list";
    headings.forEach(function (headingEl, index) {
      var parentId = headingEl.closest("[id]");
      var targetId = headingEl.id || (parentId && parentId.id) || "section-" + (index + 1);
      if (!headingEl.id && (!parentId || !parentId.id)) headingEl.id = targetId;
      var text = headingEl.textContent.trim().replace(/\s+/g, " ");
      var item = document.createElement("li");
      var link = document.createElement("a");
      link.href = "#" + encodeURIComponent(targetId);
      link.textContent = text;
      link.addEventListener("click", function () {
        trackEvent("article_toc_click", { target: targetId, label: text });
      });
      item.appendChild(link);
      list.appendChild(item);
    });
    inner.appendChild(heading);
    inner.appendChild(list);
    nav.appendChild(inner);
    hero.insertAdjacentElement("afterend", nav);
  };
  buildArticleToc();

  // Current-page indicators for primary navigation and footer links
  var currentPath = window.location.pathname.replace(/\/index\.html$/, "/");
  document.querySelectorAll(".nav-link, .site-footer a").forEach(function (link) {
    var href = link.getAttribute("href");
    if (!href || href.startsWith("http") || href.startsWith("mailto:") || href.startsWith("#")) return;
    var linkPath;
    try {
      linkPath = new URL(href, window.location.href).pathname.replace(/\/index\.html$/, "/");
    } catch (e) {
      return;
    }
    var exact = linkPath === currentPath;
    var section = linkPath !== "/" && currentPath.startsWith(linkPath) && /\/(notes|notizen)\//.test(linkPath);
    if (exact || section) {
      link.classList.add("active");
      link.setAttribute("aria-current", exact ? "page" : "location");
    }
  });

  // Mobile navigation disclosure
  var nav = document.querySelector(".site-nav");
  var navToggle = document.getElementById("navToggle");
  if (nav && navToggle) {
    var closeNav = function () {
      nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    };
    navToggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      var labelSpan = navToggle.querySelector(".visually-hidden");
      if (labelSpan) labelSpan.textContent = open ? L.closeNav : L.openNav;
    });
    nav.querySelectorAll(".nav-link").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        closeNav();
        navToggle.focus();
      }
    });
  }

  // Sticky header shadow on scroll
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      if (window.scrollY > 4) header.classList.add("scrolled");
      else header.classList.remove("scrolled");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // Three-state theme mode control (System -> Light -> Dark -> System)
  var rootEl = document.documentElement;
  var modeBtn = document.getElementById("mode-toggle");
  var modeState = document.getElementById("mode-state");
  if (modeBtn && modeState) {
    var modeOrder = ["system", "light", "dark"];
    var modeLabels = {
      system: modeState.getAttribute("data-label-system") || modeState.textContent.trim() || "System",
      light: modeBtn.getAttribute("data-label-light") || "Light",
      dark: modeBtn.getAttribute("data-label-dark") || "Dark"
    };
    var currentMode = function () {
      var attr = rootEl.getAttribute("data-theme");
      return attr === "light" || attr === "dark" ? attr : "system";
    };
    var applyMode = function (next) {
      if (next === "system") {
        rootEl.removeAttribute("data-theme");
        try { localStorage.removeItem("theme"); } catch (e) { /* no-op */ }
      } else {
        rootEl.setAttribute("data-theme", next);
        try { localStorage.setItem("theme", next); } catch (e) { /* no-op */ }
      }
      modeState.textContent = modeLabels[next];
      document.dispatchEvent(new CustomEvent("themechange", { detail: { theme: next } }));
    };
    modeState.textContent = modeLabels[currentMode()];
    modeBtn.addEventListener("click", function () {
      var idx = modeOrder.indexOf(currentMode());
      applyMode(modeOrder[(idx + 1) % modeOrder.length]);
    });
  }

  // Language switcher dropdown + upgrade static locale links from <link rel="alternate" hreflang="...">
  var altByLang = {};
  document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(function (link) {
    var code = (link.getAttribute("hreflang") || "").slice(0, 2).toLowerCase();
    var href = link.getAttribute("href");
    if (code && href && code !== "x-") {
      try {
        var parsed = new URL(href, window.location.href);
        altByLang[code] = parsed.origin === window.location.origin ? parsed.pathname + parsed.search : href;
      } catch (e) {
        altByLang[code] = href;
      }
    }
  });
  document.querySelectorAll("[data-lang-switch]").forEach(function (switchRoot) {
    switchRoot.querySelectorAll(".lang-switch-menu a[lang]").forEach(function (a) {
      var code = (a.getAttribute("lang") || "").slice(0, 2).toLowerCase();
      if (altByLang[code]) a.setAttribute("href", altByLang[code]);
    });
    var trigger = switchRoot.querySelector(".lang-switch-trigger");
    if (!trigger) return;
    var close = function () {
      switchRoot.setAttribute("data-open", "false");
      trigger.setAttribute("aria-expanded", "false");
    };
    var open = function () {
      switchRoot.setAttribute("data-open", "true");
      trigger.setAttribute("aria-expanded", "true");
    };
    trigger.addEventListener("click", function (e) {
      e.stopPropagation();
      if (switchRoot.getAttribute("data-open") === "true") close();
      else open();
    });
    document.addEventListener("click", function (e) {
      if (!switchRoot.contains(e.target)) close();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && switchRoot.getAttribute("data-open") === "true") close();
    });
  });

  // Contact intake form — progressive POST fetch with mailto fallback & email reveal
  var form = document.getElementById("intakeForm");
  if (form) {
    var statusEl = document.getElementById("intakeStatus");
    var revealBtn = document.getElementById("emailReveal");
    var revealedEl = document.getElementById("emailRevealed");

    var fT = hLang === "fr" ? {
      sending: "Envoi en cours…",
      opening: "Ouverture de votre messagerie avec un brouillon prérempli…",
      required: "Merci de compléter les champs obligatoires en surbrillance.",
      invalidEmail: "Merci de saisir une adresse e-mail correcte.",
      failPrefix: "L’envoi a échoué (HTTP ",
      retry: " Veuillez réessayer plus tard.",
      network: "Erreur réseau. Veuillez réessayer plus tard.",
      mailFail: "Impossible de composer l’e-mail. Veuillez réessayer le formulaire."
    } : hLang === "de" ? {
      sending: "Wird gesendet…",
      opening: "Ihr E-Mail-Programm wird mit einem vorausgefüllten Entwurf geöffnet…",
      required: "Bitte füllen Sie die hervorgehobenen Pflichtfelder aus.",
      invalidEmail: "Bitte geben Sie eine gültige E-Mail-Adresse ein.",
      failPrefix: "Senden fehlgeschlagen (HTTP ",
      retry: " Bitte versuchen Sie es später erneut.",
      network: "Netzwerkfehler. Bitte versuchen Sie es später erneut.",
      mailFail: "E-Mail kann nicht erstellt werden. Bitte das Formular erneut versuchen."
    } : {
      sending: "Sending…",
      opening: "Opening your email client with a pre-filled draft…",
      required: "Please complete the highlighted required fields.",
      invalidEmail: "Please enter a valid email address.",
      failPrefix: "Submission failed (HTTP ",
      retry: " Please try again shortly.",
      network: "Network error. Please try again shortly.",
      mailFail: "Unable to compose email. Please try the form again."
    };

    var decodeAddr = function (b64) {
      try { return atob(b64 || ""); } catch (e) { return ""; }
    };

    var parseSafeEmail = function (b64) {
      var raw = decodeAddr(b64).trim();
      var parts = raw.split("@");
      if (parts.length !== 2) return null;
      var local = parts[0];
      var domain = parts[1];
      if (!/^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+$/.test(local)) return null;
      if (!/^[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$/.test(domain)) return null;
      var domainLabels = domain.split(".").map(function (seg) {
        return encodeURIComponent(seg);
      });
      return {
        display: local + "@" + domain,
        href: "mailto:" + encodeURIComponent(local) + "@" + domainLabels.join(".")
      };
    };

    if (revealBtn && revealedEl) {
      revealBtn.addEventListener("click", function () {
        var mail = parseSafeEmail(form.getAttribute("data-mailto"));
        if (!mail) return;
        revealedEl.href = mail.href;
        revealedEl.textContent = mail.display;
        revealedEl.hidden = false;
        revealBtn.hidden = true;
      });
    }

    var setStatus = function (msg, state) {
      if (!statusEl) return;
      statusEl.textContent = msg;
      if (state) statusEl.setAttribute("data-state", state);
      else statusEl.removeAttribute("data-state");
      statusEl.hidden = !msg;
    };

    var validate = function () {
      var firstInvalid = null;
      var emailInvalid = false;
      Array.prototype.forEach.call(form.querySelectorAll("[required]"), function (el) {
        var val = (el.value || "").trim();
        var ok = val.length > 0;
        if (ok && el.type === "email") {
          ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val);
          if (!ok) emailInvalid = true;
        }
        if (!ok) {
          el.setAttribute("aria-invalid", "true");
          if (!firstInvalid) firstInvalid = el;
        } else {
          el.removeAttribute("aria-invalid");
        }
      });
      if (firstInvalid) {
        setStatus(emailInvalid && firstInvalid.type === "email" ? fT.invalidEmail : fT.required, "error");
        firstInvalid.focus();
        return false;
      }
      setStatus("");
      return true;
    };

    form.addEventListener("input", function (e) {
      if (e.target && e.target.getAttribute("aria-invalid") === "true") {
        if ((e.target.value || "").trim().length > 0) e.target.removeAttribute("aria-invalid");
      }
    });

    var sanitizeSameOriginPath = function (raw, fallback) {
      var candidate = (raw || "").trim();
      if (!candidate) return fallback;
      try {
        var parsed = new URL(candidate, window.location.origin);
        if (parsed.origin !== window.location.origin) return fallback;
        var segments = parsed.pathname.split("/").map(function (seg) {
          return encodeURIComponent(decodeURIComponent(seg));
        });
        return segments.join("/") + (parsed.hash ? "#" + encodeURIComponent(parsed.hash.slice(1)) : "");
      } catch (e) {
        return fallback;
      }
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var gotcha = form.querySelector('input[name="_gotcha"]');
      if (gotcha && gotcha.value) return;
      if (!validate()) return;

      var endpoint = (form.getAttribute("action") || "").trim();
      var redirect = sanitizeSameOriginPath(form.getAttribute("data-redirect"), "/thanks/");
      var useEndpoint = endpoint && /^https?:\/\//.test(endpoint) && endpoint.indexOf("YOUR_FORM_ID") === -1;

      if (useEndpoint) {
        var submitBtn = form.querySelector('button[type="submit"]');
        if (submitBtn) submitBtn.disabled = true;
        setStatus(fT.sending);
        var fd = new FormData(form);
        fetch(endpoint, {
          method: "POST",
          body: fd,
          headers: { Accept: "application/json" }
        }).then(function (r) {
          if (r.ok) {
            window.location.assign(redirect);
            return null;
          }
          return r.json().catch(function () { return {}; }).then(function (body) {
            var detail = (body && body.errors && body.errors[0] && body.errors[0].message) || "";
            setStatus(fT.failPrefix + r.status + ")." + (detail ? " " + detail : fT.retry), "error");
            if (submitBtn) submitBtn.disabled = false;
          });
        }).catch(function () {
          setStatus(fT.network, "error");
          if (submitBtn) submitBtn.disabled = false;
        });
        return;
      }

      var data = {};
      Array.prototype.forEach.call(form.elements, function (el) {
        if (!el.name || el.name.charAt(0) === "_") return;
        data[el.name] = (el.value || "").trim();
      });
      var host = (window.location && window.location.hostname) ? window.location.hostname : "website";
      var subject = "[" + (data.purpose || "Enquiry") + "] " + (data.name || "Website enquiry");
      var body = [
        "Name: " + (data.name || ""),
        "Organisation: " + (data.organisation || "—"),
        "Email: " + (data.email || ""),
        "Purpose: " + (data.purpose || ""),
        "Timeline: " + (data.timeline || "—"),
        "",
        data.message || "",
        "",
        "—",
        "Submitted from " + host
      ].join("\n");
      var toMail = parseSafeEmail(form.getAttribute("data-mailto"));
      if (!toMail) { setStatus(fT.mailFail, "error"); return; }
      setStatus(fT.opening);
      window.location.assign(toMail.href + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body));
    });
  }

  // Article sharing, copy-link, and static PDF download toolbar
  var buildSafePdfPath = function (raw) {
    var candidate = (raw || "").trim();
    if (!candidate) return "";
    try {
      var parsed = new URL(candidate, window.location.origin);
      if (parsed.origin !== window.location.origin || !/\.pdf$/i.test(parsed.pathname)) return "";
      var segments = parsed.pathname.split("/").map(function (seg) {
        return encodeURIComponent(decodeURIComponent(seg));
      });
      return {
        href: segments.join("/"),
        filename: segments[segments.length - 1] || "article.pdf"
      };
    } catch (e) {
      return "";
    }
  };
  var articleEl = document.querySelector('article[role="article"]');
  var articleHero = document.querySelector(".essay-hero");
  var articleMeta = articleHero && articleHero.querySelector(".essay-meta");
  if (articleHero && articleMeta && !articleHero.querySelector(".article-actions")) {
    var shareUrl = canonicalUrl();
    var pdfInfo = buildSafePdfPath(articleEl && articleEl.getAttribute("data-pdf-href"));
    var titleEl = articleHero.querySelector(".essay-title");
    var shareTitle = titleEl ? titleEl.textContent.trim() : document.title;
    var encodedUrl = encodeURIComponent(shareUrl);
    var encodedTitle = encodeURIComponent(shareTitle);
    var actions = document.createElement("div");
    actions.className = "article-actions";
    var actionLabels = hLang === "fr" ? {
      group: "Partager, enregistrer ou imprimer l’article",
      visible: "Partager ou imprimer l’article",
      sharePrefix: "Partager sur ",
      copy: "Copier le lien de l’article",
      copied: "Lien de l’article copié",
      prompt: "Copier le lien de l’article",
      print: "Télécharger le PDF"
    } : hLang === "de" ? {
      group: "Artikel teilen, speichern oder drucken",
      visible: "Artikel teilen oder drucken",
      sharePrefix: "Teilen auf ",
      copy: "Artikellink kopieren",
      copied: "Artikellink kopiert",
      prompt: "Artikellink kopieren",
      print: "PDF herunterladen"
    } : {
      group: "Share, save or print article",
      visible: "Share or print article",
      sharePrefix: "Share on ",
      copy: "Copy article link",
      copied: "Article link copied",
      prompt: "Copy article link",
      print: "Download PDF"
    };
    actions.setAttribute("role", "group");
    actions.setAttribute("aria-label", actionLabels.group);

    var icons = {
      shareNet: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5.001 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.83v1.64h.05c.53-1 1.84-2.06 3.79-2.06 4.05 0 4.8 2.67 4.8 6.14V21h-4v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.13 1.45-2.13 2.94V21h-4V9Z"/></svg>',
      x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.86 10.47 21.15 2h-1.73l-6.33 7.36L8.03 2H2.2l7.64 11.12L2.2 22h1.73l6.68-7.77L15.95 22h5.83l-7.92-11.53Zm-2.36 2.75-.77-1.1L4.57 3.3H7.2l4.98 7.13.77 1.1 6.47 9.27h-2.63l-5.29-7.58Z"/></svg>',
      facebook: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8.7V6.9c0-.86.2-1.3 1.4-1.3H17V2.2c-.78-.08-1.56-.13-2.35-.14-3.48 0-4.65 2.12-4.65 4.52V8.7H7v3.8h3V22h4v-9.5h2.75l.45-3.8H14Z"/></svg>',
      email: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M4 6h16v12H4z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="m4 7 8 6 8-6"/></svg>',
      copy: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M10 13a5 5 0 0 0 7.07 0l2.12-2.12a5 5 0 0 0-7.07-7.07L10.9 5.03"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M14 11a5 5 0 0 0-7.07 0L4.81 13.12a5 5 0 0 0 7.07 7.07l1.22-1.22"/></svg>',
      pdf: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M7 2.75h6.2L18 7.55v13.7H7z"/><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M13 2.75V8h5"/><path fill="currentColor" d="M8.75 15.75h.85c.8 0 1.35-.48 1.35-1.2 0-.74-.53-1.17-1.36-1.17H7.9v4.5h.85v-2.13Zm0-.72v-.93h.72c.4 0 .62.17.62.46 0 .3-.23.47-.62.47h-.72Zm3.05 2.85h1.53c1.4 0 2.28-.88 2.28-2.25s-.88-2.25-2.28-2.25H11.8v4.5Zm.86-.75v-3h.62c.88 0 1.43.56 1.43 1.5s-.55 1.5-1.43 1.5h-.62Zm3.75.75h.86v-1.76h1.68v-.74h-1.68v-1.25h1.88v-.75h-2.74v4.5Z"/></svg>'
    };
    var links = [
      ["LinkedIn", "https://www.linkedin.com/sharing/share-offsite/?url=" + encodedUrl, icons.shareNet],
      ["X", "https://twitter.com/intent/tweet?url=" + encodedUrl + "&text=" + encodedTitle, icons.x],
      ["Facebook", "https://www.facebook.com/sharer/sharer.php?u=" + encodedUrl, icons.facebook],
      ["Email", "mailto:?subject=" + encodedTitle + "&body=" + encodedUrl, icons.email]
    ];
    var label = document.createElement("span");
    label.className = "article-actions-label";
    label.textContent = actionLabels.visible;
    actions.appendChild(label);
    links.forEach(function (item) {
      var anchor = document.createElement("a");
      anchor.className = "article-share-link";
      anchor.href = item[1];
      if (item[0] !== "Email") {
        anchor.target = "_blank";
        anchor.rel = "noopener noreferrer";
      }
      anchor.setAttribute("aria-label", actionLabels.sharePrefix + item[0]);
      anchor.innerHTML = item[2];
      anchor.addEventListener("click", function () {
        trackEvent("article_share_click", { channel: item[0], url: shareUrl });
      });
      actions.appendChild(anchor);
    });
    var copyButton = document.createElement("button");
    copyButton.className = "article-copy-link";
    copyButton.type = "button";
    copyButton.setAttribute("aria-label", actionLabels.copy);
    copyButton.innerHTML = icons.copy;
    copyButton.addEventListener("click", function () {
      var done = function () {
        trackEvent("article_copy_link", { url: shareUrl });
        copyButton.setAttribute("aria-label", actionLabels.copied);
        setTimeout(function () { copyButton.setAttribute("aria-label", actionLabels.copy); }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(shareUrl).then(done).catch(function () {
          window.prompt(actionLabels.prompt, shareUrl);
        });
      } else {
        window.prompt(actionLabels.prompt, shareUrl);
      }
    });
    actions.appendChild(copyButton);
    if (pdfInfo) {
      var pdfLink = document.createElement("a");
      pdfLink.className = "article-pdf-link";
      pdfLink.href = pdfInfo.href;
      pdfLink.download = pdfInfo.filename;
      pdfLink.setAttribute("aria-label", actionLabels.print + ": " + shareTitle);
      pdfLink.setAttribute("title", actionLabels.print);
      pdfLink.innerHTML = icons.pdf;
      pdfLink.addEventListener("click", function (event) {
        trackEvent("article_pdf_download", { url: shareUrl, pdf: pdfInfo.href });
        if (event.altKey) {
          event.preventDefault();
          openDetailsForPrint();
          window.print();
        }
      });
      actions.appendChild(pdfLink);
    }
    articleMeta.insertAdjacentElement("afterend", actions);
  }

  // Populate Apple Style Guide running print footer title via same-origin CSSOM
  (function () {
    var headingEl = document.querySelector(".essay-title, h1");
    var authorEl = document.querySelector('meta[name="author"]');
    var headingText = headingEl ? (headingEl.textContent || "").replace(/\s+/g, " ").trim() : "";
    var authorText = authorEl ? (authorEl.getAttribute("content") || "").trim() : "";
    var combined = authorText && headingText ? authorText + " \u00b7 " + headingText : (headingText || authorText);
    var safeFooter = combined.replace(/["\\\r\n{}<>]/g, "").trim();
    if (!safeFooter || !document.styleSheets) return;
    if (safeFooter.length > 76) safeFooter = safeFooter.slice(0, 75).trimEnd() + "\u2026";
    for (var i = 0; i < document.styleSheets.length; i += 1) {
      try {
        var sheet = document.styleSheets[i];
        if (sheet && sheet.cssRules) {
          sheet.insertRule(':root { --print-footer-title: "' + safeFooter + '"; }', sheet.cssRules.length);
          break;
        }
      } catch (e) { /* skip cross-origin or locked stylesheet */ }
    }
  })();

  // Gentle scroll reveal where motion is permitted
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduceMotion && "IntersectionObserver" in window) {
    var targets = document.querySelectorAll(
      ".card, .note, .agent-card, .timeline > li, .project-detail-inner, .feature-grid > *, .studio-split > *"
    );
    targets.forEach(function (el) { el.classList.add("reveal"); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
  }
})();

/* DIAGRAM-STANDARD.md lazy MermaidJS renderer (zero cost on non-diagram pages). */
(async function bamideleMermaidInit() {
  "use strict";
  var blocks = document.querySelectorAll("pre.mermaid");
  if (!blocks.length) return;
  blocks.forEach(function (el) {
    el.dataset.mermaidSrc = el.textContent || "";
  });

  var SVG_NS = "http://www.w3.org/2000/svg";
  var ICONS = {
    chat:   ["M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"],
    route:  ["M16 3h5v5", "M4 20L21 3", "M21 16v5h-5", "M15 15l6 6", "M4 4l5 5"],
    cpu:    ["M9 9h6v6H9z", "M4 4h16v16H4z", "M9 1v3", "M15 1v3", "M9 20v3", "M15 20v3", "M20 9h3", "M20 14h3", "M1 9h3", "M1 14h3"],
    shield: ["M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z", "M9 12l2 2 4-4"],
    lock:   ["M5 11h14v10H5z", "M7 11V7a5 5 0 0 1 10 0v4"],
    proof:  ["M12 2l3 6 6 .9-4.5 4.3 1.1 6.2L12 16.5 6.4 19.4l1.1-6.2L3 8.9 9 8z"],
    cloud:  ["M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"],
    db:     ["M12 3c-4.97 0-9 1.34-9 3v12c0 1.66 4.03 3 9 3s9-1.34 9-3V6c0-1.66-4.03-3-9-3z", "M3 12c0 1.66 4.03 3 9 3s9-1.34 9-3", "M3 6c0 1.66 4.03 3 9 3s9-1.34 9-3"],
    audit:  ["M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z", "M14 2v6h6", "M9 15l2 2 4-4"],
    box:    ["M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z", "M3.27 6.96L12 12.01l8.73-5.05", "M12 22.08V12"],
    layers: ["M12 2L2 7l10 5 10-5-10-5z", "M2 17l10 5 10-5", "M2 12l10 5 10-5"],
    check:  ["M22 11.08V12a10 10 0 1 1-5.93-9.14", "M22 4L12 14.01l-3-3"],
    heart:  ["M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"],
    globe:  ["M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20z", "M2 12h20", "M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"],
    users:  ["M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2", "M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z", "M23 21v-2a4 4 0 0 0-3-3.87", "M16 3.13a4 4 0 0 1 0 7.75"],
    book:   ["M4 19.5A2.5 2.5 0 0 1 6.5 17H20", "M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"]
  };

  function buildIconSvg(name) {
    var paths = ICONS[name] || ICONS.box;
    var svg = document.createElementNS(SVG_NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    paths.forEach(function (d) {
      var p = document.createElementNS(SVG_NS, "path");
      p.setAttribute("d", d);
      svg.appendChild(p);
    });
    return svg;
  }

  function injectIcons() {
    document.querySelectorAll("pre.mermaid .gi").forEach(function (badge) {
      if (badge.querySelector("svg")) return;
      var cls = badge.className || "";
      var match = cls.match(/\bico-([a-z]+)\b/);
      badge.appendChild(buildIconSvg(match ? match[1] : "box"));
    });
  }

  function fitCardsAndClusters() {
    document.querySelectorAll("pre.mermaid > svg g.node").forEach(function (node) {
      var gc = node.querySelector(".gc");
      var foreignObj = node.querySelector("foreignObject");
      var rect = node.querySelector("rect.basic, rect.label-container, rect");
      if (!gc || !foreignObj || !rect) return;
      var neededW = Math.ceil(gc.scrollWidth) + 8;
      var foreignW = parseFloat(foreignObj.getAttribute("width") || "0");
      var rectW = parseFloat(rect.getAttribute("width") || "0");
      if (neededW > foreignW) {
        var diff = neededW - foreignW;
        foreignObj.setAttribute("width", String(neededW));
        var lblG = foreignObj.parentElement;
        if (lblG) {
          var tr = lblG.getAttribute("transform") || "";
          var m = tr.match(/translate\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)/);
          if (m) {
            lblG.setAttribute("transform", "translate(" + (parseFloat(m[1]) - diff / 2) + ", " + m[2] + ")");
          }
        }
      }
      if (neededW + 12 > rectW) {
        var newRW = neededW + 12;
        rect.setAttribute("width", String(newRW));
        rect.setAttribute("x", String(-newRW / 2));
      }
    });

    document.querySelectorAll("pre.mermaid > svg g.statediagram-state").forEach(function (st) {
      var rect = st.querySelector("rect.basic");
      var foreignObj = st.querySelector("foreignObject");
      if (!rect) return;
      var x = parseFloat(rect.getAttribute("x") || "0");
      var y = parseFloat(rect.getAttribute("y") || "0");
      var w = parseFloat(rect.getAttribute("width") || "0");
      var h = parseFloat(rect.getAttribute("height") || "0");
      if (!w || !h) return;
      var cx = x + w / 2;
      var lblEl = st.querySelector(".nodeLabel, span, div");
      var neededW = lblEl ? Math.ceil(lblEl.scrollWidth) + 28 : 0;
      var newW = Math.max(w + 34, neededW + 12);
      rect.setAttribute("x", String(cx - newW / 2));
      rect.setAttribute("y", String(y - 8));
      rect.setAttribute("width", String(newW));
      rect.setAttribute("height", String(h + 16));
      if (foreignObj) {
        var oldFW = parseFloat(foreignObj.getAttribute("width") || "0");
        var newFW = Math.max(oldFW + 16, neededW);
        var diffFW = newFW - oldFW;
        foreignObj.setAttribute("width", String(newFW));
        var pG = foreignObj.parentElement;
        if (pG && diffFW > 0) {
          var tr = pG.getAttribute("transform") || "";
          var m = tr.match(/translate\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)/);
          if (m) {
            pG.setAttribute("transform", "translate(" + (parseFloat(m[1]) - diffFW / 2) + ", " + m[2] + ")");
          }
        }
      }
    });

    document.querySelectorAll("pre.mermaid > svg path.flowchart-link, pre.mermaid > svg .edgePath path, pre.mermaid > svg path.transition, pre.mermaid > svg .transition").forEach(function (p) {
      p.setAttribute("fill", "none");
      p.style.setProperty("fill", "none", "important");
      var stAttr = (p.getAttribute("style") || "").replace(/\s+/g, "");
      if (stAttr.indexOf("stroke-width:0") !== -1 || p.classList.contains("edge-thickness-invisible")) {
        p.style.setProperty("display", "none", "important");
      }
    });

    document.querySelectorAll("pre.mermaid > svg g.cluster").forEach(function (cluster) {
      var rect = cluster.querySelector("rect");
      if (!rect) return;
      var x = parseFloat(rect.getAttribute("x") || "0");
      var y = parseFloat(rect.getAttribute("y") || "0");
      var w = parseFloat(rect.getAttribute("width") || "0");
      var h = parseFloat(rect.getAttribute("height") || "0");
      if (!w || !h) return;
      rect.setAttribute("x", String(x - 16));
      rect.setAttribute("y", String(y - 14));
      rect.setAttribute("width", String(w + 32));
      rect.setAttribute("height", String(h + 28));
      var lbl = cluster.querySelector(".cluster-label");
      var foreignObj = lbl ? lbl.querySelector("foreignObject") : null;
      var span = lbl ? lbl.querySelector("span, div, p") : null;
      if (lbl && foreignObj && span) {
        var textW = Math.ceil(span.scrollWidth) + 24;
        var targetW = Math.max(parseFloat(foreignObj.getAttribute("width") || "0") + 24, textW);
        foreignObj.setAttribute("width", String(targetW));
        var centerX = (x - 16) + (w + 32) / 2 - targetW / 2;
        var tr = lbl.getAttribute("transform") || "";
        var m = tr.match(/translate\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)/);
        var newY = m ? parseFloat(m[2]) - 8 : y - 6;
        lbl.setAttribute("transform", "translate(" + centerX + ", " + newY + ")");
      }
    });
  }

  function polishSequence() {
    document.querySelectorAll("pre.mermaid > svg").forEach(function (svg) {
      var actors = Array.prototype.slice.call(svg.querySelectorAll("rect.actor"));
      if (!actors.length) return;
      var xs = [];
      actors.forEach(function (r) {
        var rx = Math.round(parseFloat(r.getAttribute("x") || "0"));
        if (xs.indexOf(rx) === -1) xs.push(rx);
      });
      xs.sort(function (a, b) { return a - b; });
      var actorTexts = Array.prototype.slice.call(svg.querySelectorAll("text.actor"));
      actors.forEach(function (r) {
        var rx = Math.round(parseFloat(r.getAttribute("x") || "0"));
        r.classList.add("actor-role-" + ((xs.indexOf(rx) % 3) + 1));
        var rw = parseFloat(r.getAttribute("width") || "0");
        var cx = parseFloat(r.getAttribute("x") || "0") + rw / 2;
        var txt = actorTexts.find(function (t) {
          return Math.abs(parseFloat(t.getAttribute("x") || "0") - cx) < 24;
        });
        if (txt && txt.getBBox && rw > 0) {
          var needed = Math.ceil(txt.getBBox().width) + 40;
          if (needed > rw) {
            r.setAttribute("width", String(needed));
            r.setAttribute("x", String(cx - needed / 2));
          }
        }
      });
      svg.querySelectorAll("rect.rect").forEach(function (band, bIdx) {
        band.setAttribute("rx", "12");
        band.setAttribute("ry", "12");
        band.classList.add("seq-band-" + ((bIdx % 4) + 1));
      });
    });
  }

  function isDarkMode() {
    if (window.matchMedia && window.matchMedia("print").matches) return false;
    var attr = document.documentElement.getAttribute("data-theme");
    if (attr === "dark") return true;
    if (attr === "light") return false;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  }

  function themeVars(dark) {
    if (dark) {
      return {
        fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
        fontSize: "16px",
        primaryColor: "#22252C",
        primaryTextColor: "#F4F5F7",
        primaryBorderColor: "#669DF6",
        lineColor: "#B8C0CC",
        textColor: "#F4F5F7",
        clusterBkg: "#1E2128",
        clusterBorder: "#5F6368",
        actorBkg: "#172B44",
        actorBorder: "#669DF6",
        actorTextColor: "#F4F5F7",
        actorLineColor: "#78909C",
        noteBkgColor: "#22252C",
        noteBorderColor: "#454B57",
        noteTextColor: "#F4F5F7",
        edgeLabelBackground: "#22252C"
      };
    }
    return {
      fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
      fontSize: "15px",
      primaryColor: "#FFFFFF",
      primaryTextColor: "#1C1C1E",
      primaryBorderColor: "#1A73E8",
      lineColor: "#546E7A",
      textColor: "#1C1C1E",
      clusterBkg: "#F5F7FA",
      clusterBorder: "#B0BEC5",
      actorBkg: "#EFF5FF",
      actorBorder: "#1A73E8",
      actorTextColor: "#111317",
      actorLineColor: "#90A4AE",
      noteBkgColor: "#FFFFFF",
      noteBorderColor: "#CFD8DC",
      noteTextColor: "#1C1C1E",
      edgeLabelBackground: "#FFFFFF"
    };
  }

  function sizeSvgs() {
    document.querySelectorAll("pre.mermaid > svg").forEach(function (svg) {
      var vb = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal : null;
      var x = vb ? vb.x : 0;
      var y = vb ? vb.y : 0;
      var w = vb ? vb.width : 0;
      var h = vb ? vb.height : 0;
      if (svg.getBBox) {
        try {
          var bb = svg.getBBox();
          if (bb && bb.width > 0 && bb.height > 0) {
            var minX = w > 0 ? Math.min(x, bb.x) : bb.x;
            var maxX = w > 0 ? Math.max(x + w, bb.x + bb.width) : bb.x + bb.width;
            x = minX;
            w = maxX - minX;
            if (h <= 0) {
              y = bb.y;
              h = bb.height;
            }
          }
        } catch (e) { /* ignore detached SVG */ }
      }
      if (w > 0 && h > 0) {
        var pad = 26;
        svg.setAttribute("viewBox", (x - pad) + " " + (y - pad) + " " + (w + pad * 2) + " " + (h + pad * 2));
      }
      svg.removeAttribute("height");
      svg.removeAttribute("width");
      svg.style.width = "100%";
      svg.style.height = "auto";
      svg.style.maxWidth = (w > 0 && w < 520) ? (Math.max(Math.round(w * 1.2), 580) + "px") : "100%";
    });
  }

  function dedupeSvgIds() {
    var seen = Object.create(null);
    document.querySelectorAll("pre.mermaid > svg").forEach(function (svg, idx) {
      var rename = Object.create(null);
      svg.querySelectorAll("[id]").forEach(function (node) {
        var orig = node.getAttribute("id");
        if (!orig) return;
        if (!seen[orig]) { seen[orig] = true; return; }
        var fresh = "m" + idx + "-" + orig;
        node.setAttribute("id", fresh);
        rename[orig] = fresh;
      });
      if (!Object.keys(rename).length) return;
      svg.querySelectorAll("*").forEach(function (el) {
        for (var i = 0; i < el.attributes.length; i++) {
          var attr = el.attributes[i];
          var val = attr.value;
          if (!val) continue;
          Object.keys(rename).forEach(function (orig) {
            var fresh = rename[orig];
            if (val.indexOf("url(#" + orig + ")") !== -1) {
              val = val.split("url(#" + orig + ")").join("url(#" + fresh + ")");
            }
            if (val === "#" + orig) val = "#" + fresh;
          });
          if (val !== attr.value) attr.value = val;
        }
      });
    });
  }

  try {
    var mod = await import("https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs");
    var mermaid = mod.default;

    async function renderAll(forceLight) {
      var dark = forceLight ? false : isDarkMode();
      mermaid.initialize({
        startOnLoad: false,
        securityLevel: "antiscript",
        theme: "base",
        themeVariables: themeVars(dark),
        flowchart: {
          htmlLabels: true,
          useMaxWidth: false,
          curve: "basis",
          nodeSpacing: 68,
          rankSpacing: 90,
          padding: 12,
          subGraphTitleMargin: { top: 20, bottom: 30 }
        },
        sequence: {
          useMaxWidth: false,
          mirrorActors: false,
          actorMargin: 76,
          width: 268,
          height: 62,
          boxMargin: 18,
          messageMargin: 48,
          noteMargin: 14
        },
        state: {
          useMaxWidth: false,
          dividerMargin: 16,
          sizeUnit: 6,
          padding: 16
        }
      });
      blocks.forEach(function (el) {
        el.removeAttribute("data-processed");
        var src = el.dataset.mermaidSrc || "";
        if (dark) {
          src = src
            .replace(/classDef ingress[^\n]*/g, "classDef ingress fill:#182233,stroke:#669DF6,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef control[^\n]*/g, "classDef control fill:#261E15,stroke:#F6AD55,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef security[^\n]*/g, "classDef security fill:#14261D,stroke:#5BB974,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef ai[^\n]*/g, "classDef ai fill:#221931,stroke:#C58AF9,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef storage[^\n]*/g, "classDef storage fill:#1E232B,stroke:#94A3B8,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef alert[^\n]*/g, "classDef alert fill:#32181A,stroke:#F87171,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef decision[^\n]*/g, "classDef decision fill:#2B2012,stroke:#F6AD55,stroke-width:2px,color:#F8FAFC")
            .replace(/classDef stIngress[^\n]*/g, "classDef stIngress fill:#182233,stroke:#669DF6,color:#F8FAFC")
            .replace(/classDef stControl[^\n]*/g, "classDef stControl fill:#261E15,stroke:#F6AD55,color:#F8FAFC")
            .replace(/classDef stSecurity[^\n]*/g, "classDef stSecurity fill:#14261D,stroke:#5BB974,color:#F8FAFC")
            .replace(/classDef stAi[^\n]*/g, "classDef stAi fill:#221931,stroke:#C58AF9,color:#F8FAFC")
            .replace(/classDef stStorage[^\n]*/g, "classDef stStorage fill:#1E232B,stroke:#94A3B8,color:#F8FAFC")
            .replace(/classDef stAlert[^\n]*/g, "classDef stAlert fill:#32181A,stroke:#F87171,color:#F8FAFC");
        }
        el.textContent = src;
      });
      await mermaid.run({ querySelector: "pre.mermaid" });
      injectIcons();
      fitCardsAndClusters();
      polishSequence();
      sizeSvgs();
      dedupeSvgIds();
      document.documentElement.dataset.mermaidReady = "true";
    }

    await renderAll(false);
    window.addEventListener("beforeprint", function () { renderAll(true).catch(function () {}); });
    var obs = new MutationObserver(function (mutations) {
      for (var i = 0; i < mutations.length; i++) {
        if (mutations[i].attributeName === "data-theme") {
          renderAll(false).catch(function () {});
          break;
        }
      }
    });
    obs.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    if (window.matchMedia) {
      var mq = window.matchMedia("(prefers-color-scheme: dark)");
      if (mq.addEventListener) mq.addEventListener("change", function () { renderAll(false).catch(function () {}); });
    }
  } catch (err) {
    console.warn("mermaid load failed", err);
  }
})();

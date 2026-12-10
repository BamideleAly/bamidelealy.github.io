/*!
 * SPDX-FileCopyrightText: 2026 Bamidele Aly
 * SPDX-License-Identifier: MIT
 *
 * Atlas behaviour + Bamidele Aly editorial enhancements:
 * - mobile navigation disclosure & language menu dismissal
 * - 3-state theme cycle (system / light / dark)
 * - print <details> auto-expansion for A4 / PDF/A-4f export
 * - progressive Formspree intake form + obfuscated email reveal
 * - privacy-preserving first-party analytics beacon (zero cookies/PII)
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', fn, { once: true });
    } else {
      fn();
    }
  }

  ready(function () {
    var root = document.documentElement;
    var hLang = (root.getAttribute('lang') || 'en').slice(0, 2).toLowerCase();

    /* SSG search-slot replacement when button is emitted separately. */
    var searchSlot = document.querySelector('[data-ssg-search]');
    var searchButton = document.getElementById('ssg-search-btn');
    if (searchSlot && searchButton) {
      searchSlot.replaceWith(searchButton);
    }

    /* ---------------- navigation disclosure ---------------- */
    var navToggle = document.getElementById('navToggle');
    var navMenu = document.getElementById('navMenu');

    if (navToggle && navMenu) {
      var setNav = function (open) {
        navToggle.setAttribute('aria-expanded', String(open));
        navMenu.setAttribute('data-open', String(open));
      };

      setNav(false);

      navToggle.addEventListener('click', function () {
        setNav(navToggle.getAttribute('aria-expanded') !== 'true');
      });

      navMenu.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') {
          setNav(false);
          navToggle.focus();
        }
      });

      document.addEventListener('click', function (event) {
        if (
          navToggle.getAttribute('aria-expanded') === 'true' &&
          !navMenu.contains(event.target) &&
          !navToggle.contains(event.target)
        ) {
          setNav(false);
        }
      });

      var wide = window.matchMedia('(min-width: 48rem)');
      var syncWidth = function (mq) {
        if (mq.matches) {
          setNav(false);
        }
      };
      if (typeof wide.addEventListener === 'function') {
        wide.addEventListener('change', syncWidth);
      }
    }

    /* ---------------- language <details> dismissal ---------------- */
    document.querySelectorAll('details.ap-lang').forEach(function (langDetails) {
      document.addEventListener('click', function (event) {
        if (langDetails.open && !langDetails.contains(event.target)) {
          langDetails.open = false;
        }
      });
      langDetails.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && langDetails.open) {
          langDetails.open = false;
          var summary = langDetails.querySelector('summary');
          if (summary) summary.focus();
        }
      });
    });

    /* ---------------- theme mode (system / light / dark) ---------------- */
    var mode = document.getElementById('mode-toggle');
    var modeState = document.getElementById('mode-state');

    if (mode && modeState) {
      var prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
      var order = ['system', 'light', 'dark'];
      var labels = {
        system: modeState.getAttribute('data-label-system') || modeState.textContent.trim() || 'System',
        light: mode.getAttribute('data-label-light') || 'Light',
        dark: mode.getAttribute('data-label-dark') || 'Dark'
      };

      var current = function () {
        var set = root.getAttribute('data-theme');
        return set === 'light' || set === 'dark' ? set : 'system';
      };

      var apply = function (next) {
        if (next === 'system') {
          root.removeAttribute('data-theme');
          try {
            localStorage.removeItem('theme');
          } catch (e) {
            /* Storage unavailable. */
          }
        } else {
          root.setAttribute('data-theme', next);
          try {
            localStorage.setItem('theme', next);
          } catch (e) {
            /* Storage unavailable. */
          }
        }
        modeState.textContent = labels[next];
      };

      modeState.textContent = labels[current()];

      mode.addEventListener('click', function () {
        apply(order[(order.indexOf(current()) + 1) % order.length]);
      });

      if (typeof prefersDark.addEventListener === 'function') {
        prefersDark.addEventListener('change', function () {
          if (!root.hasAttribute('data-theme')) {
            modeState.textContent = labels.system;
          }
        });
      }
    }

    /* ---------------- print <details> expansion ---------------- */
    var printOpenedDetails = [];
    var openDetailsForPrint = function () {
      printOpenedDetails = [];
      document.querySelectorAll('details:not(.ap-lang)').forEach(function (details) {
        if (!details.open) {
          printOpenedDetails.push(details);
          details.open = true;
          details.setAttribute('data-print-opened', 'true');
        }
      });
    };
    var restoreDetailsAfterPrint = function () {
      printOpenedDetails.forEach(function (details) {
        details.open = false;
        details.removeAttribute('data-print-opened');
      });
      printOpenedDetails = [];
    };
    if ('onbeforeprint' in window) {
      window.addEventListener('beforeprint', openDetailsForPrint);
      window.addEventListener('afterprint', restoreDetailsAfterPrint);
    }
    if (window.matchMedia) {
      var printMedia = window.matchMedia('print');
      if (typeof printMedia.addEventListener === 'function') {
        printMedia.addEventListener('change', function (event) {
          if (event.matches) openDetailsForPrint();
          else restoreDetailsAfterPrint();
        });
      }
    }

    /* ---------------- privacy-preserving analytics ---------------- */
    var canonicalUrl = function () {
      var canonical = document.querySelector('link[rel="canonical"]');
      return canonical ? canonical.getAttribute('href') : window.location.href;
    };

    var trackEvent = function (name, data) {
      var payload = {
        event: name,
        path: window.location.pathname,
        title: document.title,
        ts: new Date().toISOString()
      };
      Object.keys(data || {}).forEach(function (key) {
        payload[key] = data[key];
      });
      window.dispatchEvent(new CustomEvent('ba:analytics', { detail: payload }));
      var endpoint = window.BA_ANALYTICS_ENDPOINT || 'https://analytics.bamidelealy.com/';
      if (endpoint && navigator.sendBeacon) {
        try {
          navigator.sendBeacon(endpoint, JSON.stringify(payload));
        } catch (e) {
          /* Ignore beacon blockage cleanly. */
        }
      }
    };

    document.querySelectorAll('.btn-pdf-download').forEach(function (btn) {
      btn.addEventListener('click', function () {
        trackEvent('article_pdf_download', { url: canonicalUrl(), pdf: btn.getAttribute('href') || '' });
      });
    });

    document.querySelectorAll('details:not(.ap-lang)').forEach(function (details) {
      details.addEventListener('toggle', function () {
        var summary = details.querySelector('summary') || details;
        trackEvent(details.open ? 'faq_open' : 'faq_close', {
          label: summary.textContent.trim().replace(/\s+/g, ' ')
        });
      });
    });

    var scrollMilestones = [25, 50, 75, 90, 100];
    var sentMilestones = {};
    window.addEventListener('scroll', function () {
      var total = Math.max(root.scrollHeight, document.body.scrollHeight) - window.innerHeight;
      if (total <= 0) return;
      var depth = Math.min(100, Math.round((window.scrollY / total) * 100));
      scrollMilestones.forEach(function (m) {
        if (depth >= m && !sentMilestones[m]) {
          sentMilestones[m] = true;
          trackEvent('article_scroll_depth', { depth: m });
        }
      });
    }, { passive: true });

    window.addEventListener('beforeprint', function () {
      trackEvent('article_print_start', { url: canonicalUrl() });
    });

    /* ---------------- contact intake & email reveal ---------------- */
    var decodeAddr = function (encoded) {
      if (!encoded) return '';
      try {
        return atob(encoded);
      } catch (e) {
        return '';
      }
    };

    var revealBtn = document.getElementById('revealEmail');
    var revealOut = document.getElementById('revealEmailOut');
    if (revealBtn && revealOut) {
      revealBtn.addEventListener('click', function () {
        var formEl = document.getElementById('intakeForm');
        var addr = formEl ? decodeAddr(formEl.getAttribute('data-mailto')) : '';
        if (!addr) return;
        var link = document.createElement('a');
        link.href = 'mailto:' + addr;
        link.textContent = addr;
        revealOut.replaceChildren(link);
        revealOut.hidden = false;
        revealBtn.hidden = true;
      });
    }

    var form = document.getElementById('intakeForm');
    if (form) {
      var fT = hLang === 'fr' ? {
        missing: 'Veuillez compléter les champs requis (Nom, E-mail, Objet, Message).',
        sending: 'Envoi du message…',
        sent: 'Message envoyé. Redirection…',
        fail: 'Échec de l’envoi. Veuillez réessayer ou me contacter sur LinkedIn.'
      } : hLang === 'de' ? {
        missing: 'Bitte füllen Sie die Pflichtfelder aus (Name, E-Mail, Anliegen, Nachricht).',
        sending: 'Nachricht wird gesendet…',
        sent: 'Nachricht gesendet. Weiterleitung…',
        fail: 'Senden fehlgeschlagen. Bitte erneut versuchen oder auf LinkedIn schreiben.'
      } : {
        missing: 'Please complete the required fields (Name, Email, Purpose, Message).',
        sending: 'Sending message…',
        sent: 'Message sent. Redirecting…',
        fail: 'Send failed. Please try again or connect on LinkedIn.'
      };

      var status = document.getElementById('intakeStatus');
      var setStatus = function (msg, state) {
        if (!status) return;
        status.textContent = msg;
        if (state) status.setAttribute('data-state', state);
        else status.removeAttribute('data-state');
      };

      form.addEventListener('submit', function (event) {
        event.preventDefault();
        form.querySelectorAll('[aria-invalid="true"]').forEach(function (el) {
          el.removeAttribute('aria-invalid');
        });

        var data = new FormData(form);
        var name = String(data.get('name') || '').trim();
        var org = String(data.get('organisation') || '').trim();
        var email = String(data.get('email') || '').trim();
        var purpose = String(data.get('purpose') || '').trim();
        var timeline = String(data.get('timeline') || '').trim();
        var message = String(data.get('message') || '').trim();

        var missing = [];
        if (!name) missing.push('intake-name');
        if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) missing.push('intake-email');
        if (!purpose) missing.push('intake-purpose');
        if (!message) missing.push('intake-message');
        if (missing.length) {
          setStatus(fT.missing, 'error');
          missing.forEach(function (id) {
            var el = document.getElementById(id);
            if (el) el.setAttribute('aria-invalid', 'true');
          });
          var first = document.getElementById(missing[0]);
          if (first) first.focus();
          return;
        }

        var endpoint = form.getAttribute('action') || '';
        var redirect = form.getAttribute('data-redirect') || '';
        var submitBtn = form.querySelector('button[type="submit"]');
        var payload = new FormData();
        payload.set('name', name);
        if (org) payload.set('organisation', org);
        payload.set('email', email);
        payload.set('purpose', purpose);
        if (timeline) payload.set('timeline', timeline);
        payload.set('message', message);
        payload.set('_subject', '[' + purpose + '] ' + name + (org ? ' - ' + org : ''));
        payload.set('_replyto', email);

        setStatus(fT.sending, 'pending');
        if (submitBtn) submitBtn.disabled = true;

        fetch(endpoint, {
          method: 'POST',
          body: payload,
          headers: { Accept: 'application/json' }
        }).then(function (response) {
          if (response.ok) {
            setStatus(fT.sent, 'success');
            form.reset();
            if (redirect) window.location.assign(redirect);
          } else {
            setStatus(fT.fail, 'error');
          }
        }).catch(function () {
          setStatus(fT.fail, 'error');
        }).finally(function () {
          if (submitBtn) submitBtn.disabled = false;
        });
      });
    }
  });
})();

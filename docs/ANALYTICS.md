<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Privacy-Preserving Analytics

The browser runtime emits first-party events only. No third-party analytics script is loaded.

## Events

Events are dispatched to:

- `window` as `ba:analytics` custom events;
- `window.dataLayer` for tag-manager compatibility;
- `navigator.sendBeacon(window.BA_ANALYTICS_ENDPOINT, payload)` when an endpoint is configured.

Tracked events cover PDF downloads, print starts, share clicks, copy-link clicks, FAQ toggles, article TOC clicks, search-result clicks, and scroll-depth milestones.

## Backend

`workers/analytics-worker.js` is a minimal Cloudflare Worker that accepts only aggregate event counters. It stores counts by day, event, and path in KV. It does not store IP addresses, user agents, cookies, referrers, or stable identifiers.

Team Bamidele Account deployment outline:

```bash
cd workers
npx --yes wrangler@4.168.0 kv namespace create bamidelealy_analytics \
  --config analytics-wrangler.jsonc \
  --binding ANALYTICS_KV \
  --update-config

./deploy-analytics.sh
```

Production endpoint:

```text
https://analytics.bamidelealy.com/
```

The repository does not use a `workers.dev` endpoint for analytics. The runtime sends events to `https://analytics.bamidelealy.com/`, overridable via `window.BA_ANALYTICS_ENDPOINT` in staged environments.

Deployment target in Team Bamidele Account:

- Account ID: `85025fbd5f99d3e8b5a876155f6d35e7`
- Worker: `bamidelealy-analytics`
- KV namespace ID: `7f2da22c4c6d48949cf7a429a2980888`

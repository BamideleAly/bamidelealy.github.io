// SPDX-FileCopyrightText: 2026 Bamidele Aly
// SPDX-License-Identifier: MIT
// Runs only on direct /404 routes (assets.run_worker_first in wrangler.jsonc)
// so English, French, and German 404 pages return HTTP 404 instead of a soft 200.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let target = "/404";
    if (url.pathname.startsWith("/fr/")) {
      target = "/fr/404";
    } else if (url.pathname.startsWith("/de/")) {
      target = "/de/404";
    }
    const page = await env.ASSETS.fetch(new URL(target, request.url));
    return new Response(page.body, { status: 404, headers: page.headers });
  },
};

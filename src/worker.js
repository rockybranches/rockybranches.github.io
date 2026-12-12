// Serves the Hugo site from static assets, and sends www.rockybranches.com
// to the same page on rockybranches.com with a permanent redirect, so search
// engines see one copy of the site.
//
// Only the www host is redirected. Preview and workers.dev hosts are served
// as they are, so pull request previews keep working.

const CANONICAL_HOST = "rockybranches.com";
const REDIRECT_HOSTS = new Set(["www.rockybranches.com"]);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (REDIRECT_HOSTS.has(url.hostname)) {
      url.hostname = CANONICAL_HOST;
      url.protocol = "https:";
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};

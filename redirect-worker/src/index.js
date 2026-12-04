// Tiny Worker that only does one thing: send www.<domain> to <domain> with a single permanent redirect,
// keeping the path and query string. The main site Worker (src/worker.js) serves pages straight from static assets
// without running code, so it cannot redirect the www host for every page; this Worker owns the www host instead.
export default {
  async fetch(request) {
    const url = new URL(request.url);
    url.protocol = 'https:';
    url.port = '';
    if (url.hostname.startsWith('www.')) url.hostname = url.hostname.slice(4);
    // 301 for normal page loads; 308 keeps the method and body for anything else
    const status = request.method === 'GET' || request.method === 'HEAD' ? 301 : 308;
    return new Response(null, {
      status,
      headers: { Location: url.toString(), 'Cache-Control': 'public, max-age=86400' },
    });
  },
};

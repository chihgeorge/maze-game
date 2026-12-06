// Keeps the page and its data usable underground with no signal.
// The network is tried first for 3 seconds so a fresh copy wins when there is one; otherwise the saved copy is used.
const CACHE = 'umeda-v3', FILES = ['./', 'index.html', 'data/umeda-underground.json', 'data/umeda-zones.json', 'data/umeda-zone-anchors.json', 'data/umeda-buildings.json', 'data/umeda-outlines.json'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
// Older caches go: a saved copy from an earlier version must never answer for this one.
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  const saved = () => caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true }));
  const fresh = fetch(e.request).then(r => {
    // One copy per file, saved without the query: a visit with ?fps or ?dpr must not leave an old page behind.
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request.url.split('?')[0], copy)); }
    return r;
  });
  const slow = new Promise(done => setTimeout(done, 3000)).then(saved);
  e.respondWith(Promise.race([fresh, slow.then(r => r ?? fresh)]).catch(() => saved().then(r => r ?? Response.error())));
});

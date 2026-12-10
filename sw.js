// Keeps the page and its data usable underground with no signal or a weak one.
// The page and every data file are saved together at install and always answered from that saved set, with no wait on the network.
// tools/deploy.sh writes a hash of these files over 'unstamped' in the deployed copy, so each deploy is a new cache and a new set.
const VERSION = 'unstamped', CACHE = 'umeda-' + VERSION, FILES = ['./', 'index.html', 'data/umeda-underground.json', 'data/umeda-zones.json', 'data/umeda-zone-anchors.json', 'data/umeda-buildings.json', 'data/umeda-outlines.json'];
// cache: 'reload' skips the browser's HTTP cache, so no file of the set comes from an earlier deploy.
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
// Older sets go as a whole. An open page keeps what it already loaded; the next open gets the new set.
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('umeda-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  // Other hosts, POSTs, and an unstamped local copy (so a page edited on localhost is not hidden) go to the network.
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin || VERSION === 'unstamped') return;
  // ignoreSearch: ?fps or ?dpr opens the same saved page. A file outside the set (api/answers) goes to the network.
  e.respondWith(caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r ?? fetch(e.request)));
});

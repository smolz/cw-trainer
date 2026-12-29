// Keeps the whole app on the device. Opens from the saved copy, then refreshes that copy when there is a network.
const CACHE = 'cw-trainer-v2';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'band-noise.m4a'];

self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('cw-trainer-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || /\/(sync|pair)$/.test(u.pathname)) return;
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(e.request, {ignoreSearch: true}) || (e.request.mode === 'navigate' ? await c.match('index.html') : null);
    const net = fetch(e.request).then(async r => {
      if (!r.ok) return r; const page = u.pathname.endsWith('/') || u.pathname.endsWith('/index.html');
      const saved = page ? Promise.all([c.put('./', r.clone()), c.put('index.html', r.clone())]) : c.put(e.request, r.clone());
      if (page && hit) { await saved; for (const w of await self.clients.matchAll({type: 'window'})) w.postMessage('fresh'); }      // the app checks whether it is a new version
      return r;
    });
    if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
    return net;
  }));
});

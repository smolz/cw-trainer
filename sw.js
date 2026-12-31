// Keeps the whole app on the device. Opens from the saved copy, then refreshes that copy when there is a network.
const CACHE = 'cw-trainer-v2', OLD = ['cw-trainer-v1'];      // only names this app has used: another copy on the same site may have its own
const REST = ['manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'band-noise.m4a', 'band-20m.m4a', 'qr-reader.js'], ROOT = new URL('./', location.href).pathname;
// Always asks the server whether a file changed. Without this, a host such as GitHub Pages can answer with a copy up to 10 minutes old.
const get = f => fetch(f, {cache: 'no-cache'});
// A page that came through a redirect cannot be used to open the app later, so it is saved as an ordinary one
const plain = r => r.redirected ? new Response(r.body, {status: r.status, statusText: r.statusText, headers: r.headers}) : r;
const savePage = (c, r) => Promise.all([c.put('./', r.clone()), c.put('index.html', r.clone())]);
// Voices and recordings are large and only change with a new version, so a saved one is used without asking the server
const LASTING = /\/(voice|band)-[\w-]+\.(bin|m4a)$/;
const renewVoices = async c => { for (const q of await c.keys()) { const f = new URL(q.url).pathname; if (f.startsWith(ROOT) && /^voice-[\w-]+\.bin$/.test(f.slice(ROOT.length))) await get(q.url).then(r => r.ok && c.put(q, plain(r))).catch(() => {}); } };
const saveRest = c => Promise.all(REST.map(f => get(f).then(r => { if (!r.ok) throw new Error(f); return c.put(f, plain(r)); })));

self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(async c => {
  const r = await get('./'); if (!r.ok) throw new Error('page'); await Promise.all([saveRest(c), renewVoices(c)]); await savePage(c, plain(r)); return self.skipWaiting();
})));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => OLD.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || /\/(sync|pair)$/.test(u.pathname)) return;
  const page = u.pathname === ROOT || u.pathname === ROOT + 'index.html';
  if (e.request.mode === 'navigate' && !page) return;      // another page below this folder, such as a second copy of the app
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(page ? './' : e.request, {ignoreSearch: true}), old = page && hit ? hit.clone().text() : null;
    if (hit && LASTING.test(u.pathname)) return hit;
    const net = get(page ? './' : e.request).then(async got => {
      if (!got.ok) return got; if (!page) { await c.put(e.request, plain(got.clone())); return got; }
      const r = plain(got), same = old && await old === await r.clone().text();
      if (!same) {
        if (old) await Promise.all([saveRest(c).catch(() => {}), renewVoices(c)]);      // a new version may bring new icons or recordings
        await savePage(c, r);
      }
      if (hit) for (const w of await self.clients.matchAll({type: 'window'})) w.postMessage('fresh');      // the app checks whether it is a new version
      return r;
    });
    if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
    return net;
  }));
});

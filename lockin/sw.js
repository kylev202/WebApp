// Offline shell: app files cache-first (bump VERSION on every release),
// Claude's feed and notes network-first so they're always fresh when online.
const VERSION = 'lockin-v4';
const SHELL = [
  './', 'index.html', 'manifest.webmanifest', 'css/app.css', 'fonts/bricolage.woff2', 'icons/icon.svg', 'icons/icon-192.png',
  'js/app.js', 'js/util.js', 'js/store.js', 'js/model.js', 'js/planner.js', 'js/juice.js', 'js/ui.js', 'js/crypto.js', 'js/sync.js',
  'js/rewards.js', 'js/island.js', 'js/forms.js', 'js/md.js', 'js/demo.js',
  'js/views/common.js', 'js/views/today.js', 'js/views/hello.js', 'js/views/plan.js', 'js/views/due.js', 'js/views/units.js',
  'js/views/grades.js', 'js/views/notes.js', 'js/views/rewards.js', 'js/views/settings.js',
];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('lockin-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (/\/(data|notes)\//.test(url.pathname)) {
    e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); return r; }).catch(() => caches.match(e.request, { ignoreSearch: true })));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r; })));
});

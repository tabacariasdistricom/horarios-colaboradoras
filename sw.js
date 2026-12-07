// Rede primeiro (para apanhar horarios novos), cache como reserva offline.
// So os ficheiros da propria app: os pedidos ao GitHub (api.github.com) nunca passam pela cache.
// A versao sobe sozinha a cada publicacao do Terminal de Dados (Apps > App de horarios).
const C = 'horarios-v3';
const FILES = ['./', 'index.html', 'data.js', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(C).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x)))).then(() => clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request, {cache: 'no-cache'}).then(r => { const cp = r.clone(); caches.open(C).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request, {ignoreSearch: true})));
});

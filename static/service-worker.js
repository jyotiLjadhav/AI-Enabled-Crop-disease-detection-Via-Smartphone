const CACHE_NAME = 'plant-disease-cache-v17';

// App shell files (available offline)
const PRECACHE_URLS = [
  '/',
  '/history',
  '/static/offline.html',
  '/static/manifest.json',
  '/static/icons/icon-192.png',
  '/static/icons/icon-512.png',
  '/static/css/bootstrap.min.css',
  '/static/css/test.css',
  '/static/css/botanical-theme.css',
  '/static/css/app-polish.css',
  '/static/css/cursor-effects.css',
  '/static/css/home-hero.css',
  '/static/js/jquery.min.js',
  '/static/js/bootstrap.min.js',
  '/static/js/chart.umd.min.js',
  '/static/js/home-hero-3d.js',
  '/static/js/cursor-effects.js',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(PRECACHE_URLS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

// Network-first for navigations; cache-first for static assets.
self.addEventListener('fetch', (event) => {
  const req = event.request;
  const url = new URL(req.url);

  // Only handle same-origin requests
  if (url.origin !== self.location.origin) return;

  // Leave form submissions and API mutations to the network.
  if (req.method !== 'GET') return;

  const isNavigation = req.mode === 'navigate' || (req.method === 'GET' && req.headers.get('accept')?.includes('text/html'));

  if (isNavigation) {
    event.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match(req).then((cached) => cached || caches.match('/static/offline.html')))
    );
    return;
  }

  // Cache-first for static files
  event.respondWith(
    caches.match(req).then((cached) => {
      if (cached) return cached;
      return fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => cached);
    })
  );
});

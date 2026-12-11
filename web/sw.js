const prefix = 'kimita-notes:' + self.registration.scope + ':';
const version = prefix + '0.1.0';
const assets = [
  './index.html', './style.css', './app.js', './manifest.webmanifest',
  './icon-192.png', './icon-512.png'
].map(path => new URL(path, self.registration.scope).href);

self.addEventListener('install', event => {
  event.waitUntil(caches.open(version).then(cache => cache.addAll(assets)));
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(key => key.startsWith(prefix) && key !== version)
      .map(key => caches.delete(key))
  )));
});

self.addEventListener('fetch', event => {
  const { method, url } = event.request;
  const target = url === self.registration.scope ? assets[0] : url;
  if (method !== 'GET' || !assets.includes(target)) return;
  event.respondWith(caches.match(target, { cacheName: version })
    .then(hit => hit || fetch(event.request)));
});

/* Offline support for QR Generator.

   The whole site is static and everything is made in the browser, so once a
   page has been visited it can be opened again with no network at all. That is
   what makes the "Works offline" claim true instead of decorative.

   Strategy:
     * pages     - network first, so a deploy is picked up straight away, with
                   the cached copy as the fallback when the network fails
     * assets    - cache first, because CSS and JS filenames carry a content
                   hash and can never change under the same URL
   Only same-origin GET requests are touched; nothing else is intercepted. */

var CACHE = 'qrgen-v1';
var PAGES = CACHE + '-pages';

self.addEventListener('install', function () {
  self.skipWaiting();
});

self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (key) {
        return (key === CACHE || key === PAGES) ? null : caches.delete(key);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

function isAsset(url) {
  return /\/(?:js|css|img|images)\//.test(url.pathname) ||
    /\.(?:js|css|png|jpg|jpeg|svg|webp|gif|ico|woff2?)$/i.test(url.pathname);
}

function put(cacheName, request, response) {
  if (!response || response.status !== 200 || response.type === 'opaque') { return response; }
  var copy = response.clone();
  caches.open(cacheName).then(function (cache) { cache.put(request, copy); });
  return response;
}

self.addEventListener('fetch', function (event) {
  var request = event.request;
  if (request.method !== 'GET') { return; }

  var url = new URL(request.url);
  if (url.origin !== self.location.origin) { return; }

  if (request.mode === 'navigate') {
    event.respondWith(
      fetch(request).then(function (response) {
        return put(PAGES, request, response);
      }).catch(function () {
        return caches.match(request).then(function (hit) {
          return hit || caches.match('/') || caches.match('/index.html');
        });
      })
    );
    return;
  }

  if (isAsset(url)) {
    event.respondWith(
      caches.match(request).then(function (hit) {
        if (hit) { return hit; }
        return fetch(request).then(function (response) {
          return put(CACHE, request, response);
        });
      })
    );
  }
});

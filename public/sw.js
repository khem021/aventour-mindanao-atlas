/* AvenTour service worker.
 *
 * Its only job is to make a saved Offline Field Packet actually work. The
 * prototype's packets were a variable that a reload erased; here the page and
 * its JSON are in Cache Storage, and this worker serves them when the network
 * is gone.
 *
 * Deliberately conservative:
 *   - the app shell (CSS, JS) is cached on install so a cached page still has
 *     its stylesheet out in the field;
 *   - destination pages and their JSON are served cache-first, because that is
 *     what "I saved this before I left" has to mean;
 *   - everything else is network-first and falls back to the cache. The atlas
 *     is a live database and a stale home page would be worse than no page.
 */
var SHELL = 'aventour-shell-v2';
var PACKETS = 'aventour-packets-v2';

var SCOPE = new URL(self.registration.scope).pathname;

var SHELL_FILES = [
    SCOPE + 'assets/aventour.css',
    SCOPE + 'assets/aventour.js'
];

self.addEventListener('install', function (event) {
    event.waitUntil(
        caches.open(SHELL).then(function (cache) {
            // addAll is all-or-nothing; a single 404 would leave no shell at
            // all, so each file is added on its own best effort.
            return Promise.all(SHELL_FILES.map(function (file) {
                return cache.add(file).catch(function () {});
            }));
        }).then(function () { return self.skipWaiting(); })
    );
});

self.addEventListener('activate', function (event) {
    event.waitUntil(
        caches.keys().then(function (keys) {
            return Promise.all(keys.map(function (key) {
                if (key !== SHELL && key !== PACKETS) {
                    return caches.delete(key);
                }
            }));
        }).then(function () { return self.clients.claim(); })
    );
});

function isPacketRequest(url) {
    return url.pathname.indexOf(SCOPE + 'destinations/') === 0
        || url.pathname.indexOf(SCOPE + 'api/destinations/') === 0
        // A saved destination's photograph. Without this the packet opens in
        // the field with a broken image where the hero should be.
        || url.pathname.indexOf(SCOPE + 'assets/destinations/') === 0;
}

self.addEventListener('fetch', function (event) {
    var req = event.request;
    if (req.method !== 'GET') { return; }

    var url = new URL(req.url);
    if (url.origin !== self.location.origin) { return; }

    // A saved packet: cache first. This is the whole point of the worker.
    //
    // Matched exactly, query string included. /destinations/{slug} and
    // /destinations/{slug}?fragment=1 are a full page and a drawer body; with
    // ignoreSearch the fragment request would be answered with the whole
    // document and the slide-over would render a page inside itself.
    if (isPacketRequest(url)) {
        event.respondWith(
            caches.match(req).then(function (hit) {
                if (hit) { return hit; }
                return fetch(req).catch(function () {
                    return caches.match(req, { ignoreSearch: true });
                });
            })
        );
        return;
    }

    // Everything else: network first, cache as the fallback.
    event.respondWith(
        fetch(req).then(function (res) {
            if (res.ok && SHELL_FILES.indexOf(url.pathname) !== -1) {
                var copy = res.clone();
                caches.open(SHELL).then(function (c) { c.put(req, copy); });
            }
            return res;
        }).catch(function () {
            return caches.match(req, { ignoreSearch: true });
        })
    );
});

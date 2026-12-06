/* ===========================================================================
   AvenTour — explorer, map, drawer and offline field packets.

   Two things work differently from the prototype, both deliberately:

   1. Pins are projected from each destination's real latitude and longitude
      with the same formula the region outlines were authored in, so a pin sits
      in the right province because the coordinates are right. Nothing is
      hand-placed and nothing needs re-placing when a destination is added.

   2. Offline Field Packets are real. The prototype kept saved ids in a
      variable that a reload erased. Here the ids live in localStorage and the
      packet JSON is pushed into a Cache Storage bucket, so a saved
      destination genuinely opens with the radio off.
   =========================================================================== */
(function () {
    'use strict';

    // --- the projection. Must match database/seeder/projection.py and the
    //     viewBox in partials/map.php. One formula, three places that use it.
    var LON0 = 119.2, LAT0 = 10.5, SCALE = 130;
    function px(lon, lat) {
        return { x: (lon - LON0) * SCALE, y: (LAT0 - lat) * SCALE };
    }

    var BASE = (window.AVENTOUR_BASE || '/').replace(/\/+$/, '') + '/';
    function url(path) { return BASE + String(path).replace(/^\/+/, ''); }

    var PACKET_KEY = 'aventour.packets.v1';
    var CACHE_NAME = 'aventour-packets-v2';

    var state = {
        tier: 'all',
        region: 'all',
        province: 'all',
        category: 'all',
        search: '',
        circuitVisible: false,
        packets: {},          // slug -> name
        pins: [],
        openSlug: null
    };

    /* --------------------------------------------------------------- toast */

    function toast(message, icon) {
        var box = document.getElementById('toast-container');
        if (!box) { return; }
        var el = document.createElement('div');
        el.className = 'bg-forest text-white px-4 py-3 rounded-xl shadow-lg border border-white/10 ' +
            'text-xs sm:text-sm font-medium flex items-start gap-2.5 max-w-sm ' +
            'transform transition-all duration-300 translate-y-2 opacity-0 pointer-events-auto';
        var i = document.createElement('i');
        i.setAttribute('data-lucide', icon || 'check-circle-2');
        i.className = 'w-4 h-4 text-terracotta-light shrink-0 mt-0.5';
        var span = document.createElement('span');
        span.textContent = message;          // textContent, never innerHTML
        el.appendChild(i);
        el.appendChild(span);
        box.appendChild(el);
        if (window.lucide) { lucide.createIcons(); }

        requestAnimationFrame(function () {
            el.classList.remove('translate-y-2', 'opacity-0');
        });
        setTimeout(function () {
            el.classList.add('opacity-0', 'translate-y-2');
            setTimeout(function () { el.remove(); }, 300);
        }, 3600);
    }

    /* ------------------------------------------------------ offline packets */

    function loadPackets() {
        try {
            var raw = window.localStorage.getItem(PACKET_KEY);
            state.packets = raw ? JSON.parse(raw) : {};
        } catch (e) {
            state.packets = {};     // private browsing, quota, corrupt value
        }
    }

    function persistPackets() {
        try {
            window.localStorage.setItem(PACKET_KEY, JSON.stringify(state.packets));
        } catch (e) {
            toast('This browser will not let the atlas store packets locally.', 'alert-triangle');
        }
    }

    /**
     * Pull the destination's JSON and its own page into Cache Storage. This is
     * what makes a packet survive a signal drop: with the page and its data
     * cached, /destinations/{slug} opens offline.
     */
    function cachePacket(slug) {
        if (!('caches' in window)) { return Promise.resolve(false); }
        return caches.open(CACHE_NAME).then(function (cache) {
            // Three entries, because the drawer and the standalone page are
            // different requests: the JSON, the full page, and the drawer
            // fragment the explorer actually fetches. Caching only the first
            // two leaves the slide-over blank out in the field, which is the
            // one place it has to work.
            var files = [
                url('api/destinations/' + slug),
                url('destinations/' + slug),
                url('destinations/' + slug) + '?fragment=1'
            ];
            return cache.addAll(files).then(function () {
                // The photograph, where the destination has one. Added
                // separately and best-effort: addAll is all-or-nothing, and a
                // missing image must not cost somebody their whole packet.
                return fetch(url('api/destinations/' + slug))
                    .then(function (r) { return r.json(); })
                    .then(function (d) {
                        if (d && d.photo && d.photo.url) {
                            return cache.add(d.photo.url).catch(function () {});
                        }
                    })
                    .catch(function () {});
            }).then(function () { return true; });
        }).catch(function () { return false; });
    }

    function uncachePacket(slug) {
        if (!('caches' in window)) { return Promise.resolve(); }
        return caches.open(CACHE_NAME).then(function (cache) {
            return Promise.all([
                cache.delete(url('api/destinations/' + slug)),
                cache.delete(url('destinations/' + slug)),
                cache.delete(url('destinations/' + slug) + '?fragment=1'),
                cache.delete(url('assets/destinations/' + slug + '.jpg'))
            ]);
        }).catch(function () {});
    }

    function isSaved(slug) {
        return Object.prototype.hasOwnProperty.call(state.packets, slug);
    }

    function toggleSave(slug, name) {
        if (isSaved(slug)) {
            delete state.packets[slug];
            persistPackets();
            uncachePacket(slug);
            toast('Removed "' + name + '" from your offline packets.', 'bookmark-x');
        } else {
            state.packets[slug] = name;
            persistPackets();
            cachePacket(slug).then(function (ok) {
                toast(ok
                    ? 'Saved "' + name + '". Routes, fares, etiquette and phrases now open with no signal.'
                    : 'Saved "' + name + '" to this browser. Full offline caching is unavailable here.',
                    'bookmark-check');
            });
        }
        syncSaveUI();
        renderPacketList();
    }

    /** The drawer's download button: saves if not saved, never un-saves. */
    function savePacket(slug, name) {
        if (isSaved(slug)) {
            toast('"' + name + '" is already in your offline packets.', 'check-circle-2');
            return;
        }
        toggleSave(slug, name);
    }

    function clearPackets() {
        var slugs = Object.keys(state.packets);
        if (slugs.length === 0) { return; }
        state.packets = {};
        persistPackets();
        slugs.forEach(uncachePacket);
        syncSaveUI();
        renderPacketList();
        toast('Cleared ' + slugs.length + ' offline packet' + (slugs.length === 1 ? '' : 's') + '.', 'trash-2');
    }

    /** Repaints every save control on the page from state. */
    function syncSaveUI() {
        var count = Object.keys(state.packets).length;
        var badge = document.getElementById('saved-count-badge');
        if (badge) { badge.textContent = String(count); }

        document.querySelectorAll('[data-save-btn]').forEach(function (btn) {
            var saved = isSaved(btn.getAttribute('data-save-btn'));
            btn.className = 'w-8 h-8 rounded-full flex items-center justify-center backdrop-blur-md transition ' +
                (saved ? 'bg-terracotta text-white shadow-sm' : 'bg-black/40 text-white hover:bg-black/65');
            btn.title = saved ? 'Saved offline' : 'Save for offline travel';
            btn.innerHTML = '<i data-lucide="' + (saved ? 'bookmark-check' : 'bookmark') + '" class="w-4 h-4"></i>';
        });

        document.querySelectorAll('[data-packet-btn]').forEach(function (btn) {
            var saved = isSaved(btn.getAttribute('data-packet-btn'));
            btn.className = 'inline-flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold shadow-sm transition ' +
                (saved ? 'bg-emerald-800 text-white' : 'bg-forest text-white hover:bg-forest-light');
            btn.innerHTML = saved
                ? '<i data-lucide="check-circle" class="w-4 h-4 text-emerald-300"></i><span>Saved in offline packet</span>'
                : '<i data-lucide="download-cloud" class="w-4 h-4 text-terracotta-light"></i><span>Download Offline Field Packet</span>';
        });

        if (window.lucide) { lucide.createIcons(); }
    }

    function renderPacketList() {
        var list = document.getElementById('offline-list');
        if (!list) { return; }
        var slugs = Object.keys(state.packets);

        var note = document.getElementById('offline-sw-note');
        if (note) {
            note.textContent = ('caches' in window)
                ? 'Packets are stored in this browser. Open a saved destination once while you still have signal and it stays readable without one.'
                : 'This browser cannot cache pages offline, so packets here are a reading list rather than a true offline copy.';
        }

        if (slugs.length === 0) {
            list.innerHTML =
                '<div class="text-center py-12 px-4">' +
                '<i data-lucide="bookmark" class="w-8 h-8 text-stone-300 mx-auto mb-2"></i>' +
                '<p class="text-sm font-medium text-stone-600">No offline packets saved yet</p>' +
                '<p class="text-xs text-stone-400 mt-1">Bookmark any destination to cache its routes, fares, etiquette and phrases for low-signal travel.</p>' +
                '</div>';
            if (window.lucide) { lucide.createIcons(); }
            return;
        }

        list.innerHTML = '';
        slugs.forEach(function (slug) {
            var name = state.packets[slug];
            var row = document.createElement('div');
            row.className = 'bg-white p-3.5 rounded-xl border border-stone-200 flex items-center justify-between gap-3 shadow-sm';

            var link = document.createElement('a');
            link.href = url('destinations/' + slug);
            link.className = 'flex-1 min-w-0';
            var h = document.createElement('h4');
            h.className = 'font-serif font-bold text-forest text-sm truncate';
            h.textContent = name;
            var p = document.createElement('p');
            p.className = 'text-xs text-stone-500';
            p.textContent = 'Cached field packet';
            link.appendChild(h);
            link.appendChild(p);

            var del = document.createElement('button');
            del.type = 'button';
            del.className = 'p-2 text-stone-400 hover:text-rose-600 transition shrink-0';
            del.title = 'Remove';
            del.innerHTML = '<i data-lucide="trash-2" class="w-4 h-4"></i>';
            del.addEventListener('click', function () { toggleSave(slug, name); });

            row.appendChild(link);
            row.appendChild(del);
            list.appendChild(row);
        });
        if (window.lucide) { lucide.createIcons(); }
    }

    function toggleOfflineDrawer() {
        var el = document.getElementById('offline-drawer');
        if (!el) { return; }
        if (el.classList.contains('hidden')) {
            renderPacketList();
            el.classList.remove('hidden');
        } else {
            el.classList.add('hidden');
        }
    }

    /* ------------------------------------------------------------ the map */

    function renderPins() {
        var layer = document.getElementById('map-pins-layer');
        if (!layer) { return; }

        var svgns = 'http://www.w3.org/2000/svg';
        var shown = 0;
        var frag = document.createDocumentFragment();

        state.pins.forEach(function (p) {
            var pt = px(p.lon, p.lat);
            var visible = matches({
                tier: p.tier, region: p.region, province: p.provinceSlug,
                category: p.category, haystack: p.haystack
            });
            if (visible) { shown++; }

            var famous = p.tier === 'Famous Icon';
            var fill = famous ? '#C87D32' : '#143D30';

            var g = document.createElementNS(svgns, 'g');
            g.setAttribute('class', 'map-pin' + (visible ? '' : ' filtered-out'));
            g.setAttribute('data-slug', p.slug);
            g.style.transformOrigin = pt.x + 'px ' + pt.y + 'px';

            var title = document.createElementNS(svgns, 'title');
            title.textContent = p.name + ' (' + p.province + ') — ' + p.tier;
            g.appendChild(title);

            if (visible) {
                var ring = document.createElementNS(svgns, 'circle');
                ring.setAttribute('cx', pt.x);
                ring.setAttribute('cy', pt.y);
                ring.setAttribute('r', famous ? 9 : 7);
                ring.setAttribute('fill', fill);
                ring.setAttribute('opacity', '0.25');
                ring.setAttribute('class', 'pin-pulse');
                g.appendChild(ring);
            }

            var dot = document.createElementNS(svgns, 'circle');
            dot.setAttribute('cx', pt.x);
            dot.setAttribute('cy', pt.y);
            dot.setAttribute('r', famous ? 5 : 3.8);
            dot.setAttribute('fill', fill);
            dot.setAttribute('stroke', '#FFFFFF');
            dot.setAttribute('stroke-width', '1.4');
            g.appendChild(dot);

            g.addEventListener('click', function () { openDrawer(p.slug); });
            frag.appendChild(g);
        });

        layer.innerHTML = '';
        layer.appendChild(frag);

        var counter = document.getElementById('map-pin-count');
        if (counter) {
            counter.textContent = shown + ' of ' + state.pins.length + ' pins shown';
        }
    }

    function toggleCircuit() {
        var line = document.getElementById('circuit-line');
        var details = document.getElementById('circuit-details');
        var btn = document.getElementById('circuit-toggle-btn');
        var data = document.getElementById('circuit-stops-data');
        if (!line || !data) { return; }

        state.circuitVisible = !state.circuitVisible;

        if (state.circuitVisible) {
            var stops = JSON.parse(data.textContent || '[]');
            var d = stops.map(function (s, i) {
                var pt = px(s.lon, s.lat);
                return (i === 0 ? 'M ' : 'L ') + pt.x.toFixed(1) + ',' + pt.y.toFixed(1);
            }).join(' ');
            line.setAttribute('d', d);
            line.classList.remove('hidden');
            if (details) { details.classList.remove('hidden'); }
            if (btn) {
                btn.textContent = 'Hide Route';
                btn.classList.add('bg-terracotta', 'text-white');
                btn.classList.remove('bg-terracotta-pale', 'text-terracotta');
            }
        } else {
            line.classList.add('hidden');
            if (details) { details.classList.add('hidden'); }
            if (btn) {
                btn.textContent = 'Preview Route';
                btn.classList.remove('bg-terracotta', 'text-white');
                btn.classList.add('bg-terracotta-pale', 'text-terracotta');
            }
        }
    }

    /* --------------------------------------------------------- the filters */

    function matches(item) {
        if (state.tier !== 'all' && item.tier !== state.tier) { return false; }
        if (state.region !== 'all' && item.region !== state.region) { return false; }
        if (state.province !== 'all' && item.province !== state.province) { return false; }
        if (state.category !== 'all' && item.category !== state.category) { return false; }
        if (state.search !== '' && (item.haystack || '').indexOf(state.search) === -1) { return false; }
        return true;
    }

    function applyFilters() {
        var cards = document.querySelectorAll('[data-card]');
        var shown = 0;

        cards.forEach(function (card) {
            var ok = matches({
                tier: card.getAttribute('data-tier'),
                region: card.getAttribute('data-region'),
                province: card.getAttribute('data-province'),
                category: card.getAttribute('data-category'),
                haystack: card.getAttribute('data-haystack')
            });
            card.classList.toggle('hidden', !ok);
            if (ok) { shown++; }
        });

        var counter = document.getElementById('results-counter');
        if (counter) {
            counter.textContent = shown === cards.length
                ? 'Showing all ' + shown + ' spots across Mindanao'
                : 'Showing ' + shown + ' of ' + cards.length + ' spots';
        }

        var empty = document.getElementById('empty-state');
        if (empty) { empty.classList.toggle('hidden', shown !== 0); }

        var reset = document.getElementById('reset-filters-btn');
        var dirty = state.tier !== 'all' || state.region !== 'all' ||
                    state.province !== 'all' || state.category !== 'all' || state.search !== '';
        if (reset) {
            reset.classList.toggle('hidden', !dirty);
            reset.classList.toggle('flex', dirty);
        }

        // Region shapes recede rather than vanish, so Mindanao stays legible.
        document.querySelectorAll('.region-shape').forEach(function (shape) {
            shape.classList.toggle('dimmed',
                state.region !== 'all' && shape.getAttribute('data-region') !== state.region);
        });

        syncTierButtons();
        syncRegionButtons();
        syncProvinceRow();
        renderPins();
    }

    function syncTierButtons() {
        document.querySelectorAll('.tier-btn').forEach(function (btn) {
            var on = btn.getAttribute('data-tier') === state.tier;
            btn.classList.toggle('bg-white', on);
            btn.classList.toggle('text-forest', on);
            btn.classList.toggle('font-semibold', on);
            btn.classList.toggle('shadow-sm', on);
            btn.classList.toggle('text-stone-600', !on);
            btn.classList.toggle('font-medium', !on);
        });
    }

    function syncRegionButtons() {
        document.querySelectorAll('.region-btn').forEach(function (btn) {
            var on = btn.getAttribute('data-region') === state.region;
            btn.classList.toggle('bg-forest', on);
            btn.classList.toggle('text-white', on);
            btn.classList.toggle('font-semibold', on);
            btn.classList.toggle('bg-stone-100', !on);
            btn.classList.toggle('text-stone-600', !on);
            btn.classList.toggle('font-medium', !on);
        });
    }

    /** The province row only appears once a region is chosen; 36 pills at once is noise. */
    function syncProvinceRow() {
        var row = document.getElementById('province-row');
        if (!row) { return; }
        var showRow = state.region !== 'all';
        row.classList.toggle('hidden', !showRow);
        row.classList.toggle('flex', showRow);

        document.querySelectorAll('.province-btn').forEach(function (btn) {
            var inRegion = btn.getAttribute('data-in-region');
            if (inRegion !== null) {
                btn.classList.toggle('hidden', inRegion !== state.region);
            }
            var on = btn.getAttribute('data-province') === state.province;
            btn.classList.toggle('bg-forest', on);
            btn.classList.toggle('text-white', on);
            btn.classList.toggle('font-semibold', on);
            btn.classList.toggle('bg-stone-100', !on);
            btn.classList.toggle('text-stone-600', !on);
            btn.classList.toggle('font-medium', !on);
        });
    }

    function filterRegion(slug) {
        state.region = (state.region === slug) ? 'all' : slug;
        state.province = 'all';
        applyFilters();
        var explorer = document.getElementById('explorer');
        if (explorer && state.region !== 'all') {
            explorer.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    }

    function resetFilters() {
        state.tier = 'all';
        state.region = 'all';
        state.province = 'all';
        state.category = 'all';
        state.search = '';
        var search = document.getElementById('search-input');
        if (search) { search.value = ''; }
        var cat = document.getElementById('category-select');
        if (cat) { cat.value = 'all'; }
        applyFilters();
    }

    /* ---------------------------------------------------------- the drawer */

    function openDrawer(slug, event) {
        var panel = document.getElementById('destination-drawer');
        var body = document.getElementById('drawer-body');
        if (!panel || !body) { return true; }   // no drawer here: follow the link
        if (event) { event.preventDefault(); }

        state.openSlug = slug;
        body.innerHTML = '<div class="p-10 text-center text-sm text-stone-500">' +
            '<i data-lucide="loader-circle" class="w-6 h-6 mx-auto mb-3 animate-spin text-terracotta"></i>' +
            'Opening field packet...</div>';
        panel.classList.remove('hidden');
        document.body.style.overflow = 'hidden';
        if (window.lucide) { lucide.createIcons(); }

        fetch(url('destinations/' + slug + '?fragment=1'), { credentials: 'same-origin' })
            .then(function (res) {
                if (!res.ok) { throw new Error('http ' + res.status); }
                return res.text();
            })
            .then(function (html) {
                if (state.openSlug !== slug) { return; }
                body.innerHTML = html;
                // Controls that only make sense inside the slide-over.
                body.querySelectorAll('[data-drawer-close]').forEach(function (btn) {
                    btn.classList.remove('hidden');
                    btn.addEventListener('click', closeDrawer);
                });
                body.querySelectorAll('[data-drawer-only]').forEach(function (el) {
                    el.classList.remove('hidden');
                    el.classList.add('flex');
                });
                syncSaveUI();
                if (window.lucide) { lucide.createIcons(); }
            })
            .catch(function () {
                body.innerHTML = '<div class="p-10 text-center text-sm text-stone-600">' +
                    '<i data-lucide="wifi-off" class="w-6 h-6 mx-auto mb-3 text-amber-600"></i>' +
                    'Could not load this field packet. ' +
                    '<a class="text-terracotta font-semibold underline" href="' + url('destinations/' + slug) + '">Open its page instead</a>.</div>';
                if (window.lucide) { lucide.createIcons(); }
            });

        return false;
    }

    function closeDrawer() {
        var panel = document.getElementById('destination-drawer');
        if (panel) { panel.classList.add('hidden'); }
        document.body.style.overflow = '';
        state.openSlug = null;
    }

    function showTab(btn, key) {
        var root = btn.closest('[data-destination]');
        if (!root) { return; }
        root.querySelectorAll('[data-tab-btn]').forEach(function (b) {
            var on = b.getAttribute('data-tab-btn') === key;
            b.classList.toggle('font-semibold', on);
            b.classList.toggle('text-forest', on);
            b.classList.toggle('border-forest', on);
            b.classList.toggle('font-medium', !on);
            b.classList.toggle('text-stone-500', !on);
            b.classList.toggle('border-transparent', !on);
        });
        root.querySelectorAll('[data-tab-panel]').forEach(function (panel) {
            panel.classList.toggle('hidden', panel.getAttribute('data-tab-panel') !== key);
        });
        if (window.lucide) { lucide.createIcons(); }
    }

    /* ------------------------------------------------------------- phrases */

    /**
     * Read a phrase aloud. speechSynthesis has no voice for Surigaonon,
     * Maranao, Tausug, T'boli or Chavacano, so this is an approximation from a
     * Filipino or English voice -- useful for syllable shape, not a
     * pronunciation authority. The phonetic spelling under each phrase is the
     * more reliable guide and the toast says so.
     */
    function speak(phrase, phonetic) {
        toast('Reading "' + phrase + '" (' + phonetic + '). An approximation — no synthetic voice speaks this language.', 'volume-2');
        if (!('speechSynthesis' in window)) { return; }
        window.speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance(phrase);
        u.rate = 0.8;
        u.lang = 'fil-PH';
        window.speechSynthesis.speak(u);
    }

    /* -------------------------------------------------------------- charter */

    function openEtiquette() {
        var el = document.getElementById('etiquette-modal');
        if (el) {
            el.classList.remove('hidden');
            el.classList.add('flex');
            if (window.lucide) { lucide.createIcons(); }
        }
    }

    function closeEtiquette() {
        var el = document.getElementById('etiquette-modal');
        if (el) {
            el.classList.add('hidden');
            el.classList.remove('flex');
        }
    }

    /* ----------------------------------------------------------------- boot */

    function boot() {
        loadPackets();
        syncSaveUI();

        var pinsEl = document.getElementById('pins-data');
        if (pinsEl) {
            var raw = JSON.parse(pinsEl.textContent || '[]');
            // Pre-lower the searchable text once rather than per keystroke.
            state.pins = raw.map(function (p) {
                return {
                    slug: p.slug, name: p.name, tier: p.tier, category: p.category,
                    region: p.region, province: p.province, lat: p.lat, lon: p.lon,
                    provinceSlug: null,
                    haystack: (p.name + ' ' + p.province + ' ' + p.category).toLowerCase()
                };
            });
            // The province filter keys off the cards, which carry the slug; the
            // pins carry the label. Marry them up once, by slug.
            var bySlug = {};
            document.querySelectorAll('[data-card]').forEach(function (card) {
                bySlug[card.getAttribute('data-slug')] = {
                    province: card.getAttribute('data-province'),
                    haystack: card.getAttribute('data-haystack')
                };
            });
            state.pins.forEach(function (p) {
                var card = bySlug[p.slug];
                if (card) {
                    p.provinceSlug = card.province;
                    p.haystack = card.haystack;
                }
            });
            renderPins();
        }

        var search = document.getElementById('search-input');
        if (search) {
            var timer = null;
            search.addEventListener('input', function () {
                clearTimeout(timer);
                timer = setTimeout(function () {
                    state.search = search.value.trim().toLowerCase();
                    applyFilters();
                }, 120);
            });
        }

        var cat = document.getElementById('category-select');
        if (cat) {
            cat.addEventListener('change', function () {
                state.category = cat.value;
                applyFilters();
            });
        }

        document.querySelectorAll('.tier-btn').forEach(function (btn) {
            btn.addEventListener('click', function () {
                state.tier = btn.getAttribute('data-tier');
                applyFilters();
            });
        });

        document.querySelectorAll('.region-btn').forEach(function (btn) {
            btn.addEventListener('click', function () {
                state.region = btn.getAttribute('data-region');
                state.province = 'all';
                applyFilters();
            });
        });

        document.querySelectorAll('.province-btn').forEach(function (btn) {
            btn.addEventListener('click', function () {
                state.province = btn.getAttribute('data-province');
                applyFilters();
            });
        });

        document.addEventListener('keydown', function (ev) {
            if (ev.key !== 'Escape') { return; }
            closeDrawer();
            closeEtiquette();
            var od = document.getElementById('offline-drawer');
            if (od && !od.classList.contains('hidden')) { od.classList.add('hidden'); }
        });

        if (document.querySelector('[data-card]')) { applyFilters(); }

        bindTips();

        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register(url('sw.js'), { scope: BASE })
                .catch(function () { /* offline caching is a bonus, not a requirement */ });
        }
    }

    // ------------------------------------------------------------------ tips
    // One tooltip element, delegated. Every chart mark the insights pages draw
    // carries a data-tip attribute, so this works on the dashboard, on a
    // destination's retention page and inside the drawer's fifth tab without
    // any of them knowing about it. Marks keep a hit area larger than the
    // mark itself -- see the transparent rects in App\Core\Chart.
    var tipEl = null;

    function tipNode() {
        if (tipEl === null) {
            tipEl = document.createElement('div');
            tipEl.className = 'chart-tip';
            tipEl.setAttribute('role', 'status');
            document.body.appendChild(tipEl);
        }
        return tipEl;
    }

    function showTip(host, x, y) {
        var text = host.getAttribute('data-tip');
        if (!text) { return; }
        var el = tipNode();
        el.innerHTML = text;
        el.classList.add('is-on');
        var box = el.getBoundingClientRect();
        var left = Math.min(window.innerWidth - box.width - 10, Math.max(10, x - box.width / 2));
        var top = y - box.height - 12;
        if (top < 8) { top = y + 16; }
        el.style.left = left + 'px';
        el.style.top = top + 'px';
    }

    function hideTip() {
        if (tipEl !== null) { tipEl.classList.remove('is-on'); }
    }

    function bindTips() {
        document.addEventListener('mousemove', function (ev) {
            var host = ev.target.closest ? ev.target.closest('[data-tip]') : null;
            if (host === null) { hideTip(); return; }
            showTip(host, ev.clientX, ev.clientY);
        });
        document.addEventListener('mouseleave', hideTip);
        document.addEventListener('scroll', hideTip, { passive: true });
        // Keyboard and touch: the table under each figure is the real
        // accessible path, so a tip is a convenience and never the only way
        // to the number.
        document.addEventListener('touchstart', hideTip, { passive: true });
    }

    window.AvenTour = {
        toggleSave: toggleSave,
        savePacket: savePacket,
        clearPackets: clearPackets,
        toggleOfflineDrawer: toggleOfflineDrawer,
        filterRegion: filterRegion,
        resetFilters: resetFilters,
        toggleCircuit: toggleCircuit,
        openDrawer: openDrawer,
        closeDrawer: closeDrawer,
        showTab: showTab,
        speak: speak,
        openEtiquette: openEtiquette,
        closeEtiquette: closeEtiquette
    };

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', boot);
    } else {
        boot();
    }
}());

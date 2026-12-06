<div id="offline-drawer" class="fixed inset-0 z-50 hidden">
    <div class="fixed inset-0 bg-slate-900/50 backdrop-blur-sm" onclick="AvenTour.toggleOfflineDrawer()"></div>
    <div class="fixed inset-y-0 right-0 max-w-md w-full bg-stonebg shadow-2xl flex flex-col">
        <div class="p-5 bg-forest text-white flex items-center justify-between shrink-0">
            <div class="flex items-center gap-2.5">
                <i data-lucide="bookmark-check" class="w-5 h-5 text-terracotta-light"></i>
                <div>
                    <h3 class="font-serif text-lg font-bold">Offline Field Packets</h3>
                    <p class="text-xs text-stone-300">Cached in this browser for zero-signal travel</p>
                </div>
            </div>
            <button type="button" onclick="AvenTour.toggleOfflineDrawer()" class="p-1.5 rounded-lg hover:bg-white/10 transition">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
        </div>

        <div id="offline-list" class="flex-1 overflow-y-auto p-4 space-y-3"></div>

        <div class="p-4 border-t border-stone-200 bg-white shrink-0 space-y-2">
            <p id="offline-sw-note" class="text-[11px] text-stone-500 leading-relaxed"></p>
            <button type="button" onclick="AvenTour.clearPackets()" class="w-full py-2 rounded-xl text-xs font-semibold text-stone-600 border border-stone-200 hover:bg-stone-50 transition">
                Clear all packets
            </button>
        </div>
    </div>
</div>

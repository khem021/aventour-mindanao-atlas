<div id="etiquette-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-4">
    <div class="fixed inset-0 bg-slate-900/60 backdrop-blur-sm" onclick="AvenTour.closeEtiquette()"></div>
    <div class="relative bg-white rounded-2xl max-w-xl w-full shadow-2xl border border-stone-200 overflow-hidden z-10 p-6 space-y-4 max-h-[88vh] overflow-y-auto">
        <div class="flex items-center justify-between border-b border-stone-100 pb-3">
            <div class="flex items-center gap-2.5">
                <div class="w-9 h-9 rounded-xl bg-terracotta-pale text-terracotta flex items-center justify-center shrink-0">
                    <i data-lucide="heart-handshake" class="w-5 h-5"></i>
                </div>
                <h3 class="font-serif text-xl font-bold text-forest">AvenTour Cultural &amp; Adventure Charter</h3>
            </div>
            <button type="button" onclick="AvenTour.closeEtiquette()" class="p-1.5 rounded-lg hover:bg-stone-100 text-stone-500">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
        </div>
        <?= view('partials/charter-body') ?>
        <div class="pt-2 text-right">
            <button type="button" onclick="AvenTour.closeEtiquette()" class="px-5 py-2 rounded-xl bg-forest text-white text-sm font-semibold hover:bg-forest-light transition">Understood</button>
        </div>
    </div>
</div>

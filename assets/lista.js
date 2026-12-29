// Lista okvira (katalog i stranica brenda): filteri ostaju ispod zaglavlja pri listanju nadole + strelica «na vrh».
(() => {
  const box = document.querySelector('.cat-filters, .bf'), grid = document.querySelector('.cat-grid');
  if (!grid) return;
  const HEAD = 76, up = document.createElement('button');
  up.type = 'button'; up.className = 'to-top';
  up.setAttribute('aria-label', { sr: 'Na vrh', hu: 'Vissza a tetejére', en: 'Back to top', ru: 'Наверх' }[document.documentElement.lang.slice(0, 2)] || 'Na vrh');
  up.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 20V5M5 12l7-7 7 7"/></svg>';
  document.body.appendChild(up);
  up.addEventListener('click', () => scrollTo({ top: 0, behavior: 'smooth' }));
  let hold = null;
  if (box) { hold = document.createElement('div'); hold.className = 'flt-hold'; box.before(hold); hold.append(box); }
  const upd = () => {
    up.classList.toggle('show', scrollY > innerHeight);
    if (!box) return;
    const on = hold.getBoundingClientRect().bottom < HEAD + 56 && grid.getBoundingClientRect().bottom > 220;
    if (on === box.classList.contains('stuck')) return;
    hold.style.height = on ? hold.offsetHeight + 'px' : '';   // mesto filtera ostaje — lista ne skače
    box.classList.toggle('stuck', on);
    if (on) box.scrollLeft = 0;
  };
  addEventListener('scroll', upd, { passive: true });
  addEventListener('resize', upd);
  // izbor u zalepljenoj traci: nova lista se gleda od početka
  const pick = () => {
    if (!box.classList.contains('stuck')) return;
    setTimeout(() => scrollTo({ top: scrollY + grid.getBoundingClientRect().top - HEAD - box.offsetHeight - 16, behavior: 'instant' }), 0);
  };
  if (box) { box.addEventListener('change', pick); box.addEventListener('click', e => { if (e.target.closest('button')) pick(); }); }
  upd();
})();

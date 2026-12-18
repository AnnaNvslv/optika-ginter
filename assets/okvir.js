// Stranica modela /okviri/<brend>/<model>/: galerija, uvećanje fotografije, rezervacija na istoj stranici.
// (Kartica u katalogu /okviri/ ostaje samo za nove okvire dok noćna sborka ne napravi njihovu stranicu.)
(function(){
const C = window.FP_CFG, T = C.t;
const $ = s => document.querySelector(s);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// ── galerija: prevlačenje (scroll-snap), strelice, sličice, tastatura ──
const tr = $('#fmTrack');
const gal = document.querySelector('.fp-gal');
if (tr) {
  const n = tr.children.length;
  let cur = 0;
  const thumbs = [...gal.querySelectorAll('.fm-thumbs button')], dots = [...gal.querySelectorAll('.fm-dots i')];
  const prev = gal.querySelector('.fm-arr.prev'), next = gal.querySelector('.fm-arr.next');
  const mark = i => {
    cur = i;
    thumbs.forEach((b, k) => b.setAttribute('aria-current', k === i));
    dots.forEach((d, k) => d.classList.toggle('on', k === i));
    if (prev) prev.disabled = i === 0;
    if (next) next.disabled = i === n - 1;
  };
  const go = i => { i = Math.max(0, Math.min(n - 1, i)); tr.scrollTo({ left: i * tr.clientWidth, behavior: 'smooth' }); mark(i); };
  let st;
  tr.addEventListener('scroll', () => { clearTimeout(st); st = setTimeout(() => mark(Math.round(tr.scrollLeft / tr.clientWidth)), 60); }, { passive: true });
  thumbs.forEach((b, k) => b.addEventListener('click', () => go(k)));
  if (prev) prev.addEventListener('click', e => { e.stopPropagation(); go(cur - 1); });
  if (next) next.addEventListener('click', e => { e.stopPropagation(); go(cur + 1); });
  tr.addEventListener('click', () => { const im = tr.children[cur]; if (im) openZoom(im.currentSrc || im.src, im.alt); });
  document.addEventListener('keydown', e => {
    if (lb.classList.contains('open') || n < 2) return;
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || '')) return;
    if (e.key === 'ArrowLeft') go(cur - 1); else if (e.key === 'ArrowRight') go(cur + 1);
  });
  addEventListener('resize', () => { tr.scrollLeft = cur * tr.clientWidth; });
  mark(0);
}

// ── uvećanje fotografije (prsti, točkić, dvoklik) ──
const lb = document.createElement('div');
lb.className = 'lb';
lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
lb.innerHTML = '<img alt="" draggable="false"><button type="button" class="lb-close" aria-label="Close">&times;</button>';
document.body.appendChild(lb);
const lbImg = lb.querySelector('img');
let z = 1, tx = 0, ty = 0, gest = null;
const pts = new Map(), MAXZ = 5;
function clampT(){
  const w = lbImg.offsetWidth, h = lbImg.offsetHeight;
  const mx = Math.max(0, (w * z - innerWidth) / 2), my = Math.max(0, (h * z - innerHeight) / 2);
  tx = Math.min(mx, Math.max(-mx, tx)); ty = Math.min(my, Math.max(-my, ty));
}
function apply(anim){
  clampT();
  lbImg.style.transition = anim ? 'transform .25s ease' : 'none';
  lbImg.style.transform = `translate(${tx}px,${ty}px) scale(${z})`;
  lb.classList.toggle('zoomed', z > 1.01);
}
function zoomAt(nz, px, py, anim){
  nz = Math.min(MAXZ, Math.max(1, nz));
  const sx = px - innerWidth / 2, sy = py - innerHeight / 2;
  tx = sx - (sx - tx) * nz / z; ty = sy - (sy - ty) * nz / z;
  z = nz; if (z === 1) { tx = 0; ty = 0; }
  apply(anim);
}
function openZoom(src, alt){
  lbImg.src = src; lbImg.alt = alt || '';
  z = 1; tx = 0; ty = 0; apply();
  lb.classList.add('open'); document.body.classList.add('fm-open');
  lb.querySelector('.lb-close').focus({ preventScroll: true });
}
function closeZoom(){ lb.classList.remove('open'); document.body.classList.remove('fm-open'); pts.clear(); gest = null; }
lb.querySelector('.lb-close').addEventListener('click', closeZoom);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && lb.classList.contains('open')) closeZoom(); });
lb.addEventListener('wheel', e => { e.preventDefault(); zoomAt(z * Math.exp(-e.deltaY * 0.0025), e.clientX, e.clientY); }, { passive: false });
lb.addEventListener('pointerdown', e => {
  if (e.target.closest('.lb-close')) return;
  lb.setPointerCapture(e.pointerId);
  pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pts.size === 1) gest = { mode: 'pan', x: e.clientX, y: e.clientY, tx, ty, moved: false, onImg: e.target === lbImg };
  else if (pts.size === 2) { const [a, b] = [...pts.values()]; gest = { mode: 'pinch', d: Math.hypot(a.x - b.x, a.y - b.y), z, moved: true }; }
});
lb.addEventListener('pointermove', e => {
  if (!pts.has(e.pointerId) || !gest) return;
  pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (gest.mode === 'pinch' && pts.size >= 2) {
    const [a, b] = [...pts.values()], d = Math.hypot(a.x - b.x, a.y - b.y);
    zoomAt(gest.z * d / gest.d, (a.x + b.x) / 2, (a.y + b.y) / 2); gest.d = d; gest.z = z;
  } else if (gest.mode === 'pan') {
    const dx = e.clientX - gest.x, dy = e.clientY - gest.y;
    if (Math.abs(dx) + Math.abs(dy) > 6) gest.moved = true;
    if (gest.moved && z > 1) { tx = gest.tx + dx; ty = gest.ty + dy; apply(); }
  }
});
function endPtr(e){
  if (!pts.has(e.pointerId)) return;
  pts.delete(e.pointerId);
  if (gest && gest.mode === 'pan' && !gest.moved && e.type === 'pointerup') {
    if (z > 1.01) zoomAt(1, e.clientX, e.clientY, true);
    else if (gest.onImg) zoomAt(2.5, e.clientX, e.clientY, true);
    else closeZoom();
  }
  if (pts.size === 1) { const [p] = [...pts.values()]; gest = { mode: 'pan', x: p.x, y: p.y, tx, ty, moved: true }; }
  else if (!pts.size) gest = null;
}
lb.addEventListener('pointerup', endPtr);
lb.addEventListener('pointercancel', endPtr);
addEventListener('resize', () => { if (lb.classList.contains('open')) apply(); });

// ── dugmad «Rezervišite»: do forme na istoj stranici, fokus na ime ──
const box = $('#rez');
const toForm = smooth => {
  const y = box.getBoundingClientRect().top + scrollY - 96;
  scrollTo({ top: y, behavior: smooth ? 'smooth' : 'instant' });
  const first = $('#rFirst');
  if (first) setTimeout(() => first.focus({ preventScroll: true }), smooth ? 450 : 0);
};
document.querySelectorAll('[data-rez]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); toForm(true); }));
if (location.hash === '#rez') { history.replaceState(null, '', location.pathname + location.search); addEventListener('load', () => toForm(false), { once: true }); }
// donja traka na telefonu se sklanja dok je forma na ekranu (da ne prekriva polja)
const bar = $('.fp-bar');
if (bar && window.IntersectionObserver) new IntersectionObserver(es => es.forEach(x => bar.classList.toggle('off', x.isIntersecting))).observe(box);

// ── slanje rezervacije ──
const form = $('#rf'), err = $('#rErr'), btn = $('#rBtn');
const show = (msg, withPhone) => { err.innerHTML = esc(msg) + (withPhone ? ` <a href="tel:${C.phoneTel}">${esc(C.phone)}</a>` : ''); err.hidden = false; };
form.addEventListener('input', () => { err.hidden = true; });
form.addEventListener('submit', async e => {
  e.preventDefault();
  const first = $('#rFirst').value.trim(), last = $('#rLast').value.trim(), phone = $('#rPhone').value.trim();
  const digits = phone.replace(/\D/g, '');
  if (!first || !last) return show(T.e_name);
  if (digits.length < 8 || digits.length > 15) return show(T.e_phone);
  if (!$('#rConsent').checked) return show(T.e_consent);
  btn.disabled = true;
  try {
    const r = await fetch(C.fn, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ frame_id: C.id, first_name: first, last_name: last, phone, lang: C.lang, consent: true, website: $('#rWeb').value }),
    });
    const j = await r.json().catch(() => ({}));
    if (r.ok && j.ok) {
      box.innerHTML = `<div class="rok"><h3>${esc(T.r_ok_h)}</h3><p>${esc(C.sold ? T.o_ok : T.r_ok)}</p></div>`;
      if (bar) bar.classList.add('done');
      return;
    }
    const code = j.error;
    if (code === 'name') show(T.e_name);
    else if (code === 'phone') show(T.e_phone);
    else if (code === 'consent') show(T.e_consent);
    else if (code === 'unavailable') show(T.e_unavailable);
    else if (code === 'rate') show(T.e_rate);
    else show(T.e_server, true);
  } catch (e2) {
    show(T.e_server, true);
  } finally {
    btn.disabled = false;
  }
});
})();

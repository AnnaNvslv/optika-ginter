// Uvećanje fotografije preko celog ekrana — zajedničko za katalog (catalog.js) i stranicu modela.
// images() → niz <img>; onGo(n) → prikaži n-tu fotografiju i ispod.
window.OGZoom = function(images, onGo){
// ── uvećanje fotografije ──
const lb = document.createElement('div');
lb.className = 'lb';
lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
lb.innerHTML = '<img alt="" draggable="false"><button type="button" class="lb-close" aria-label="Close">&times;</button>'
  + '<button type="button" class="fm-arr prev" aria-label="‹"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M15 5l-7 7 7 7"/></svg></button>'
  + '<button type="button" class="fm-arr next" aria-label="›"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M9 5l7 7-7 7"/></svg></button><span class="lb-n"></span>';
document.body.appendChild(lb);
const lbImg = lb.querySelector('img');
let z = 1, tx = 0, ty = 0;
const pts = new Map();
let gest = null;
const MAXZ = 5;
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
// zum oko tačke (px,py) ekrana
function zoomAt(nz, px, py, anim){
  nz = Math.min(MAXZ, Math.max(1, nz));
  const sx = px - innerWidth / 2, sy = py - innerHeight / 2;
  tx = sx - (sx - tx) * nz / z; ty = sy - (sy - ty) * nz / z;
  z = nz; if (z === 1) { tx = 0; ty = 0; }
  apply(anim);
}
function openZoom(src, alt){
  showZoom(src, alt);
  history.pushState({ ...(history.state || {}), lb: src, alt: alt || '' }, '', location.href);
}
// ── listanje uvećanih fotografija istog okvira: prst, strelice, tastatura ──
let list = [], li = 0;
const lbPrev = lb.querySelector('.prev'), lbNext = lb.querySelector('.next'), lbN = lb.querySelector('.lb-n');
function lbMark(){
  lbPrev.disabled = li <= 0; lbNext.disabled = li >= list.length - 1;
  lbN.textContent = list.length > 1 ? `${li + 1} / ${list.length}` : '';
}
function lbGo(d){
  const n = li + d;
  if (n < 0 || n >= list.length) { apply(true); return; }
  li = n; lbImg.src = list[n].src; lbImg.alt = list[n].alt;
  z = 1; tx = 0; ty = 0; apply(); lbMark();
  lbImg.animate([{ opacity: .3, transform: `translateX(${d * 60}px)` }, { opacity: 1, transform: 'none' }], { duration: 220, easing: 'ease-out' });
  if (onGo) onGo(n);   // i kartica ispod ostaje na istoj fotografiji
  if (history.state && history.state.lb) history.replaceState({ ...history.state, lb: list[n].src, alt: list[n].alt }, '', location.href);
}
lbPrev.addEventListener('click', () => lbGo(-1));
lbNext.addEventListener('click', () => lbGo(1));
document.addEventListener('keydown', e => {
  if (!lb.classList.contains('open')) return;
  if (e.key === 'ArrowLeft') lbGo(-1); else if (e.key === 'ArrowRight') lbGo(1);
});
function showZoom(src, alt){
  list = images().map(im => ({ src: im.src, alt: im.alt }));
  li = Math.max(0, list.findIndex(x => x.src === src)); lbMark();
  list.forEach(x => { new Image().src = x.src; });
  lbImg.src = src; lbImg.alt = alt || '';
  z = 1; tx = 0; ty = 0; apply();
  lb.classList.add('open');
  lb.querySelector('.lb-close').focus();
}
function hideZoom(){ lb.classList.remove('open'); pts.clear(); gest = null; }
function closeZoom(){
  if (!lb.classList.contains('open')) return;
  hideZoom();
  if (history.state && history.state.lb) history.back();
}
lb.querySelector('.lb-close').addEventListener('click', closeZoom);
lb.addEventListener('wheel', e => { e.preventDefault(); zoomAt(z * Math.exp(-e.deltaY * 0.0025), e.clientX, e.clientY); }, { passive: false });
lb.addEventListener('pointerdown', e => {
  if (e.target.closest('button')) return;
  lb.setPointerCapture(e.pointerId);
  pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pts.size === 1) gest = { mode: 'pan', x: e.clientX, y: e.clientY, tx, ty, moved: false, onImg: e.target === lbImg };
  else if (pts.size === 2) {
    const [a, b] = [...pts.values()];
    gest = { mode: 'pinch', d: Math.hypot(a.x - b.x, a.y - b.y), z, moved: true };
  }
});
lb.addEventListener('pointermove', e => {
  if (!pts.has(e.pointerId) || !gest) return;
  pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (gest.mode === 'pinch' && pts.size >= 2) {
    const [a, b] = [...pts.values()];
    const d = Math.hypot(a.x - b.x, a.y - b.y);
    zoomAt(gest.z * d / gest.d, (a.x + b.x) / 2, (a.y + b.y) / 2);
    gest.d = d; gest.z = z;
  } else if (gest.mode === 'pan') {
    const dx = e.clientX - gest.x, dy = e.clientY - gest.y;
    if (Math.abs(dx) + Math.abs(dy) > 6) gest.moved = true;
    if (gest.moved && z > 1) { tx = gest.tx + dx; ty = gest.ty + dy; apply(); }
    else if (gest.moved && list.length > 1 && !gest.after) {   // bez uvećanja: fotografija prati prst
      gest.dx = dx; lbImg.style.transition = 'none'; lbImg.style.transform = `translateX(${dx}px)`;
    }
  }
});
function endPtr(e){
  if (!pts.has(e.pointerId)) return;
  pts.delete(e.pointerId);
  if (gest && gest.mode === 'pan' && gest.dx != null && !pts.size) {
    const dx = gest.dx; gest = null;
    if (e.type === 'pointerup' && Math.abs(dx) > 45) lbGo(dx < 0 ? 1 : -1); else apply(true);
    return;
  }
  if (gest && gest.mode === 'pan' && !gest.moved && e.type === 'pointerup') {
    if (z > 1.01) zoomAt(1, e.clientX, e.clientY, true);
    else if (gest.onImg) zoomAt(2.5, e.clientX, e.clientY, true);
    else closeZoom();
  }
  if (pts.size === 1) { const [p] = [...pts.values()]; gest = { mode: 'pan', x: p.x, y: p.y, tx, ty, moved: true, after: true }; }
  else if (!pts.size) gest = null;
}
lb.addEventListener('pointerup', endPtr);
lb.addEventListener('pointercancel', endPtr);
addEventListener('resize', () => { if (lb.classList.contains('open')) apply(); });
return { lb, openZoom, showZoom, hideZoom, closeZoom };
};

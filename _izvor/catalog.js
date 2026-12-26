(function(){
const C = window.CAT_CFG, T = C.t, L = C.lang;
const $ = s => document.querySelector(s);
const grid = $('#catGrid'), countEl = $('#catCount'), fm = $('#fm'), fmBody = $('#fmBody');
const state = { cat:'opticki', gender:'', sale:false, brand:'', price:'', sort:'', frames:[] };

const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// isti zapis cene kao na ostalim stranicama: sr 3.900 · en 3,900 · hu/ru 3 900
const SEP = { sr: '.', en: ',', hu: '\u00a0', ru: '\u00a0' }[L] || '.';
const money = n => String(Math.round(Number(n)||0)).replace(/\B(?=(\d{3})+$)/g, SEP) + ' RSD';
// Vrednosti iz CRM-a su na srpskom; za druge jezike prevodimo poznate reči.
const tv = v => {
  if (!v) return '';
  if (L === 'sr') return v;
  const one = w => { const k = w.trim().toLowerCase(); return (C.dict[k] && C.dict[k][L]) || w.trim(); };
  return String(v).split('/').map(p => {
    const k = p.trim().toLowerCase();
    if (C.dict[k]) return C.dict[k][L] || p.trim();
    // složene boje: «zlatno-crna» → по частям; «tamno plava» → по словам
    if (p.includes('-')) return p.split('-').map(one).join('-');
    const ws = p.trim().split(/\s+/);
    if (ws.length === 2 && /^(tamno|svetlo)$/i.test(ws[0])) return one(ws[0]) + (L === 'ru' ? '-' : L === 'hu' ? '' : ' ') + one(ws[1]);
    return ws.map(one).join(' ');
  }).join(' / ');
};
const isSale = f => f.sale_price != null && Number(f.sale_price) < Number(f.price);
const pct = f => Math.round((1 - Number(f.sale_price) / Number(f.price)) * 100);
const finalPrice = f => isSale(f) ? Number(f.sale_price) : Number(f.price);
const priceHtml = f => isSale(f)
  ? `<s>${money(f.price)}</s>${money(f.sale_price)}<span class="pct">−${pct(f)}%</span>`
  : money(f.price);
const label = f => !isSale(f) ? '' :
  `${f.discount_type === 'ucenjeno' ? T.l_ucenjeno : T.l_sale} −${pct(f)}%`;
// «Novo» — do datuma new_until (postavlja se u CRM-u, podrazumevano 30 dana)
const today = new Date().toISOString().slice(0, 10);
const isNew = f => !!f.new_until && f.new_until >= today;
// «Deca» — u tekstu ispod fotografije (desno), da ne prekriva okvir
const kidsTag = f => f.gender === 'deciji' ? `<span class="flabel flabel-kids">${esc(T.l_kids)}</span>` : '';
const labelsHtml = f => {
  // gore: «Novo»; dole levo: «Antivandal»; dole desno: akcija / ucenjeno — da ne prekrivaju okvir
  const lab = label(f);
  const top = isNew(f) && !f.is_sold ? `<span class="flabel flabel-new">${esc(T.l_new)}</span>` : '';
  const av = f.is_antivandal ? `<span class="flabel flabel-av">${esc(T.l_antivandal)}</span>` : '';
  const sale = lab && !f.is_sold ? `<span class="flabel flabel-sale">${esc(lab)}</span>` : '';
  if (f.is_sold) return top + `<span class="flabels-b"><span class="flabel flabel-sold">${esc(T.l_sold)}</span></span>`;
  return top + (av || sale ? `<span class="flabels-b">${av}${sale}</span>` : '');
};
// Redosled: «Preporučeno» = sort_order iz CRM-a (pravila merčandajzinga), ostalo bira kupac
function sorted(rows){
  const r = rows.slice();
  if (state.sort === 'new') r.sort((a, b) => (isNew(b) - isNew(a)) || String(b.created_at).localeCompare(String(a.created_at)));
  else if (state.sort === 'asc') r.sort((a, b) => finalPrice(a) - finalPrice(b));
  else if (state.sort === 'desc') r.sort((a, b) => finalPrice(b) - finalPrice(a));
  // prodati okviri (nema na stanju — moguće poručiti) uvek na kraju
  return r.filter(f => !f.is_sold).concat(r.filter(f => f.is_sold));
}

window.CAT_STATE = () => ({ cat: state.cat, gender: state.gender, sale: state.sale, brand: state.brand, price: state.price, sort: state.sort });
async function load(){
  grid.classList.add('is-loading');
  grid.innerHTML = `<p class="cat-msg">${esc(T.cat_loading)}</p>`;
  const cols = `id,code,brand,model,gender,category,price,sale_price,discount_type,discount_reason,discount_reason_hu,discount_reason_en,discount_reason_ru,has_clip_on,has_strap,has_stoppers,is_antivandal,material,color,size,sun_lens_type,sun_lens_material,polarized,uv_protection,filter_category,photos,desc_sr${L === 'sr' ? '' : ',desc_' + L},new_until,created_at,sort_order,is_sold`;
  const url = `${C.url}/rest/v1/frames?select=${cols}&is_published=eq.true&deleted_at=is.null&order=sort_order.asc,created_at.desc`;
  try {
    const r = await fetch(url, { headers: { apikey: C.key } });
    if (!r.ok) throw new Error(r.status);
    state.frames = await r.json();
  } catch (e) {
    grid.classList.remove('is-loading');
    grid.innerHTML = `<p class="cat-msg">${esc(T.cat_error)}<a href="tel:${C.phoneTel}">${esc(C.phone)}</a></p>`;
    return;
  }
  // posle promene jezika — vrati filtere kao što su bili
  const keep = window.LANG_POS && window.LANG_POS.st;
  if (keep) {
    ['cat', 'gender', 'price', 'sort', 'brand'].forEach(k => { if (typeof keep[k] === 'string') state[k] = keep[k]; });
    state.sale = !!keep.sale;
    [['#fCat', 'cat'], ['#fGender', 'gender'], ['#fPrice', 'price'], ['#fSort', 'sort']].forEach(([sel, k]) => {
      const el = $(sel); if (!el) return;
      el.value = state[k]; el.classList.toggle('is-on', !!state[k]);
    });
    document.querySelectorAll('[data-f]').forEach(x => {
      const on = x.dataset.f === 'sale' ? state.sale : (x.dataset.v === '' ? state[x.dataset.f] === '' : state[x.dataset.f] === x.dataset.v);
      x.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  const brands = [...new Set(state.frames.map(f => f.brand))].sort((a,b) => a.localeCompare(b));
  // ?brend=Ray-Ban — dolazak sa pločice brenda na početnoj (poređenje bez obzira na velika/mala slova)
  const want = (new URLSearchParams(location.search).get('brend') || '').trim();
  if (want) {
    const hit = brands.find(b => b.toLowerCase() === want.toLowerCase());
    state.brand = hit || want;
    if (!hit) brands.push(want);
  }
  // ?pol=deciji — dolazak sa stranice «Dečije naočare»
  const pol = (new URLSearchParams(location.search).get('pol') || '').trim();
  if (!keep && ['zenski','muski','deciji','uniseks'].includes(pol)) {
    state.gender = pol; const g = $('#fGender'); if (g) { g.value = pol; g.classList.add('is-on'); }
  }
  // Slajder na početnoj: ?vrsta=suncani, ?akcija=1, ?sort=new
  if (!keep) {
    const q0 = new URLSearchParams(location.search);
    const vr = q0.get('vrsta'), so = q0.get('sort');
    if (vr === 'suncani' || vr === 'opticki') { state.cat = vr; const c = $('#fCat'); if (c) c.value = vr; }
    if (['new', 'asc', 'desc'].includes(so)) { state.sort = so; const s = $('#fSort'); if (s) { s.value = so; s.classList.add('is-on'); } }
    if (q0.get('akcija') === '1') {
      state.sale = true;
      document.querySelectorAll('[data-f="sale"]').forEach(x => x.setAttribute('aria-pressed', 'true'));
    }
  }
  $('#fBrand').innerHTML = `<option value="">${esc(T.f_brand_all)}</option>` + brands.map(b => `<option${b === state.brand ? ' selected' : ''}>${esc(b)}</option>`).join('');
  $('#fBrand').classList.toggle('is-on', !!state.brand);
  render();
  if (window.langScroll) langScroll();
  openFromHash();
}

function filtered(){
  return state.frames.filter(f => {
    if (state.cat && f.category !== state.cat) return false;
    if (state.gender === 'zenski' && !['zenski','uniseks'].includes(f.gender)) return false;
    if (state.gender === 'muski' && !['muski','uniseks'].includes(f.gender)) return false;
    if (state.gender === 'deciji' && f.gender !== 'deciji') return false;
    if (state.gender === 'uniseks' && f.gender !== 'uniseks') return false;
    if (state.sale && !isSale(f)) return false;
    if (state.brand && f.brand !== state.brand) return false;
    if (state.price) {
      const [lo, hi] = state.price.split('-').map(x => x === '' ? Infinity : Number(x));
      const p = finalPrice(f);
      if (p < lo || p > hi) return false;
    }
    return true;
  });
}

function render(){
  grid.classList.remove('is-loading');
  const rows = sorted(filtered());
  countEl.textContent = rows.length ? `${rows.length} / ${state.frames.length}` : '';
  if (!rows.length) {
    const onlyBrand = state.brand && !state.frames.some(f => f.brand === state.brand);
    grid.innerHTML = `<p class="cat-msg">${esc(onlyBrand ? T.cat_brand_empty.replace('{b}', state.brand) : T.cat_empty)}</p>`;
    return;
  }
  grid.innerHTML = rows.map(f => {
    const ph = f.photos && f.photos[0];
    return `<button type="button" class="fcard${f.is_sold ? ' fcard-sold' : ''}" data-id="${esc(f.id)}">
      <span class="fcard-ph">${ph ? `<img src="${esc(thumbSrc(f.id, ph, 480))}" srcset="${esc(thumbSrc(f.id, ph, 480))} 480w, ${esc(thumbSrc(f.id, ph, 960))} 960w" sizes="(max-width: 760px) 94vw, 300px" data-orig="${esc(ph)}" alt="${esc(f.brand + ' ' + f.model)}" loading="lazy">` : ''}${labelsHtml(f)}</span>
      <span class="fcard-txt">${kidsTag(f)}
        <span class="fcard-brand">${esc(f.brand)}</span>
        <span class="fcard-model">${esc(f.model)}${f.has_clip_on ? ' · ' + esc(T.l_clip) : ''}</span>
        <span class="price">${priceHtml(f)}</span>
      </span>
    </button>`;
  }).join('');
  // sličica sa servera (build.py → /img/k/); ako je još nema (nov okvir do noćne sborke) — original, smanjen u pregledaču
  grid.querySelectorAll('.fcard-ph img').forEach(img => img.addEventListener('error', () => {
    if (img.dataset.fb) return;
    // nova <img> bez srcset: inače Chrome zadrži gustinu iz srcset (480w/300px = 1.6) i naturalWidth je pogrešan → izrez uvećan
    const n = new Image(); n.crossOrigin = 'anonymous'; n.alt = img.alt; n.dataset.fb = '1'; n.dataset.orig = img.dataset.orig;
    n.src = img.dataset.orig; img.replaceWith(n); softThumb(n);
  }, { once: true }));
}
const thumbSrc = (id, url, w) => `/img/k/${id}/${String(url).split('?')[0].split('/').pop().replace(/\.[a-z0-9]+$/i, '')}-${w}.webp`;

// ── meke minijature za listu ──
// Sličica: original se smanjuje u koracima po pola (svaki korak usrednjava piksele — nema zrna),
// poslednji korak je manji od 2× i crta se tačno u pikselima ekrana (bez dodatnog skaliranja,
// bez zamućenja i izoštravanja). Otvorena kartica koristi original.
function softThumb(img){
  const box = img.parentElement;
  const draw = () => {
    const bw = box.clientWidth, bh = box.clientHeight;
    if (!bw || !bh || !img.naturalWidth) return;
    const k = Math.min(window.devicePixelRatio || 1, 3);
    const tw = Math.round(bw * k), th = Math.round(bh * k);
    const sr = img.naturalWidth / img.naturalHeight, tr = tw / th;   // izrez kao object-fit: cover
    let sw = img.naturalWidth, sh = img.naturalHeight, sx = 0, sy = 0;
    if (sr > tr) { sw = sh * tr; sx = (img.naturalWidth - sw) / 2; } else { sh = sw / tr; sy = (img.naturalHeight - sh) / 2; }
    let src = img, cw = sw, ch = sh, first = true;
    while (cw / 2 >= tw) {
      const c = document.createElement('canvas');
      c.width = Math.round(cw / 2); c.height = Math.round(ch / 2);
      const x = c.getContext('2d'); x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high';
      if (first) x.drawImage(src, sx, sy, sw, sh, 0, 0, c.width, c.height);
      else x.drawImage(src, 0, 0, cw, ch, 0, 0, c.width, c.height);
      src = c; cw = c.width; ch = c.height; first = false;
    }
    let out = box.querySelector('canvas');
    if (!out) { out = document.createElement('canvas'); out.setAttribute('aria-hidden', 'true'); box.insertBefore(out, img.nextSibling); }
    out.width = tw; out.height = th;
    const x = out.getContext('2d'); x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high';
    if (first) x.drawImage(src, sx, sy, sw, sh, 0, 0, tw, th);
    else x.drawImage(src, 0, 0, cw, ch, 0, 0, tw, th);
    box.classList.add('soft');
  };
  img._soft = draw;
  img.addEventListener('load', draw);
  if (img.complete && img.naturalWidth) draw();
  if (window.ResizeObserver) new ResizeObserver(draw).observe(box);
}
let rsT;
addEventListener('resize', () => { clearTimeout(rsT); rsT = setTimeout(() => grid.querySelectorAll('.fcard-ph img').forEach(i => i._soft && i._soft()), 200); });

// ── filteri ──
document.querySelectorAll('[data-f]').forEach(b => b.addEventListener('click', () => {
  const k = b.dataset.f, v = b.dataset.v;
  if (k === 'sale') state.sale = !state.sale;
  else state[k] = state[k] === v ? '' : v;
  document.querySelectorAll('[data-f]').forEach(x => {
    const on = x.dataset.f === 'sale' ? state.sale : (x.dataset.v === '' ? state[x.dataset.f] === '' : state[x.dataset.f] === x.dataset.v);
    x.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  render();
}));
$('#fBrand').addEventListener('change', e => {
  state.brand = e.target.value; e.target.classList.toggle('is-on', !!state.brand); render();
  const u = new URL(location.href);
  if (state.brand) u.searchParams.set('brend', state.brand); else u.searchParams.delete('brend');
  history.replaceState(null, '', u.pathname + u.search + u.hash);
});
[['#fCat', 'cat'], ['#fGender', 'gender'], ['#fPrice', 'price'], ['#fSort', 'sort']].forEach(([sel, k]) => {
  const el = $(sel);
  el.addEventListener('change', () => { state[k] = el.value; el.classList.toggle('is-on', !!el.value); render(); });
});
grid.addEventListener('click', e => { const c = e.target.closest('.fcard'); if (c) openFrame(c.dataset.id); });

// ── detalj ──
function specRows(f){
  const r = [[T.s_code, esc(f.code)]];
  if (f.material) r.push([T.s_material, esc(tv(f.material))]);
  if (f.color) r.push([T.s_color, esc(tv(f.color))]);
  if (f.size) r.push([T.s_size, `${esc(f.size)}<small>${esc(T.s_size_hint)}</small>`]);
  if (f.category === 'suncani') {
    const lens = [tv(f.sun_lens_type), tv(f.sun_lens_material)].filter(Boolean).join(', ');
    if (lens) r.push([T.s_lens, esc(lens)]);
    if (f.polarized) r.push([T.s_polar, esc(T.s_yes)]);
    if (f.uv_protection) r.push([T.s_uv, esc(f.uv_protection)]);
    if (f.filter_category != null) r.push([T.s_filter, esc(f.filter_category)]);
  }
  if (f.has_clip_on) r.push([T.s_clip, esc(T.s_yes)]);
  const kit = [f.has_strap && T.s_strap, f.has_stoppers && T.s_stoppers].filter(Boolean);
  if (kit.length) r.push([T.s_kit, esc(kit.join(', '))]);
  if (f.is_antivandal) r.push([T.l_antivandal, esc(T.s_yes)]);
  return r.map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v}</td></tr>`).join('');
}

function openFrame(id, push = true, rez = false){
  const f = state.frames.find(x => x.id === id);
  if (!f) return;
  const photos = (f.photos || []).filter(Boolean);
  const desc = f['desc_' + L] || f.desc_sr || '';
  const kind = (f.category === 'suncani' ? T.l_sun : T.l_optical) + (f.gender === 'deciji' ? ' · ' + T.l_kids : '');
  fmBody.innerHTML = `
    <div class="fm-grid">
      <div>
        <div class="fm-main">${photos.length ? `<div class="fm-track" id="fmTrack">${photos.map((p, i) => `<img src="${esc(p)}" alt="${esc(f.brand + ' ' + f.model)}${photos.length > 1 ? ' — ' + (i + 1) : ''}" draggable="false"${i ? ' loading="lazy"' : ''}>`).join('')}</div><span class="fm-zoom" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21M10.5 7.5v6M7.5 10.5h6"/></svg></span>` : ''}${photos.length > 1 ? `<button type="button" class="fm-arr prev" aria-label="‹"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="fm-arr next" aria-label="›"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M9 5l7 7-7 7"/></svg></button><span class="fm-dots">${photos.map((_, i) => `<i${i ? '' : ' class="on"'}></i>`).join('')}</span>` : ''}${labelsHtml(f)}</div>
        ${photos.length > 1 ? `<div class="fm-thumbs">${photos.map((p, i) => `<button type="button" data-i="${i}" aria-current="${i === 0}"><img src="${esc(p)}" alt="" loading="lazy"></button>`).join('')}</div>` : ''}
      </div>
      <div>
        ${kidsTag(f)}<span class="kicker" style="margin-bottom:0">${esc(kind)}</span>
        <h2 id="fmTitle">${esc(f.brand)}<span class="fm-model">${esc(f.model)}</span></h2>
        <span class="price">${priceHtml(f)}</span>
        ${desc ? `<p class="fm-desc">${esc(desc)}</p>` : ''}
        ${f.discount_type === 'ucenjeno' && f.discount_reason ? `<p class="fm-reason">${esc(T.s_reason)}: ${esc((L !== 'sr' && f['discount_reason_' + L]) || tv(f.discount_reason))}</p>` : ''}
        <table class="spec">${specRows(f)}</table>
        <div class="rform" id="rbox">${formHtml(f)}</div>
        <p class="rcolor">${esc(T.r_color)}</p>
      </div>
    </div>`;
  bindCarousel(photos.length);
  bindForm(f);
  fm.classList.add('open'); document.body.classList.add('fm-open');
  fm.scrollTop = 0;
  if (rez) {
    // Dugme «Rezervišite» sa stranice modela: odmah forma, uz kratak podsetnik koji je okvir
    $('#rbox').insertAdjacentHTML('afterbegin', `<div class="rsum">${photos[0] ? `<img src="${esc(photos[0])}" alt="">` : ''}<div><strong>${esc(f.brand)}</strong><span>${esc(f.model)}</span><span class="price">${priceHtml(f)}</span></div></div>`);
    const toForm = () => { fm.scrollTop += $('#rbox').getBoundingClientRect().top - fm.getBoundingClientRect().top - 64; };
    const im = fmBody.querySelector('.fm-track img');
    toForm(); if (im && !im.complete) im.addEventListener('load', toForm, { once: true });
  }
  if (push) history.pushState({ fm: f.id }, '', '#' + f.id);
  $('#fmClose').focus({ preventScroll: true }); // inače na računaru vraća karticu na vrh (dugme «Rezervišite»)
}

// ── karusel fotografija: prevlačenje (scroll-snap) na telefonu, strelice i tastatura na računaru ──
function bindCarousel(n){
  const tr = $('#fmTrack');
  if (!tr) return;
  let cur = 0;
  const thumbs = [...fmBody.querySelectorAll('.fm-thumbs button')], dots = [...fmBody.querySelectorAll('.fm-dots i')];
  const prev = fmBody.querySelector('.fm-arr.prev'), next = fmBody.querySelector('.fm-arr.next');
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
  tr.addEventListener('click', () => { const im = tr.children[cur]; if (im) openZoom(im.src, im.alt); });
  fm._carGo = d => n > 1 && go(cur + d);
  fm._carTo = i => { tr.scrollTo({ left: i * tr.clientWidth, behavior: 'instant' }); mark(i); };
  mark(0);
}

function hideFrame(){ fm.classList.remove('open'); document.body.classList.remove('fm-open'); }
function closeFrame(){
  if (!fm.classList.contains('open')) return;
  hideFrame();
  if (history.state && history.state.fm) history.back();   // kartica otvorena iz kataloga — skida svoj korak iz istorije
  else history.replaceState(null, '', location.pathname + location.search);
}
// «Nazad» (dugme telefona / pregledača): uvećana fotografija → kartica → katalog, korak po korak
function syncHistory(){
  const st = history.state || {}, id = location.hash.slice(1);
  if (!st.lb && lb.classList.contains('open')) hideZoom();
  if (!id) { if (fm.classList.contains('open')) hideFrame(); return; }
  if (!fm.classList.contains('open')) openFrame(id, false);
  if (st.lb && !lb.classList.contains('open') && fm.classList.contains('open')) showZoom(st.lb, st.alt);
}
addEventListener('popstate', syncHistory);
$('#fmClose').addEventListener('click', closeFrame);
fm.addEventListener('click', e => { if (e.target === fm) closeFrame(); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (lb.classList.contains('open')) closeZoom();
  else if (fm.classList.contains('open')) closeFrame();
});
document.addEventListener('keydown', e => {
  if (!fm.classList.contains('open') || lb.classList.contains('open') || !fm._carGo) return;
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || '')) return;
  if (e.key === 'ArrowLeft') fm._carGo(-1);
  else if (e.key === 'ArrowRight') fm._carGo(1);
});
function openFromHash(){ const id = location.hash.slice(1); if (/^[0-9a-f-]{36}$/i.test(id)) {
  const q = new URLSearchParams(location.search), rez = q.has('rez');
  if (rez) { q.delete('rez'); history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '') + location.hash); }
  openFrame(id, false, rez);
  if (history.state && history.state.lb) syncHistory();
} }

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
  if (fm._carTo) fm._carTo(n);   // i kartica ispod ostaje na istoj fotografiji
  if (history.state && history.state.lb) history.replaceState({ ...history.state, lb: list[n].src, alt: list[n].alt }, '', location.href);
}
lbPrev.addEventListener('click', () => lbGo(-1));
lbNext.addEventListener('click', () => lbGo(1));
document.addEventListener('keydown', e => {
  if (!lb.classList.contains('open')) return;
  if (e.key === 'ArrowLeft') lbGo(-1); else if (e.key === 'ArrowRight') lbGo(1);
});
function showZoom(src, alt){
  list = [...fmBody.querySelectorAll('.fm-track img')].map(im => ({ src: im.src, alt: im.alt }));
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

// ── rezervacija ──
function formHtml(f){
  const o = !!f.is_sold;
  return `
    ${o ? `<p class="rsold">${esc(T.o_note)}</p>` : ''}
    <span class="kicker">${esc(o ? T.o_kicker : T.r_kicker)}</span>
    <form id="rf" novalidate>
      <div class="rrow">
        <div class="rfield"><label class="f" for="rFirst">${esc(T.r_first)}</label><input type="text" id="rFirst" autocomplete="given-name" maxlength="60" required></div>
        <div class="rfield"><label class="f" for="rLast">${esc(T.r_last)}</label><input type="text" id="rLast" autocomplete="family-name" maxlength="60" required></div>
      </div>
      <div class="rfield"><label class="f" for="rPhone">${esc(T.r_phone)}</label><input type="tel" id="rPhone" autocomplete="tel" inputmode="tel" maxlength="30" placeholder="${esc(T.r_phone_ph)}" required></div>
      <div class="hp" aria-hidden="true"><label>Website<input type="text" id="rWeb" tabindex="-1" autocomplete="off"></label></div>
      <label class="rconsent"><input type="checkbox" id="rConsent"><span>${esc(T.r_consent)} <a href="${C.privacyUrl}" target="_blank">${esc(T.r_privacy)}</a>.</span></label>
      <button type="submit" class="btn-dark" id="rBtn">${esc(o ? T.o_btn : T.r_btn)}</button>
      <p class="rerr" id="rErr" role="alert" hidden></p>
      <p class="rhold">${esc(o ? T.o_hold : T.r_hold)}</p>
      ${o ? '' : `<p class="rnote">${esc(T.r_note)}</p>`}
    </form>`;
}

function bindForm(f){
  const form = $('#rf'), err = $('#rErr'), btn = $('#rBtn');
  const show = (msg, withPhone) => {
    err.innerHTML = esc(msg) + (withPhone ? `<a href="tel:${C.phoneTel}">${esc(C.phone)}</a>` : '');
    err.hidden = false;
  };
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
        body: JSON.stringify({ frame_id: f.id, first_name: first, last_name: last, phone, lang: L, consent: true, website: $('#rWeb').value }),
      });
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.ok) {
        $('#rbox').innerHTML = `<div class="rok"><h3>${esc(T.r_ok_h)}</h3><p>${esc(f.is_sold ? T.o_ok : T.r_ok)}</p></div>`;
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
}

load();
})();

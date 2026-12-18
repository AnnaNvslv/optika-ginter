(function(){
// Forma «Cena stakala po receptu» → Edge funkcija lens-inquiry → baza (lens_inquiries) + Telegram Ani
const C = window.RX_CFG, T = C.t, L = C.lang;
const form = document.getElementById('rxForm'); if (!form) return;
const $ = s => form.querySelector(s);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const err = $('#rxErr'), btn = $('#rxBtn');
const dec = v => L === 'en' ? v : v.replace('.', ',');
const sgn = (n, plusZero) => (n > 0 ? '+' : n < 0 ? '−' : (plusZero ? '±' : '')) + dec(Math.abs(n).toFixed(2));
const range = (a, b, step) => { const r = []; for (let x = a; x <= b + 1e-9; x += step) r.push(Math.round(x * 100) / 100); return r; };
const fill = (sel, vals, show) => { sel.innerHTML = '<option value="">—</option>' + vals.map(v => `<option value="${v}">${esc(show(v))}</option>`).join(''); };
form.querySelectorAll('[data-rx=sph]').forEach(s => fill(s, range(-20, 20, .25).reverse(), v => sgn(v, true)));
form.querySelectorAll('[data-rx=cyl]').forEach(s => fill(s, range(-6, 6, .25).filter(v => v).reverse(), v => sgn(v)));
form.querySelectorAll('[data-rx=add]').forEach(s => fill(s, range(.5, 4, .25), v => '+' + dec(v.toFixed(2))));
form.querySelectorAll('[data-rx=pr]').forEach(s => fill(s, range(.25, 10, .25), v => dec(v.toFixed(2)) + ' Δ'));
// sfera: podrazumevano «0» u sredini liste, da se ne lista od −20
form.querySelectorAll('[data-rx=sph]').forEach(s => s.addEventListener('focus', () => { if (!s.value) { s.value = '0'; s.dataset.auto = '1'; } }, { once: true }));

const showPrism = () => form.classList.toggle('rx-has-pr', $('#rxPrOn').checked);
const showAdd = () => form.classList.toggle('rx-has-add', ['progresivne', 'blizina'].includes($('#rxType').value) || $('#rxWho').value === 'odrasli');
const showReply = () => {
  const v = form.querySelector('[name=reply]:checked').value;
  $('#rxEmailF').hidden = v !== 'email'; $('#rxViberF').hidden = v !== 'viber';
};
$('#rxPrOn').addEventListener('change', showPrism);
$('#rxType').addEventListener('change', showAdd); $('#rxWho').addEventListener('change', showAdd);
form.querySelectorAll('[name=reply]').forEach(r => r.addEventListener('change', showReply));
form.addEventListener('input', () => { err.hidden = true; });
showPrism(); showAdd(); showReply();

const show = (msg, withPhone) => {
  err.innerHTML = esc(msg) + (withPhone ? `<a href="tel:${C.phoneTel}">${esc(C.phone)}</a>` : '');
  err.hidden = false;
};
const val = n => { const el = form.querySelector(`[name="${n}"]`); return el ? String(el.value || '').trim() : ''; };
const eye = k => {
  const e = { sph: val(k + '_sph'), cyl: val(k + '_cyl'), ax: val(k + '_ax'), add: form.classList.contains('rx-has-add') ? val(k + '_add') : '' };
  if (form.classList.contains('rx-has-pr')) { e.pr = val(k + '_pr'); e.base = val(k + '_base'); }
  return e;
};

form.addEventListener('submit', async ev => {
  ev.preventDefault();
  const od = eye('od'), os = eye('os');
  if (od.sph === '' && os.sph === '') return show(T.e_sph);
  for (const e of [od, os]) {
    if (e.cyl && !/^\d{1,3}$/.test(e.ax)) return show(T.e_ax);
    if (e.ax && (+e.ax < 0 || +e.ax > 180)) return show(T.e_ax);
  }
  const name = val('name'), reply = form.querySelector('[name=reply]:checked').value;
  const contact = reply === 'email' ? val('email') : val('viber');
  if (!name) return show(T.e_name);
  if (reply === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(contact)) return show(T.e_email);
  if (reply === 'viber') { const d = contact.replace(/\D/g, ''); if (d.length < 8 || d.length > 15) return show(T.e_phone); }
  if (!$('#rxConsent').checked) return show(T.e_consent);
  btn.disabled = true;
  try {
    const r = await fetch(C.fn, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ who: val('who'), glasses: val('glasses'), od, os, pd: val('pd'), name, reply, contact,
        comment: val('comment'), page: C.page, lang: L, consent: true, website: val('website') }),
    });
    const j = await r.json().catch(() => ({}));
    if (r.ok && j.ok) {
      const box = document.getElementById('rxBox');
      box.innerHTML = `<div class="rok"><h3>${esc(T.ok_h)}</h3><p>${esc(T.ok)}</p></div>`;
      box.scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    if (j.error === 'rate') show(T.e_rate);
    else if (j.error === 'contact') show(reply === 'email' ? T.e_email : T.e_phone);
    else if (j.error === 'name') show(T.e_name);
    else if (j.error === 'rx') show(T.e_sph);
    else show(T.e_server, true);
  } catch (e2) {
    show(T.e_server, true);
  } finally {
    btn.disabled = false;
  }
});
})();

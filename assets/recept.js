(function(){
// Forma «Cena stakala po receptu» → Edge funkcija lens-inquiry → baza (lens_inquiries) + Telegram Ani
const C = window.RX_CFG, T = C.t, L = C.lang;
const form = document.getElementById('rxForm'); if (!form) return;
const $ = s => form.querySelector(s);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const err = $('#rxErr'), btn = $('#rxBtn');
const dec = v => L === 'en' ? v : v.replace('.', ',');
const sgn = n => (n > 0 ? '+' : '−') + dec(Math.abs(n).toFixed(2));
const range = (a, b, step) => { const r = []; for (let x = a; x <= b + 1e-9; x += step) r.push(Math.round(x * 100) / 100); return r; };
const fill = (sel, vals, show) => { sel.innerHTML = vals.map(v => v === '' ? '<option value="" selected>—</option>' : `<option value="${v}">${esc(show(v))}</option>`).join(''); };
// Lista se otvara na sredini: gore plusevi, «—» (prazno), 0 (plan), dole minusi
const pos = range(.25, 20, .25).reverse(), neg = range(.25, 20, .25).map(v => -v);
form.querySelectorAll('[data-rx=sph]').forEach(s => fill(s, [...pos, '', 0, ...neg], v => v === 0 ? T.plan : sgn(v)));
form.querySelectorAll('[data-rx=cyl]').forEach(s => fill(s, [...pos.filter(v => v <= 6), '', ...neg.filter(v => v >= -6)], sgn));
form.querySelectorAll('[data-rx=add]').forEach(s => fill(s, ['', ...range(.5, 4, .25)], v => '+' + dec(v.toFixed(2))));
form.querySelectorAll('[data-rx=pr]').forEach(s => fill(s, ['', ...range(.25, 10, .25)], v => dec(v.toFixed(2)) + ' Δ'));

const reply = () => form.querySelector('[name=reply]:checked').value;
const showPrism = () => form.classList.toggle('rx-has-pr', $('#rxPrOn').checked);
const showAdd = () => form.classList.toggle('rx-has-add', ['progresivne', 'blizina'].includes($('#rxType').value) || $('#rxWho').value === 'odrasli');
const showReply = () => {
  const v = reply(), c = $('#rxContact');
  $('#rxContactL').textContent = T.c_lab[v];
  c.type = v === 'email' ? 'email' : v === 'telegram' ? 'text' : 'tel';
  c.inputMode = v === 'email' ? 'email' : v === 'telegram' ? 'text' : 'tel';
  c.autocomplete = v === 'email' ? 'email' : v === 'telegram' ? 'off' : 'tel';
  $('#rxNoCallL').hidden = v === 'poziv';
};
$('#rxPrOn').addEventListener('change', showPrism);
$('#rxType').addEventListener('change', showAdd); $('#rxWho').addEventListener('change', showAdd);
form.querySelectorAll('[name=reply]').forEach(r => r.addEventListener('change', showReply));
form.addEventListener('input', () => { err.hidden = true; clearBad(); });
form.addEventListener('change', () => { err.hidden = true; clearBad(); });
showPrism(); showAdd(); showReply();

// Greška: poruka odmah ispod polja, crvena ivica, skrol do polja
const clearBad = () => form.querySelectorAll('.rx-bad').forEach(e => e.classList.remove('rx-bad'));
const show = (msg, withPhone, els) => {
  clearBad();
  err.innerHTML = esc(msg) + (withPhone ? `<a href="tel:${C.phoneTel}">${esc(C.phone)}</a>` : '');
  err.hidden = false;
  els = (els || []).filter(Boolean);
  if (els.length) {
    els.forEach(e => e.classList.add('rx-bad'));
    const last = els[els.length - 1];
    const box = last.closest('fieldset') || last.closest('.rfield, .rconsent') || last;
    box.after(err);
    els[0].scrollIntoView({ behavior: 'smooth', block: 'center' });
    setTimeout(() => { try { els[0].focus({ preventScroll: true }); } catch (_) {} }, 350);
  } else {
    btn.after(err);
    err.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
};
const F = id => document.getElementById(id);
const val = n => { const el = form.querySelector(`[name="${n}"]`); return el ? String(el.value || '').trim() : ''; };
const eye = k => {
  const e = { sph: val(k + '_sph'), cyl: val(k + '_cyl'), ax: val(k + '_ax'), add: form.classList.contains('rx-has-add') ? val(k + '_add') : '' };
  if (form.classList.contains('rx-has-pr')) { e.pr = val(k + '_pr'); e.base = val(k + '_base'); }
  return e;
};

form.addEventListener('submit', async ev => {
  ev.preventDefault();
  const od = eye('od'), os = eye('os');
  if (od.sph === '' && os.sph === '') return show(T.e_sph, false, [F('rx_od_sph'), F('rx_os_sph')]);
  // Osa nije obavezna (Ana, 18.12.2026); proverava se samo ako je upisana
  for (const k of ['od', 'os']) {
    const ax = k === 'od' ? od.ax : os.ax;
    if (ax && (!/^\d{1,3}$/.test(ax) || +ax > 180)) return show(T.e_ax, false, [F('rx_' + k + '_ax')]);
  }
  const name = val('name'), rp = reply(), contact = val('contact'), d = contact.replace(/\D/g, '');
  if (!name) return show(T.e_name, false, [F('rxName')]);
  if (!contact) return show(T.e_contact, false, [F('rxContact')]);
  if (rp === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(contact)) return show(T.e_email, false, [F('rxContact')]);
  if (rp === 'telegram' && !/^@?[A-Za-z0-9_]{4,32}$/.test(contact) && (d.length < 8 || d.length > 15)) return show(T.e_contact, false, [F('rxContact')]);
  if (['viber', 'whatsapp', 'poziv'].includes(rp) && (d.length < 8 || d.length > 15)) return show(T.e_phone, false, [F('rxContact')]);
  if (!F('rxConsent').checked) return show(T.e_consent, false, [F('rxConsent').closest('.rconsent')]);
  btn.disabled = true;
  try {
    const r = await fetch(C.fn, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ who: val('who'), glasses: val('glasses'), od, os, name, reply: rp, contact,
        no_call: rp !== 'poziv' && $('#rxNoCall').checked,
        comment: val('comment'), page: C.page, lang: L, consent: true, website: val('website') }),
    });
    const j = await r.json().catch(() => ({}));
    if (r.ok && j.ok) {
      const box = document.getElementById('rxBox');
      box.innerHTML = `<div class="rok rx-ok"><h3>${esc(T.ok_h)}</h3><p>${esc(T.ok)}</p><p>${esc(T.ok_cat_p)}</p><a class="btn dark" href="${C.catalog}"><span>${esc(T.ok_cat)} →</span></a></div>`;
      box.scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    if (j.error === 'rate') show(T.e_rate);
    else if (j.error === 'contact') show(rp === 'email' ? T.e_email : T.e_contact, false, [F('rxContact')]);
    else if (j.error === 'name') show(T.e_name, false, [F('rxName')]);
    else if (j.error === 'rx') show(T.e_sph, false, [F('rx_od_sph'), F('rx_os_sph')]);
    else show(T.e_server, true);
  } catch (e2) {
    show(T.e_server, true);
  } finally {
    btn.disabled = false;
  }
});
})();

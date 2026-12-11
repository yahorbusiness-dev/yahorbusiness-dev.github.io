// Formuläret på demo.html: kontrollerar fälten och sparar förfrågan via
// RPC request_demo (tabellen kan inte läsas eller skrivas direkt).
(() => {
  const form = document.querySelector('[data-demo-form]');
  if (!form || !window.supabase) return;
  const sb = window.supabase.createClient('https://psvjlxqdqcuhmafqorlv.supabase.co', 'sb_publishable_yuBvIFJ1sU3sfLpC0P3rmA_lNdgxITd', { auth: { persistSession: false } });
  const $ = s => form.querySelector(s);
  const sending = on => window.ueFormSending ? window.ueFormSending(form, on) : (btn.disabled = on);
  const btn = $('[data-submit]'), lbl = $('[data-submit-label]'), formErr = $('[data-form-error]');

  const rules = {
    name: v => v.trim().length >= 2 || 'Skriv ditt namn.',
    school: v => v.trim().length >= 2 || 'Skriv vilken skola du arbetar på.',
    email: v => /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v.trim()) || 'Skriv en giltig e-postadress, till exempel namn@skola.se.',
    phone: v => !v.trim() || /^\+?[0-9 ()-]{6,}$/.test(v.trim()) || 'Telefonnumret ser inte rätt ut.',
  };
  const setErr = (name, msg) => {
    const el = form.elements[name], err = $(`#${name}-err`);
    if (err) err.textContent = msg || '';
    if (el) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
  };
  const check = name => {
    if (name === 'consent') { const ok = form.elements.consent.checked; setErr('consent', ok ? '' : 'Kryssa i rutan för att vi ska få spara dina uppgifter.'); return ok; }
    const r = rules[name]; if (!r) return true;
    const res = r(form.elements[name].value); setErr(name, res === true ? '' : res); return res === true;
  };
  Object.keys(rules).forEach(n => form.elements[n].addEventListener('blur', () => { if (form.elements[n].value) check(n); }));
  Object.keys(rules).forEach(n => form.elements[n].addEventListener('input', () => { if (form.elements[n].getAttribute('aria-invalid') === 'true') check(n); }));
  form.elements.consent.addEventListener('change', () => check('consent'));

  form.addEventListener('submit', async e => {
    e.preventDefault();
    formErr.hidden = true;
    const names = [...Object.keys(rules), 'consent'];
    const bad = names.filter(n => !check(n));
    if (bad.length) { form.elements[bad[0]].focus(); return; }
    lbl.textContent = 'Skickar…'; sending(true);
    const f = form.elements;
    const { error } = await sb.rpc('request_demo', {
      p_name: f.name.value, p_school: f.school.value, p_email: f.email.value,
      p_phone: f.phone.value || null, p_role: f.role.value || null, p_message: f.message.value || null,
    });
    sending(false); lbl.textContent = 'Skicka förfrågan';
    if (error) {
      formErr.textContent = error.code === 'P0001' && error.message ? error.message : 'Det gick inte att skicka just nu. Försök igen, eller mejla hej@ungekonom.se.';
      formErr.hidden = false;
      return;
    }
    $('[data-done-email]').textContent = f.email.value.trim();
    if (window.ueFormSent) window.ueFormSent(form);
    else { $('[data-form-body]').hidden = true; const done = $('[data-form-done]'); done.hidden = false; done.focus(); }
  });
})();

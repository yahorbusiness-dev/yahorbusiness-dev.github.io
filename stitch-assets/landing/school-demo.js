// Formuläret på demo-gymnasiet.html: skolor bokar en demo för sina lärare.
// Sparas via RPC request_school_demo i demo_requests (kind = 'skola').
(() => {
  const form = document.querySelector('[data-school-demo-form]');
  if (!form || !window.supabase) return;
  const sb = window.supabase.createClient('https://psvjlxqdqcuhmafqorlv.supabase.co', 'sb_publishable_yuBvIFJ1sU3sfLpC0P3rmA_lNdgxITd', { auth: { persistSession: false } });
  const $ = s => form.querySelector(s);
  const sending = on => window.ueFormSending ? window.ueFormSending(form, on) : (btn.disabled = on);
  const btn = $('[data-submit]'), lbl = $('[data-submit-label]'), formErr = $('[data-form-error]');
  const f = form.elements;
  const picked = n => (form.querySelector(`input[name="${n}"]:checked`) || {}).value || '';

  const rules = {
    name: () => f.name.value.trim().length >= 2 || 'Skriv ditt namn.',
    role: () => !!f.role.value || 'Välj din roll.',
    school: () => f.school.value.trim().length >= 2 || 'Skriv vilken skola det gäller.',
    email: () => /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(f.email.value.trim()) || 'Skriv en giltig e-postadress, till exempel namn@skola.se.',
    phone: () => !f.phone.value.trim() || /^\+?[0-9 ()-]{6,}$/.test(f.phone.value.trim()) || 'Telefonnumret ser inte rätt ut.',
    teachers: () => !!picked('teachers') || 'Välj ungefär hur många lärare som vill vara med.',
    format: () => !!picked('format') || 'Välj hur ni vill ha demon.',
    consent: () => f.consent.checked || 'Kryssa i rutan för att vi ska få spara dina uppgifter.',
  };
  const groups = ['teachers', 'format'];
  const target = n => groups.includes(n) ? $(`input[name="${n}"]`).closest('fieldset') : f[n];
  const check = n => {
    const res = rules[n](), msg = res === true ? '' : res;
    $(`#${n}-err`).textContent = msg;
    target(n).setAttribute('aria-invalid', msg ? 'true' : 'false');
    return !msg;
  };
  ['name', 'school', 'email', 'phone'].forEach(n => {
    f[n].addEventListener('blur', () => { if (f[n].value) check(n); });
    f[n].addEventListener('input', () => { if (f[n].getAttribute('aria-invalid') === 'true') check(n); });
  });
  f.role.addEventListener('change', () => check('role'));
  [...groups, 'consent'].forEach(n => form.querySelectorAll(`input[name="${n}"]`).forEach(i => i.addEventListener('change', () => check(n))));

  form.addEventListener('submit', async e => {
    e.preventDefault();
    formErr.hidden = true;
    const bad = Object.keys(rules).filter(n => !check(n));
    if (bad.length) { const t = target(bad[0]); (t.tagName === 'FIELDSET' ? t.querySelector('input') : t).focus(); return; }
    lbl.textContent = 'Skickar…'; sending(true);
    const { error } = await sb.rpc('request_school_demo', {
      p_name: f.name.value, p_role: f.role.value, p_school: f.school.value, p_email: f.email.value,
      p_teachers: picked('teachers'), p_format: picked('format'),
      p_city: f.city.value || null, p_phone: f.phone.value || null, p_timing: f.timing.value || null, p_message: f.message.value || null,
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

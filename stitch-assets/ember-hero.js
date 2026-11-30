// Ember-hero på startsidan: glödande partiklar som bygger UE-märket.
// Partiklarna ritas på en canvas över hela heron; märket hamnar i .ember-slot.
// Pekaren knuffar undan partiklarna, klick på märket spränger dem isär.
(() => {
  const hero = document.querySelector('.lp-hero-ember');
  if (!hero) return;
  const cv = hero.querySelector('canvas.ember-canvas'), slot = hero.querySelector('.ember-slot');
  const ctx = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  const U = 'M187,297H320V545A62,64 0 0 0 444,545V462A158,165 0 0 1 602,297H838L773,408H622A67,67 0 0 0 555,475V545A184,176 0 0 1 187,545Z';
  const E = 'M458,720A207,207 0 0 0 578,545V523A65,65 0 0 1 643,458H815L752,560H632A25,25 0 0 0 632,610H837L772,720Z';
  const VB = { x: 170, y: 280, w: 690, h: 460 };
  const BG = '5,3,2';
  const P = [];
  let w = 0, h = 0, mx = -1e4, my = -1e4, visible = true, key = '', box = null;

  function build() {
    const r = hero.getBoundingClientRect(), s = slot.getBoundingClientRect();
    w = r.width; h = r.height;
    const k = (w | 0) + 'x' + (h | 0) + ':' + (s.left - r.left | 0) + ',' + (s.top - r.top | 0);
    if (k === key) return; key = k;
    cv.width = w * DPR; cv.height = h * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    const scale = Math.min(s.width / VB.w, s.height / VB.h);
    const mw = VB.w * scale, mh = VB.h * scale;
    const ox = s.left - r.left + (s.width - mw) / 2, oy = s.top - r.top + (s.height - mh) / 2;
    box = { ox, oy, mw, mh };
    const off = document.createElement('canvas'); off.width = Math.ceil(w); off.height = Math.ceil(h);
    const o = off.getContext('2d');
    o.setTransform(scale, 0, 0, scale, ox - VB.x * scale, oy - VB.y * scale);
    o.fill(new Path2D(U)); o.fill(new Path2D(E));
    const data = o.getImageData(0, 0, off.width, off.height).data;
    const target = w < 640 ? 2600 : 5000;
    const step = Math.max(3, Math.round(Math.sqrt(mw * mh * .55 / target)));
    const first = P.length === 0;
    P.length = 0;
    for (let y = 0; y < off.height; y += step) for (let x = 0; x < off.width; x += step) {
      if (data[(y * off.width + x) * 4 + 3] < 128) continue;
      const hx = x + (Math.random() - .5) * step * .6, hy = y + (Math.random() - .5) * step * .6;
      const a = Math.random() * 6.283, rr = Math.max(w, h) * (.4 + Math.random() * .6);
      P.push({
        hx, hy, vx: 0, vy: 0,
        x: first && !reduce ? ox + mw / 2 + Math.cos(a) * rr : hx,
        y: first && !reduce ? oy + mh / 2 + Math.sin(a) * rr : hy,
        s: Math.random() < .12 ? 2.2 : 1.4, ph: Math.random() * 6.283,
        k: Math.min(1, Math.max(0, ((hx - ox) / mw) * .7 + ((hy - oy) / mh) * .5 + (Math.random() - .5) * .15))
      });
    }
    ctx.fillStyle = `rgb(${BG})`; ctx.fillRect(0, 0, w, h);
    if (reduce) frame(0);
  }

  function frame(t) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = `rgba(${BG},${reduce ? 1 : .28})`; ctx.fillRect(0, 0, w, h);
    if (box) {
      const g = ctx.createRadialGradient(box.ox + box.mw / 2, box.oy + box.mh * 1.1, 0, box.ox + box.mw / 2, box.oy + box.mh * 1.1, box.mw);
      g.addColorStop(0, 'rgba(255,90,20,.10)'); g.addColorStop(1, 'rgba(255,90,20,0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
    }
    ctx.globalCompositeOperation = 'lighter';
    const R = 90;
    for (const p of P) {
      if (!reduce) {
        const dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy;
        if (d2 < R * R) { const d = Math.sqrt(d2) || 1, f = (1 - d / R) * 3.2; p.vx += dx / d * f; p.vy += dy / d * f; }
        p.vx += (p.hx - p.x) * .018 + (Math.random() - .5) * .25;
        p.vy += (p.hy - p.y) * .018 + (Math.random() - .5) * .25;
        p.vx *= .88; p.vy *= .88; p.x += p.vx; p.y += p.vy;
      }
      const sp = Math.min(1, Math.hypot(p.vx, p.vy) / 6);
      const flick = .75 + .25 * Math.sin(t * 3 + p.ph);
      const g = Math.max(60, 235 - p.k * 150 - sp * 60) | 0, b = Math.max(10, 200 - p.k * 190) | 0;
      ctx.fillStyle = `rgba(255,${g},${b},${(.55 + sp * .4) * flick})`;
      ctx.fillRect(p.x, p.y, p.s + sp * 1.2, p.s + sp * 1.2);
    }
  }

  function burst(x, y) {
    for (const p of P) {
      const dx = p.x - x, dy = p.y - y, d = Math.hypot(dx, dy) || 1, f = 26 * Math.exp(-d / 260) + 4;
      p.vx += dx / d * f + (Math.random() - .5) * 6; p.vy += dy / d * f + (Math.random() - .5) * 6;
    }
  }

  const pos = e => { const r = hero.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; };
  hero.addEventListener('pointermove', pos);
  hero.addEventListener('pointerleave', () => { mx = my = -1e4; });
  slot.addEventListener('click', e => { if (reduce) return; pos(e); burst(mx, my); });
  new ResizeObserver(build).observe(hero);
  new IntersectionObserver(([en]) => { visible = en.isIntersecting; }).observe(hero);
  if (document.fonts) document.fonts.ready.then(build);
  build();
  if (!reduce) {
    const loop = t => { if (visible && !document.hidden) frame(t / 1000); requestAnimationFrame(loop); };
    requestAnimationFrame(loop);
  }
})();

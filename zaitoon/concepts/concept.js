/* Shared motion for the three Zaitoon look concepts. Plain JS. */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  document.documentElement.classList.add('js');

  // headings rise word by word
  $$('[data-split]').forEach((el) => {
    const t = el.textContent.trim();
    el.setAttribute('aria-label', t);
    el.innerHTML = t.split(/\s+/).map((w, i) => `<span class="w" aria-hidden="true"><span style="--d:${i * 80}ms">${w}</span></span>`).join(' ');
  });

  // reveal once on arrival
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0.15 });
  $$('[data-reveal], [data-split]').forEach((el) => io.observe(el));
  setTimeout(() => $$('.hero [data-split], .hero [data-reveal]').forEach((el) => el.classList.add('in')), 150);

  // menu tabs: plates swap in with a stagger
  $$('[data-tabs]').forEach((box) => {
    const btns = $$('[role="tab"]', box), panels = $$('[role="tabpanel"]', box);
    btns.forEach((b, i) => b.addEventListener('click', () => {
      btns.forEach((x, j) => x.setAttribute('aria-selected', i === j));
      panels.forEach((p, j) => { p.hidden = i !== j; if (i === j) { p.classList.remove('in'); void p.offsetWidth; p.classList.add('in'); } });
    }));
  });

  // marquee doubled for a seamless loop
  $$('[data-marquee]').forEach((t) => { t.innerHTML += t.innerHTML; });

  // scroll-linked: spin and drift
  const spin = $$('[data-spin]'), drift = $$('[data-drift]'), grow = $$('[data-grow]');
  const nav = document.querySelector('[data-nav]');
  let tick = false;
  const frame = () => {
    const y = scrollY, vh = innerHeight;
    nav && nav.classList.toggle('solid', y > 30);
    if (!still) {
      spin.forEach((el) => { el.style.setProperty('--spin', `${(y * parseFloat(el.dataset.spin)).toFixed(1)}deg`); });
      drift.forEach((el) => { const r = el.getBoundingClientRect(); el.style.setProperty('--drift', `${((r.top + r.height / 2 - vh / 2) * parseFloat(el.dataset.drift)).toFixed(1)}px`); });
      grow.forEach((el) => { const r = el.getBoundingClientRect(); const p = Math.min(1, Math.max(0, 1 - r.top / vh)); el.style.setProperty('--grow', p.toFixed(3)); });
    }
    tick = false;
  };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(frame); } }, { passive: true });
  frame();

  // rotating word in a headline
  $$('[data-cycle]').forEach((el) => {
    const words = el.dataset.cycle.split('|'); let i = 0;
    if (still) return;
    setInterval(() => {
      el.classList.add('out');
      setTimeout(() => { i = (i + 1) % words.length; el.textContent = words[i]; el.classList.remove('out'); }, 380);
    }, 2200);
  });

  // embers off the charcoal
  $$('[data-sparks]').forEach((cv) => {
    if (still) return;
    const ctx = cv.getContext('2d'); let w, h, parts = [];
    const size = () => { const d = Math.min(devicePixelRatio || 1, 2); w = cv.clientWidth; h = cv.clientHeight; cv.width = w * d; cv.height = h * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
    const spawn = () => ({ x: Math.random() * w, y: h + 10, r: 0.6 + Math.random() * 1.8, vy: 0.4 + Math.random() * 1.2, vx: (Math.random() - 0.5) * 0.4, life: 0, max: 200 + Math.random() * 260, ph: Math.random() * 6 });
    size(); addEventListener('resize', size);
    for (let i = 0; i < Math.min(90, w / 14); i++) { const p = spawn(); p.y = Math.random() * h; p.life = Math.random() * p.max; parts.push(p); }
    const run = () => {
      ctx.clearRect(0, 0, w, h); ctx.globalCompositeOperation = 'lighter';
      parts.forEach((p, i) => {
        p.life++; p.y -= p.vy; p.x += p.vx + Math.sin((p.life + p.ph * 40) / 40) * 0.35;
        const t = p.life / p.max, a = Math.max(0, t < 0.1 ? t * 10 : 1 - t) * 0.9;
        const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
        g.addColorStop(0, `rgba(255,200,120,${a})`); g.addColorStop(0.4, `rgba(240,120,20,${a * 0.6})`); g.addColorStop(1, 'rgba(240,120,20,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 4, 0, 6.3); ctx.fill();
        if (p.life > p.max || p.y < -20) parts[i] = spawn();
      });
      requestAnimationFrame(run);
    };
    run();
  });
})();

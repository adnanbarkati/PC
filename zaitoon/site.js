/* Zaitoon Restaurant: motion and small interactions. Plain JS, no libraries. */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  document.documentElement.classList.add('js');

  // headings rise word by word
  $$('[data-split]').forEach((el) => {
    const t = el.textContent.trim();
    el.setAttribute('aria-label', t);
    el.innerHTML = t.split(/\s+/).map((w, i) => `<span class="w" aria-hidden="true"><span style="--d:${i * 70}ms">${w}</span></span>`).join(' ');
  });

  // reveal once on arrival
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  $$('[data-reveal], [data-split], .grid').forEach((el) => io.observe(el));
  setTimeout(() => $$('.hero [data-split], .hero [data-reveal], .head [data-split], .head [data-reveal]').forEach((el) => el.classList.add('in')), 120);

  // menu tabs: plates swap in with a stagger
  $$('[data-tabs]').forEach((box) => {
    const btns = $$('[role="tab"]', box), panels = $$('[role="tabpanel"]', box);
    const pick = (i, focus) => {
      btns.forEach((x, j) => { x.setAttribute('aria-selected', i === j); x.tabIndex = i === j ? 0 : -1; });
      panels.forEach((p, j) => { p.hidden = i !== j; if (i === j) { p.classList.remove('in'); void p.offsetWidth; p.classList.add('in'); } });
      if (focus) btns[i].focus();
    };
    btns.forEach((b, i) => {
      b.addEventListener('click', () => pick(i));
      b.addEventListener('keydown', (ev) => {
        const k = { ArrowRight: 1, ArrowLeft: -1 }[ev.key];
        if (k) { ev.preventDefault(); pick((i + k + btns.length) % btns.length, true); }
      });
    });
  });

  // marquee doubled for a seamless loop
  $$('[data-marquee]').forEach((t) => {
    const n = t.children.length;
    t.innerHTML += t.innerHTML;
    [...t.children].slice(n).forEach((c) => c.setAttribute('aria-hidden', 'true'));
  });

  // mobile menu
  const nav = $('[data-nav]'), burger = $('[data-burger]');
  if (burger) {
    const set = (open) => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); document.body.style.overflow = open ? 'hidden' : ''; };
    burger.addEventListener('click', () => set(!nav.classList.contains('open')));
    $$('.sheet a', nav).forEach((a) => a.addEventListener('click', () => set(false)));
    addEventListener('keydown', (ev) => { if (ev.key === 'Escape') set(false); });
  }

  // menu page: highlight the section in view
  const chips = $$('[data-spy] a');
  if (chips.length) {
    const spy = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) return;
      chips.forEach((c) => c.classList.toggle('on', c.hash === `#${e.target.id}`));
      const on = chips.find((c) => c.classList.contains('on'));
      on && on.parentElement.scrollTo({ left: on.offsetLeft - 20, behavior: still ? 'auto' : 'smooth' });
    }), { rootMargin: '-45% 0px -50% 0px' });
    chips.forEach((c) => { const s = $(c.hash); s && spy.observe(s); });
  }

  // gallery lightbox
  const box = $('[data-lightbox]');
  if (box) {
    const img = $('img', box), cap = $('figcaption', box), shots = $$('[data-shot]');
    let at = 0, last = null;
    const show = (i) => { at = (i + shots.length) % shots.length; const s = shots[at]; img.src = s.href; img.alt = s.dataset.alt; cap.textContent = s.dataset.alt; };
    const close = () => { box.close(); last && last.focus(); };
    shots.forEach((s, i) => s.addEventListener('click', (ev) => { ev.preventDefault(); last = s; show(i); box.showModal(); }));
    $('[data-prev]', box).addEventListener('click', () => show(at - 1));
    $('[data-next]', box).addEventListener('click', () => show(at + 1));
    $('[data-close]', box).addEventListener('click', close);
    box.addEventListener('click', (ev) => { if (ev.target === box) close(); });
    box.addEventListener('keydown', (ev) => { if (ev.key === 'ArrowRight') show(at + 1); if (ev.key === 'ArrowLeft') show(at - 1); });
  }

  // scroll-linked: nav, spin and drift
  const spin = $$('[data-spin]'), drift = $$('[data-drift]');
  let tick = false;
  const frame = () => {
    const y = scrollY, vh = innerHeight;
    nav && nav.classList.toggle('solid', y > 30);
    if (!still) {
      spin.forEach((el) => el.style.setProperty('--spin', `${(y * parseFloat(el.dataset.spin)).toFixed(1)}deg`));
      drift.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        el.style.setProperty('--drift', `${((r.top + r.height / 2 - vh / 2) * parseFloat(el.dataset.drift)).toFixed(1)}px`);
      });
    }
    tick = false;
  };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(frame); } }, { passive: true });
  frame();
})();

/* Sigdi: motion and small interactions. Plain JS, no libraries.
   Everything here is an enhancement: without JS every page reads in full. */
(() => {
  const root = document.documentElement;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  if (still) root.classList.add('still');

  /* page curtain: lifts on arrival, drops before leaving for another page */
  const curtain = $('.curtain');
  const first = !sessionStorage.getItem('sigdi-seen');
  sessionStorage.setItem('sigdi-seen', '1');
  if (curtain) {
    if (first && !still) root.classList.add('is-intro');
    requestAnimationFrame(() => setTimeout(() => root.classList.add('is-in'), first && !still ? 900 : 60));
    addEventListener('pageshow', (ev) => { if (ev.persisted) { root.classList.remove('is-out'); root.classList.add('is-in'); } });
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest('a[href]');
      if (!a || still || ev.metaKey || ev.ctrlKey || ev.shiftKey || a.target) return;
      const href = a.getAttribute('href');
      if (!/^[\w-]+\.html(#.*)?$/.test(href) || href.split('#')[0] === location.pathname.split('/').pop()) return;
      ev.preventDefault();
      root.classList.add('is-out');
      setTimeout(() => { location.href = href; }, 520);
    });
  }

  /* headings: split into words that rise from behind a mask */
  $$('[data-split]').forEach((el) => {
    const words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map((w, i) => `<span class="w" aria-hidden="true"><span style="--d:${i * 70}ms">${w}</span></span>`).join(' ');
  });

  /* reveal on arrival, once */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  $$('[data-reveal], [data-split], .banner [data-rise], .hero [data-rise]').forEach((el) => {
    if (el.closest('.hero, .banner')) return;
    io.observe(el);
  });
  // first screen plays on load
  const fold = () => $$('.hero [data-split], .hero [data-rise], .banner [data-split], .banner [data-rise]').forEach((el, i) => {
    el.style.setProperty('--i', i); el.classList.add('in');
  });
  setTimeout(fold, first && !still ? 1100 : 250);

  /* nav: solid once the page moves; overlay menu on small screens */
  const nav = $('[data-nav]');
  const burger = $('[data-burger]');
  const overlay = $('[data-overlay]');
  const setOpen = (open) => {
    burger.setAttribute('aria-expanded', open);
    root.classList.toggle('menu-open', open);
    if (open) { overlay.hidden = false; requestAnimationFrame(() => overlay.classList.add('open')); }
    else { overlay.classList.remove('open'); setTimeout(() => { overlay.hidden = true; }, 400); }
  };
  burger && burger.addEventListener('click', () => setOpen(burger.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && root.classList.contains('menu-open')) { setOpen(false); burger.focus(); } });

  /* scroll-linked work, batched per frame */
  const scrub = $$('[data-scrub]').map((el) => {
    el.innerHTML = el.textContent.trim().split(/\s+/).map((w) => `<span>${w}</span>`).join(' ');
    return { el, words: [...el.children] };
  });
  const speed = $$('[data-speed]').map((el) => ({ el, k: parseFloat(el.dataset.speed) }));
  const rail = $('[data-rail]');
  const track = $('[data-rail-track]');
  const bar = $('[data-rail-bar]');
  const tabs = $('[data-tabs]');
  const secs = $$('.msec');
  const ink = tabs && $('.tabs__ink', tabs);
  let lastTab = -1;
  const railOn = () => rail && innerWidth > 900 && !still;

  const sizeRail = () => {
    if (!rail) return;
    if (railOn()) rail.style.height = `${track.scrollWidth - innerWidth + innerHeight * 1.2}px`;
    else { rail.style.height = ''; track.style.transform = ''; }
  };

  const frame = () => {
    const y = scrollY, vh = innerHeight;
    nav && nav.classList.toggle('is-solid', y > 40);
    if (!still) {
      scrub.forEach(({ el, words }) => {
        const r = el.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
        const lit = Math.round(p * words.length);
        words.forEach((w, i) => w.classList.toggle('lit', i < lit));
      });
      speed.forEach(({ el, k }) => {
        const r = el.getBoundingClientRect();
        el.style.transform = `translate3d(0, ${((r.top + r.height / 2 - vh / 2) * k).toFixed(1)}px, 0)`;
      });
      const bg = $('.hero__bg img, .banner__bg img');
      if (bg && y < vh * 1.2) bg.style.setProperty('--py', `${(y * 0.25).toFixed(1)}px`);
    } else {
      scrub.forEach(({ words }) => words.forEach((w) => w.classList.add('lit')));
    }
    if (railOn()) {
      const r = rail.getBoundingClientRect();
      const span = rail.offsetHeight - vh;
      const p = Math.min(1, Math.max(0, -r.top / span));
      track.style.transform = `translate3d(${(-p * (track.scrollWidth - innerWidth)).toFixed(1)}px, 0, 0)`;
      bar && (bar.style.transform = `scaleX(${p})`);
    }
    if (tabs && secs.length) {
      let cur = 0;
      secs.forEach((s, i) => { if (s.getBoundingClientRect().top < vh * 0.35) cur = i; });
      if (cur !== lastTab) {
        lastTab = cur;
        const links = $$('a', tabs);
        links.forEach((a, i) => a.classList.toggle('on', i === cur));
        const a = links[cur];
        if (a && ink) {
          ink.style.transform = `translateX(${a.offsetLeft}px) scaleX(${a.offsetWidth / 100})`;
          const sc = $('.tabs__scroll', tabs);
          sc.scrollTo({ left: a.offsetLeft - sc.clientWidth / 2 + a.offsetWidth / 2, behavior: still ? 'auto' : 'smooth' });
        }
      }
    }
    ticking = false;
  };
  let ticking = false;
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', () => { sizeRail(); lastTab = -1; onScroll(); });
  addEventListener('load', () => { sizeRail(); onScroll(); });
  sizeRail(); frame();

  /* ribbon of dish names: doubled so the loop is seamless */
  $$('[data-ribbon]').forEach((t) => { t.innerHTML += t.innerHTML; });

  /* menu rows and menu list: a photo follows the pointer */
  const peek = $('.peek');
  const peekImg = peek && $('img', peek);
  if (peek && fine && !still) {
    let px = 0, py = 0, tx = 0, ty = 0, on = false;
    $$('[data-peek]').forEach((row) => {
      row.addEventListener('pointerenter', () => { peekImg.src = row.dataset.peek; peek.classList.add('on'); on = true; });
      row.addEventListener('pointerleave', () => { peek.classList.remove('on'); on = false; });
    });
    addEventListener('pointermove', (ev) => { tx = ev.clientX; ty = ev.clientY; });
    const follow = () => {
      px += (tx - px) * 0.16; py += (ty - py) * 0.16;
      if (on) peek.style.transform = `translate3d(${px + 28}px, ${py - 110}px, 0) rotate(${((tx - px) * 0.04).toFixed(2)}deg)`;
      requestAnimationFrame(follow);
    };
    follow();
  }

  /* magnetic buttons */
  if (fine && !still) {
    $$('[data-magnetic]').forEach((b) => {
      b.addEventListener('pointermove', (ev) => {
        const r = b.getBoundingClientRect();
        b.style.transform = `translate(${(ev.clientX - r.left - r.width / 2) * 0.18}px, ${(ev.clientY - r.top - r.height / 2) * 0.28}px)`;
      });
      b.addEventListener('pointerleave', () => { b.style.transform = ''; });
    });
  }

  /* gallery lightbox */
  const dlg = $('[data-lightbox-dialog]');
  if (dlg) {
    $$('[data-lightbox]').forEach((btn) => btn.addEventListener('click', () => {
      $('img', dlg).src = btn.dataset.lightbox; $('img', dlg).alt = btn.dataset.cap; $('p', dlg).textContent = btn.dataset.cap;
      dlg.showModal();
    }));
    $('.lightbox__close', dlg).addEventListener('click', () => dlg.close());
    dlg.addEventListener('click', (ev) => { if (ev.target === dlg) dlg.close(); });
  }

  /* embers rising off the charcoal, behind the hero text */
  const cv = $('[data-sparks]');
  if (cv && !still) {
    const ctx = cv.getContext('2d');
    let w, h, dpr, parts = [], run = true;
    const size = () => { dpr = Math.min(devicePixelRatio || 1, 2); w = cv.clientWidth; h = cv.clientHeight; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
    const spawn = () => ({ x: Math.random() * w, y: h + 10, r: 0.6 + Math.random() * 1.8, vy: 0.35 + Math.random() * 1.1, vx: (Math.random() - 0.5) * 0.4, life: 0, max: 220 + Math.random() * 260, ph: Math.random() * 6.3 });
    size(); addEventListener('resize', size);
    const count = Math.min(90, Math.round(w / 14));
    for (let i = 0; i < count; i++) { const p = spawn(); p.y = Math.random() * h; p.life = Math.random() * p.max; parts.push(p); }
    new IntersectionObserver(([en]) => { run = en.isIntersecting; if (run) tick(); }).observe(cv);
    const tick = () => {
      if (!run) return;
      ctx.clearRect(0, 0, w, h);
      ctx.globalCompositeOperation = 'lighter';
      parts.forEach((p, i) => {
        p.life++; p.y -= p.vy; p.x += p.vx + Math.sin((p.life + p.ph * 40) / 40) * 0.35;
        const t = p.life / p.max, a = Math.max(0, (t < 0.1 ? t * 10 : 1 - t)) * 0.9;
        const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
        g.addColorStop(0, `rgba(255,190,110,${a})`); g.addColorStop(0.4, `rgba(240,128,16,${a * 0.6})`); g.addColorStop(1, 'rgba(240,128,16,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 4, 0, 6.3); ctx.fill();
        if (p.life > p.max || p.y < -20) parts[i] = spawn();
      });
      requestAnimationFrame(tick);
    };
    tick();
  }
})();

const nav = document.getElementById('nav');
const heroBg = document.getElementById('heroBg');

// Hero background image (data-bg থেকে)
if (heroBg && heroBg.dataset.bg) {
  heroBg.style.backgroundImage = `url('${heroBg.dataset.bg}')`;
}

// Stagger delay (data-delay থেকে)
document.querySelectorAll('[data-delay]').forEach(el => {
  el.style.setProperty('--d', (el.dataset.delay * 150) + 'ms');
});

// Navbar blur + hero parallax
window.addEventListener('scroll', () => {
  nav.classList.toggle('scrolled', scrollY > 60);
  if (heroBg && scrollY < innerHeight) {
    heroBg.style.transform = `translateY(${scrollY * 0.35}px)`;
  }
}, { passive: true });

// Mobile menu
const burger = document.getElementById('burger');
const links = document.getElementById('links');
if (burger && links) {
  burger.addEventListener('click', () => {
    burger.classList.toggle('open');
    links.classList.toggle('open');
  });
  links.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    burger.classList.remove('open');
    links.classList.remove('open');
  }));
}

// Scroll reveal
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('show');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.15 });
document.querySelectorAll('.reveal,.reveal-left,.reveal-right').forEach(el => io.observe(el));

// Counter animation
const counterIO = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    const to = +el.dataset.to;
    const t0 = performance.now();
    const dur = 2000;
    const tick = (now) => {
      const p = Math.min((now - t0) / dur, 1);
      el.textContent = Math.floor((1 - Math.pow(1 - p, 3)) * to).toLocaleString();
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    counterIO.unobserve(el);
  });
}, { threshold: 0.6 });
document.querySelectorAll('.count').forEach(el => counterIO.observe(el));
// Menu filter + search
const menuGrid = document.getElementById('menuGrid');
if (menuGrid) {
  const cards = [...menuGrid.querySelectorAll('.m-card')];
  const tabs = document.querySelectorAll('#menuTabs .tab');
  const search = document.getElementById('menuSearch');
  const empty = document.getElementById('menuEmpty');
  let activeCat = 'all';

  const apply = () => {
    const q = search.value.trim().toLowerCase();
    let shown = 0;
    cards.forEach(c => {
      const ok = (activeCat === 'all' || c.dataset.cat === activeCat) && c.dataset.name.includes(q);
      c.hidden = !ok;
      if (ok) shown++;
    });
    empty.hidden = shown !== 0;
  };

  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => x.classList.remove('active'));
    t.classList.add('active');
    activeCat = t.dataset.cat;
    apply();
  }));
  search.addEventListener('input', apply);
}
// Triggers .is-revealed on .fx-unmask and applies subtle <= 8% GPU parallax on [data-parallax].
(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const unmasks = document.querySelectorAll('.fx-unmask');

  if (reduced) {
    unmasks.forEach((el) => el.classList.add('is-revealed'));
    return;
  }

  if (unmasks.length) {
    const io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-revealed');
            io.unobserve(entry.target);
          }
        }
      },
      { threshold: 0.18 }
    );
    unmasks.forEach((el) => io.observe(el));
  }

  const items = Array.from(document.querySelectorAll('[data-parallax]'));
  if (!items.length || window.matchMedia('(max-width: 860px)').matches) return;

  let ticking = false;
  const update = () => {
    const vh = window.innerHeight;
    for (const el of items) {
      const rect = el.getBoundingClientRect();
      if (rect.bottom < 0 || rect.top > vh) continue;
      const progress = (rect.top + rect.height / 2 - vh / 2) / vh;
      const speed = Math.min(0.08, Math.max(-0.08, parseFloat(el.dataset.parallax) || 0.05));
      const y = (progress * rect.height * speed).toFixed(2);
      el.style.transform = `translate3d(0, ${y}px, 0)`;
    }
    ticking = false;
  };

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  }, { passive: true });
})();

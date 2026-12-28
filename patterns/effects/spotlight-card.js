// Updates --mx and --my on .fx-spotlight cards using rAF throttling (desktop pointer only).
(() => {
  if (
    window.matchMedia('(hover: none)').matches ||
    window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) return;

  document.querySelectorAll('.fx-spotlight').forEach((card) => {
    let rafId = 0;
    let lastX = 0;
    let lastY = 0;

    card.addEventListener('pointermove', (e) => {
      const rect = card.getBoundingClientRect();
      lastX = e.clientX - rect.left;
      lastY = e.clientY - rect.top;
      if (rafId) return;
      rafId = requestAnimationFrame(() => {
        card.style.setProperty('--mx', `${lastX}px`);
        card.style.setProperty('--my', `${lastY}px`);
        rafId = 0;
      });
    }, { passive: true });
  });
})();

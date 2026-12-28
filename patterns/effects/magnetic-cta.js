// Gentle magnetic pull for a single primary CTA ([data-magnetic]). Max 7px travel.
(() => {
  if (
    window.matchMedia('(hover: none)').matches ||
    window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) return;

  const MAX_PULL = 7;

  document.querySelectorAll('[data-magnetic]').forEach((el) => {
    el.style.willChange = 'transform';

    el.addEventListener('pointermove', (e) => {
      const rect = el.getBoundingClientRect();
      const relX = (e.clientX - rect.left) / rect.width - 0.5;
      const relY = (e.clientY - rect.top) / rect.height - 0.5;
      const tx = (relX * 2 * MAX_PULL).toFixed(2);
      const ty = (relY * 2 * MAX_PULL).toFixed(2);
      el.style.transition = 'transform 120ms cubic-bezier(0.16, 1, 0.3, 1)';
      el.style.transform = `translate3d(${tx}px, ${ty}px, 0)`;
    }, { passive: true });

    el.addEventListener('pointerleave', () => {
      el.style.transition = 'transform 420ms cubic-bezier(0.16, 1, 0.3, 1)';
      el.style.transform = 'translate3d(0, 0, 0)';
    });
  });
})();

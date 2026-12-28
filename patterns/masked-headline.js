// Triggers .is-visible on .masked-headline elements when entering the viewport.
(() => {
  const headlines = document.querySelectorAll('.masked-headline');
  if (!headlines.length) return;

  headlines.forEach((el) => {
    el.querySelectorAll('.masked-line').forEach((line, idx) => {
      line.style.setProperty('--line-index', String(idx));
    });
  });

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    headlines.forEach((el) => el.classList.add('is-visible'));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      }
    },
    { threshold: 0.2 }
  );

  headlines.forEach((el) => observer.observe(el));
})();

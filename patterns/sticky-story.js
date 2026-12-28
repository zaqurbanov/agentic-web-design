// Syncs .sticky-story__step elements with matching .sticky-story__slide panels via data-step.
(() => {
  document.querySelectorAll('.sticky-story').forEach((story) => {
    const steps = Array.from(story.querySelectorAll('.sticky-story__step'));
    const slides = Array.from(story.querySelectorAll('.sticky-story__slide'));
    if (!steps.length || !slides.length) return;

    const activate = (index) => {
      steps.forEach((s, i) => s.classList.toggle('is-active', i === index));
      slides.forEach((sl, i) => sl.classList.toggle('is-active', i === index));
    };

    activate(0);

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            const idx = steps.indexOf(entry.target);
            if (idx >= 0) activate(idx);
          }
        }
      },
      { rootMargin: '-35% 0px -45% 0px', threshold: 0 }
    );

    steps.forEach((step) => observer.observe(step));
  });
})();

// Supports Tier 1 (WebP frame-sequence <canvas>), Tier 2 continuous scroll, and Tier 2 Single-Scroll Cinema (1 wheel/swipe = 1 directional wipe act).
// Works in plain <script src="..."> tags, respects prefers-reduced-motion: reduce, and stays 60fps via rAF.
(() => {
  function initSingleScrollCinema({
    stageSelector = '[data-cinema-stage]',
    frameSelector = '.cinema-frame',
    beatSelector = '.beat',
    nextSectionSelector = '#menyu',
    skipCueSelector = '#scroll-cue',
    lockMs = 720,
    onActChange = null,
  } = {}) {
    const stage = document.querySelector(stageSelector);
    const nextSection = document.querySelector(nextSectionSelector);
    if (!stage) return;

    const frames = Array.from(stage.querySelectorAll(frameSelector));
    const beats = Array.from(stage.querySelectorAll(beatSelector));
    const skipCue = document.querySelector(skipCueSelector);
    if (!frames.length) return;

    let current = 0;
    let locked = false;

    const goToAct = (next) => {
      if (next === current || next < 0 || next >= frames.length) return;
      const dir = next > current ? 1 : -1;
      const prev = current;

      frames.forEach((f) => f.classList.remove('is-prev', 'from-top'));
      frames[prev].classList.remove('is-active');
      frames[prev].classList.add('is-prev');

      if (dir < 0) {
        frames[next].classList.add('from-top');
        frames[next].getBoundingClientRect();
      }
      frames[next].classList.remove('from-top');
      frames[next].classList.add('is-active');

      beats.forEach((b, i) => b.classList.toggle('is-active', i === next));
      current = next;
      if (typeof onActChange === 'function') onActChange(next, frames.length);

      locked = true;
      setTimeout(() => { locked = false; }, lockMs);
    };

    const step = (dir) => {
      if (locked) return;
      if (dir > 0) {
        if (current < frames.length - 1) {
          goToAct(current + 1);
        } else if (nextSection) {
          locked = true;
          nextSection.scrollIntoView({ behavior: 'smooth' });
          setTimeout(() => { locked = false; }, lockMs);
        }
      } else if (dir < 0 && current > 0) {
        goToAct(current - 1);
      }
    };

    window.addEventListener('wheel', (e) => {
      if (window.scrollY >= 16 || Math.abs(e.deltaY) < 12) return;
      if (e.deltaY > 0 || (e.deltaY < 0 && current > 0)) {
        e.preventDefault();
        step(e.deltaY > 0 ? 1 : -1);
      }
    }, { passive: false });

    let touchStartY = 0;
    stage.addEventListener('touchstart', (e) => { touchStartY = e.touches[0].clientY; }, { passive: true });
    stage.addEventListener('touchend', (e) => {
      const dy = touchStartY - e.changedTouches[0].clientY;
      if (Math.abs(dy) >= 36) step(dy > 0 ? 1 : -1);
    }, { passive: true });

    document.addEventListener('keydown', (e) => {
      if (window.scrollY >= 16) return;
      if (e.key === 'ArrowDown' || e.key === 'PageDown') { e.preventDefault(); step(1); }
      if (e.key === 'ArrowUp' || e.key === 'PageUp') { e.preventDefault(); step(-1); }
    });

    // Mouse icon jumps directly to the menu/conversion section on click
    if (skipCue && nextSection) {
      skipCue.addEventListener('click', () => nextSection.scrollIntoView({ behavior: 'smooth' }));
    }

    return { goToAct, step };
  }

  function initKeyframeStory(sectionSelector = '[data-story-stage]') {
    const section = document.querySelector(sectionSelector);
    if (!section) return;

    const frames = Array.from(section.querySelectorAll('[data-story-frame]'));
    const beats = Array.from(section.querySelectorAll('[data-story-beat]'));
    const progressBar = section.querySelector('[data-story-progress]');
    if (!frames.length) return;

    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let activeIndex = -1;

    const setAct = (idx) => {
      if (idx === activeIndex) return;
      activeIndex = idx;
      frames.forEach((f, i) => f.classList.toggle('is-active', i === idx));
      beats.forEach((b, i) => b.classList.toggle('is-active', i === idx));
    };

    setAct(0);
    if (reduced) return;

    let ticking = false;
    const onScroll = () => {
      const rect = section.getBoundingClientRect();
      const scrollable = Math.max(1, section.offsetHeight - window.innerHeight);
      const progress = Math.min(1, Math.max(0, -rect.top / scrollable));
      if (progressBar) progressBar.style.transform = `scaleX(${progress.toFixed(4)})`;
      const idx = Math.min(frames.length - 1, Math.floor(progress * frames.length));
      setAct(idx);
      ticking = false;
    };

    window.addEventListener('scroll', () => {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(onScroll);
      }
    }, { passive: true });
  }

  async function initCanvasFrameStory({ sectionSelector, canvasSelector, manifestUrl, basePath }) {
    const section = document.querySelector(sectionSelector);
    const canvas = document.querySelector(canvasSelector);
    if (!section || !canvas) return;

    const ctx = canvas.getContext('2d');
    const res = await fetch(manifestUrl);
    const manifest = await res.json();
    const images = new Array(manifest.frameCount);
    let currentFrame = 0;

    const drawFrame = (index) => {
      const img = images[index];
      if (!img || !img.complete) return;
      const cw = canvas.width;
      const ch = canvas.height;
      const scale = Math.max(cw / img.naturalWidth, ch / img.naturalHeight);
      const dw = img.naturalWidth * scale;
      const dh = img.naturalHeight * scale;
      ctx.clearRect(0, 0, cw, ch);
      ctx.drawImage(img, (cw - dw) / 2, (ch - dh) / 2, dw, dh);
    };

    manifest.frames.forEach((name, i) => {
      const img = new Image();
      img.src = `${basePath.replace(/\/$/, '')}/${name}`;
      if (i === 0) img.onload = () => drawFrame(0);
      images[i] = img;
    });

    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    let ticking = false;
    const update = () => {
      const rect = section.getBoundingClientRect();
      const scrollable = Math.max(1, section.offsetHeight - window.innerHeight);
      const progress = Math.min(1, Math.max(0, -rect.top / scrollable));
      const idx = Math.min(manifest.frameCount - 1, Math.floor(progress * manifest.frameCount));
      if (idx !== currentFrame) {
        currentFrame = idx;
        drawFrame(idx);
      }
      ticking = false;
    };

    window.addEventListener('scroll', () => {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(update);
      }
    }, { passive: true });
  }

  window.StoryStage = { initSingleScrollCinema, initKeyframeStory, initCanvasFrameStory };
})();

// Supports BOTH Tier 1 (WebP frame-sequence <canvas> scrubbing) and Tier 2 (Fixed-Camera Keyframe Morph).
// Works in plain <script src="..."> tags, respects prefers-reduced-motion: reduce, and stays 60fps via rAF.
(() => {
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

  window.StoryStage = { initKeyframeStory, initCanvasFrameStory };
})();

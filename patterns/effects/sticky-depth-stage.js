/**
 * sticky-depth-stage.js — Scroll-scrubbed multi-plane depth choreography.
 * Works in plain <script src="..."> tags, stays 60fps via rAF, and respects prefers-reduced-motion.
 */
(() => {
  function initStickyDepthStage(config = {}) {
    const {
      track,
      bgEl,
      coreEl,
      leftWingEl,
      rightWingEl,
      progressEl,
      stepPills = [],
      onProgress = null,
      bgStartScale = 1.26,
      bgEndScale = 1.0,
      maxSpreadPx = 340
    } = config;

    if (!track) return () => {};
    const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let rafId = 0;

    const clamp01 = (v) => Math.max(0, Math.min(1, v));

    function update() {
      const vh = window.innerHeight || 800;
      const rect = track.getBoundingClientRect();
      const scrollable = Math.max(1, track.offsetHeight - vh);
      const p = reduced ? 1 : clamp01(-rect.top / scrollable);

      if (bgEl) {
        const s = bgStartScale - p * (bgStartScale - bgEndScale);
        bgEl.style.transform = `scale(${s.toFixed(4)})`;
      }

      if (coreEl && !reduced) {
        const cs = 0.92 + p * 0.08;
        coreEl.style.transform = `scale(${cs.toFixed(4)}) translateY(${((0.5 - p) * 18).toFixed(1)}px)`;
      }

      const isDesktop = window.innerWidth > 900;
      const pLeft = reduced ? 1 : clamp01((p - 0.1) / 0.55);
      const pRight = reduced ? 1 : clamp01((p - 0.25) / 0.55);
      const spread = Math.min(maxSpreadPx, window.innerWidth * 0.28);

      if (leftWingEl) {
        leftWingEl.style.opacity = String(pLeft.toFixed(3));
        leftWingEl.style.transform = isDesktop
          ? `translate(calc(-50% - ${(pLeft * spread).toFixed(1)}px), calc(-50% - ${(pLeft * 34).toFixed(1)}px)) rotate(${(-pLeft * 3.5).toFixed(2)}deg) scale(${(0.86 + pLeft * 0.14).toFixed(3)})`
          : `translate(-50%, calc(-50% - ${(pLeft * 135).toFixed(1)}px)) scale(${(0.9 + pLeft * 0.1).toFixed(3)})`;
      }

      if (rightWingEl) {
        rightWingEl.style.opacity = String(pRight.toFixed(3));
        rightWingEl.style.transform = isDesktop
          ? `translate(calc(-50% + ${(pRight * spread).toFixed(1)}px), calc(-50% + ${(pRight * 34).toFixed(1)}px)) rotate(${(pRight * 3.5).toFixed(2)}deg) scale(${(0.86 + pRight * 0.14).toFixed(3)})`
          : `translate(-50%, calc(-50% + ${(pRight * 135).toFixed(1)}px)) scale(${(0.9 + pRight * 0.1).toFixed(3)})`;
      }

      if (progressEl) {
        progressEl.style.transform = `scaleX(${p.toFixed(4)})`;
      }

      const stepIndex = p < 0.34 ? 0 : p < 0.72 ? 1 : 2;
      stepPills.forEach((pill, idx) => pill.classList.toggle('is-active', idx === stepIndex));

      if (typeof onProgress === 'function') onProgress(p, stepIndex);
      rafId = requestAnimationFrame(update);
    }

    stepPills.forEach((pill) => {
      pill.addEventListener('click', () => {
        const frac = parseFloat(pill.getAttribute('data-layer-jump') || '0');
        const vh = window.innerHeight || 800;
        const top = track.getBoundingClientRect().top + window.scrollY + (track.offsetHeight - vh) * frac;
        window.scrollTo({ top, behavior: reduced ? 'auto' : 'smooth' });
      });
    });

    rafId = requestAnimationFrame(update);
    return () => cancelAnimationFrame(rafId);
  }

  window.initStickyDepthStage = initStickyDepthStage;
})();

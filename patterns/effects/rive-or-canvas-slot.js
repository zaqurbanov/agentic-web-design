/**
 * rive-or-canvas-slot.js — Drop-in Rive (.riv) state-machine slot with Canvas fallback.
 *
 * Uses the exact same input contract (`progress`, `stateIndex`, `isHovered`) whether
 * a real `.riv` file is present or the lightweight procedural Canvas fallback runs.
 * Drop `assets/rive/<name>.riv` into place later with zero layout or code rewrites.
 */
(() => {
  function initRiveOrCanvasSlot(config = {}) {
    const {
      canvas,
      rivUrl = '',
      stateMachine = 'MainMachine',
      accentColor = '#8051FF',
      secondaryColor = '#FF1A8C',
      inkColor = '#E4E2D8',
      initialState = 0
    } = config;

    if (!canvas) return null;
    const state = { progress: 0, stateIndex: initialState, isHovered: false };
    let rivInstance = null;
    let rafId = 0;

    function syncInputs() {
      if (!rivInstance || !rivInstance.stateMachineInputs) return;
      try {
        const inputs = rivInstance.stateMachineInputs(stateMachine) || [];
        inputs.forEach((inp) => {
          if (inp.name === 'progress') inp.value = state.progress;
          if (inp.name === 'stateIndex') inp.value = state.stateIndex;
          if (inp.name === 'isHovered') inp.value = state.isHovered;
        });
      } catch (_) {}
    }

    function startFallbackCanvas() {
      const ctx = canvas.getContext('2d');
      if (!ctx) return;
      const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      let t = 0;

      function resize() {
        const r = canvas.getBoundingClientRect();
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = Math.max(120, Math.floor(r.width * dpr));
        canvas.height = Math.max(90, Math.floor(r.height * dpr));
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }
      resize();
      window.addEventListener('resize', resize);

      function draw() {
        const r = canvas.getBoundingClientRect();
        const w = r.width || 320;
        const h = r.height || 240;
        t += reduced ? 0 : (state.isHovered ? 0.032 : 0.015);
        ctx.clearRect(0, 0, w, h);

        const cx = w * 0.5;
        const cy = h * 0.5;
        const sep = 12 + state.progress * 32;
        const active = state.stateIndex % 3;

        [
          { y: sep, color: inkColor, alpha: 0.42 },
          { y: 0, color: accentColor, alpha: 0.78 },
          { y: -sep, color: secondaryColor, alpha: 0.78 }
        ].forEach((p, idx) => {
          const rw = Math.min(w * 0.36, 128) * (idx === active ? 1.07 : 1.0);
          const rh = rw * 0.46;
          const py = cy + p.y + Math.sin(t + idx) * 3;
          ctx.beginPath();
          ctx.moveTo(cx, py - rh);
          ctx.lineTo(cx + rw, py);
          ctx.lineTo(cx, py + rh);
          ctx.lineTo(cx - rw, py);
          ctx.closePath();
          ctx.strokeStyle = p.color;
          ctx.globalAlpha = p.alpha;
          ctx.lineWidth = idx === active ? 1.8 : 1.1;
          ctx.stroke();
        });
        ctx.globalAlpha = 1;
        rafId = requestAnimationFrame(draw);
      }
      rafId = requestAnimationFrame(draw);
    }

    canvas.addEventListener('pointerenter', () => { state.isHovered = true; syncInputs(); });
    canvas.addEventListener('pointerleave', () => { state.isHovered = false; syncInputs(); });

    if (rivUrl && window.rive && window.rive.Rive) {
      try {
        rivInstance = new window.rive.Rive({
          src: rivUrl,
          canvas,
          stateMachines: stateMachine,
          autoplay: true,
          onLoad: () => syncInputs(),
          onLoadError: () => startFallbackCanvas()
        });
      } catch (_) {
        startFallbackCanvas();
      }
    } else {
      startFallbackCanvas();
    }

    return {
      setProgress(v) { state.progress = Math.max(0, Math.min(1, v)); syncInputs(); },
      setState(idx) { state.stateIndex = idx; syncInputs(); },
      destroy() {
        cancelAnimationFrame(rafId);
        if (rivInstance && rivInstance.cleanup) rivInstance.cleanup();
      }
    };
  }

  window.initRiveOrCanvasSlot = initRiveOrCanvasSlot;
})();

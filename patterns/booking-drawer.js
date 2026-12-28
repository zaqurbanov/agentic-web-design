// Accessible booking drawer controller with Escape close, backdrop close, time-slot selection, and guest stepper.
(() => {
  const drawer = document.querySelector('[data-booking-drawer]');
  const backdrop = document.querySelector('[data-drawer-backdrop]');
  if (!drawer || !backdrop) return;

  const openers = document.querySelectorAll('[data-open-booking]');
  const closers = drawer.querySelectorAll('[data-close-booking]');
  const slotBtns = drawer.querySelectorAll('.slot-btn');
  const guestValue = drawer.querySelector('[data-guest-value]');
  const guestDec = drawer.querySelector('[data-guest-dec]');
  const guestInc = drawer.querySelector('[data-guest-inc]');
  const summaryEl = drawer.querySelector('[data-booking-summary]');

  let lastTrigger = null;
  let guests = 2;
  let selectedSlot = slotBtns[0]?.textContent?.trim() || '';

  const updateSummary = () => {
    if (guestValue) guestValue.textContent = String(guests);
    if (summaryEl) {
      summaryEl.textContent = selectedSlot
        ? `${guests} qonaq · ${selectedSlot}`
        : `${guests} qonaq`;
    }
  };

  const open = (trigger) => {
    lastTrigger = trigger || null;
    drawer.classList.add('is-open');
    backdrop.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    const focusTarget = drawer.querySelector('[data-close-booking]');
    if (focusTarget) focusTarget.focus();
  };

  const close = () => {
    drawer.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (lastTrigger) lastTrigger.focus();
  };

  openers.forEach((btn) => btn.addEventListener('click', (e) => {
    e.preventDefault();
    open(btn);
  }));
  closers.forEach((btn) => btn.addEventListener('click', close));
  backdrop.addEventListener('click', close);

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) close();
  });

  slotBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      slotBtns.forEach((b) => b.setAttribute('aria-pressed', 'false'));
      btn.setAttribute('aria-pressed', 'true');
      selectedSlot = btn.textContent.trim();
      updateSummary();
    });
  });

  guestDec?.addEventListener('click', () => {
    guests = Math.max(1, guests - 1);
    updateSummary();
  });

  guestInc?.addEventListener('click', () => {
    guests = Math.min(12, guests + 1);
    updateSummary();
  });

  updateSummary();
})();

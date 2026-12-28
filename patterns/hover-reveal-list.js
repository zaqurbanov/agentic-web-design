// Positions the hover preview opposite the cursor so it never covers the text being read.
(() => {
  if (window.matchMedia('(hover: none)').matches) return;

  const lists = document.querySelectorAll('.hover-list');
  lists.forEach((list) => {
    const preview = list.querySelector('.hover-list__preview');
    if (!preview) return;

    list.querySelectorAll('.hover-list__item[data-preview]').forEach((item) => {
      const show = (e) => {
        preview.src = item.dataset.preview;
        preview.classList.add('is-visible');
        position(e);
      };
      const position = (e) => {
        const vw = window.innerWidth;
        const offsetX = e.clientX < vw * 0.55 ? e.clientX + 180 : e.clientX - 180;
        preview.style.left = `${Math.max(130, Math.min(vw - 130, offsetX))}px`;
        preview.style.top = `${e.clientY}px`;
      };
      const hide = () => preview.classList.remove('is-visible');

      item.addEventListener('pointerenter', show);
      item.addEventListener('pointermove', position);
      item.addEventListener('pointerleave', hide);
    });
  });
})();

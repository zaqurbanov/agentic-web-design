/**
 * adaptive-nav-theme.js — Automatic dark/light navigation chrome switching.
 * Works in plain <script src="..."> tags; inspired by Shopify Editions Winter '26.
 *
 * Usage:
 *   Add `data-nav-theme="dark"` or `data-nav-theme="light"` to each `<section id="...">`.
 *   Call `window.initAdaptiveNavTheme()` once on DOMContentLoaded.
 */
(() => {
  function initAdaptiveNavTheme(options = {}) {
    const {
      sectionSelector = 'section[data-nav-theme]',
      navLinkAttr = 'data-nav-link',
      railAttr = 'data-rail',
      rootMargin = '-42% 0px -48% 0px',
      onChange = null
    } = options;

    const sections = document.querySelectorAll(sectionSelector);
    if (!sections.length) return () => {};

    const navLinks = document.querySelectorAll(`[${navLinkAttr}]`);
    const railItems = document.querySelectorAll(`[${railAttr}]`);

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const theme = entry.target.getAttribute('data-nav-theme') || 'dark';
          const id = entry.target.id || '';
          document.body.setAttribute('data-active-theme', theme);

          navLinks.forEach((el) => {
            el.classList.toggle('is-active', el.getAttribute(navLinkAttr) === id);
          });
          railItems.forEach((el) => {
            el.classList.toggle('is-active', el.getAttribute(railAttr) === id);
          });

          if (typeof onChange === 'function') {
            onChange({ theme, id, element: entry.target });
          }
        });
      },
      { rootMargin, threshold: 0 }
    );

    sections.forEach((sec) => observer.observe(sec));
    return () => observer.disconnect();
  }

  window.initAdaptiveNavTheme = initAdaptiveNavTheme;
})();

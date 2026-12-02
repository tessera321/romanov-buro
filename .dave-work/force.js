async () => {
  const el = document.getElementById('lazy-media');
  if (el && !window.__forced) {
    const RealIO = window.IntersectionObserver;
    window.IntersectionObserver = function (cb) { this.observe = t => cb([{ isIntersecting: true, target: t }]); this.unobserve = () => {}; };
    (0, eval)(el.textContent);
    window.IntersectionObserver = RealIO;
    window.__forced = 1;
  }
  return document.querySelectorAll('[data-bg]').length;
}

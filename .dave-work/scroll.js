async () => {
  const H = () => document.documentElement.scrollHeight;
  for (let y = 0; y < H(); y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); }
  await new Promise(r => setTimeout(r, 800));
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 6000); })));
  const left = [...document.querySelectorAll('[data-bg]')].map(e => e.className + ' vis=' + (e.offsetParent !== null));
  const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map(i => i.getAttribute('src'));
  const lazyLeft = [...document.querySelectorAll('img[loading=lazy]')].filter(i => !i.complete || !i.naturalWidth).map(i => (i.currentSrc || i.src).split('/').slice(-2).join('/') + ' vis=' + (i.offsetParent !== null));
  window.scrollTo(0, 0);
  return { left, broken, lazyLeft: lazyLeft.slice(0, 20), lazyLeftN: lazyLeft.length };
}

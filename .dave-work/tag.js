async () => {
  document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
  document.querySelectorAll('[data-bg]').forEach(e => { e.style.backgroundImage = 'url(' + e.dataset.bg + ')'; });
  document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  window.__lmReady = true;
  document.querySelectorAll('video').forEach(v => { try { v.pause(); v.removeAttribute('autoplay'); v.preload = 'none'; } catch (e) {} });
  document.querySelectorAll('.hdr,.mobile-bar').forEach(h => { h.style.visibility = 'hidden'; });
  const tops = [...document.querySelectorAll('body section, body footer, body .cs-hero, body .hero7')]
    .filter(el => !el.parentElement.closest('section, footer'))
    .filter(el => { const r = el.getBoundingClientRect(); return r.height > 20 && getComputedStyle(el).display !== 'none'; });
  document.querySelectorAll('[data-shot]').forEach(e => e.removeAttribute('data-shot'));
  tops.forEach((el, i) => el.setAttribute('data-shot', String(i + 1)));
  const H = document.documentElement.scrollHeight;
  for (let y = 0; y < H; y += 900) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); }
  window.scrollTo(0, 0);
  return tops.length;
}

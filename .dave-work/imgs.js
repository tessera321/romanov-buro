async () => {
  // Замер всех <img>: ширина на экране при текущей ширине окна. Хранит в localStorage по странице.
  document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 6000); })));
  await new Promise(r => setTimeout(r, 300));
  const res = [...document.querySelectorAll('img')].map((i, k) => {
    const r = i.getBoundingClientRect();
    return [k, i.getAttribute('src'), i.naturalWidth, i.naturalHeight, Math.round(r.width), Math.round(r.height)];
  });
  const key = 'img:' + location.pathname + ':' + innerWidth;
  localStorage.setItem(key, JSON.stringify(res));
  return [key, res.length];
}

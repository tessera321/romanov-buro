async (mode) => {
  if (!document.getElementById('__stab')) {
    const s = document.createElement('style'); s.id = '__stab';
    s.textContent = '*,*::before,*::after{animation:none!important;transition:none!important}';
    document.head.appendChild(s);
    document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
  }
  document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 5000); })));
  window.scrollTo(0, 0);
  await new Promise(r => setTimeout(r, 300));
  const skip = new Set(['STYLE', 'SCRIPT', 'LINK', 'META', 'TITLE', 'NOSCRIPT', 'HEAD']);
  const els = [...document.querySelectorAll('body *')].filter(e => !skip.has(e.tagName) && !e.closest('ymaps') && !(e.parentElement && e.parentElement.closest('.leaflet-container')) && e.id !== '__stab');
  const h = str => { let x = 2166136261; for (let i = 0; i < str.length; i++) { x ^= str.charCodeAt(i); x = Math.imul(x, 16777619); } return (x >>> 0).toString(36); };
  const props = [...getComputedStyle(document.body)].filter(p => !p.startsWith('--'));
  const acc = {};
  const sig = (cs, tag) => { let o = ''; for (const p of props) { const v = cs.getPropertyValue(p); o += v + ';'; acc[tag + p] = (acc[tag + p] || '') + v + '|'; } return o; };
  const out = els.map(e => {
    let s = e.tagName + sig(getComputedStyle(e), '');
    for (const ps of ['::before', '::after']) { const c = getComputedStyle(e, ps); if (c.content !== 'none' && c.content !== 'normal') s += ps + sig(c, ps); }
    return h(s);
  });
  const ph = {}; for (const k in acc) ph[k] = h(acc[k]);
  const key = 'cmp:' + location.pathname + ':' + innerWidth;
  if (mode === 'b') { localStorage.setItem(key, out.join(',')); localStorage.setItem(key + ':p', JSON.stringify(ph)); return [key, out.length]; }
  const before = (localStorage.getItem(key) || '').split(',');
  const bp = JSON.parse(localStorage.getItem(key + ':p') || '{}');
  const pd = Object.keys({ ...bp, ...ph }).filter(k => bp[k] !== ph[k]);
  if (before.length !== out.length) return [key, 'count differs', before.length, out.length];
  const diffs = [];
  out.forEach((v, i) => { if (v !== before[i] && !els[i].closest('#mapSvg')) { const e = els[i]; diffs.push(i + ' ' + e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/).join('.') : '')); } });
  return [key, out.length, diffs.length, 'props: ' + pd.join(' '), diffs.slice(0, 15)];
}

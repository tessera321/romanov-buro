async (mode, pages, widths) => {
  const res = [];
  const h = str => { let x = 2166136261; for (let i = 0; i < str.length; i++) { x ^= str.charCodeAt(i); x = Math.imul(x, 16777619); } return (x >>> 0).toString(36); };
  for (const page of pages) for (const w of widths) {
    const fr = document.createElement('iframe');
    fr.style.cssText = `position:fixed;left:0;top:0;width:${w}px;height:${w < 600 ? 844 : 900}px;border:0;opacity:0;pointer-events:none;z-index:-1`;
    document.body.appendChild(fr);
    await new Promise(r => { fr.onload = r; fr.src = '/' + page + '?cmp=' + Date.now(); });
    await new Promise(r => setTimeout(r, 1500));
    const win = fr.contentWindow, doc = fr.contentDocument;
    const s = doc.createElement('style'); s.id = '__stab';
    s.textContent = '*,*::before,*::after{animation:none!important;transition:none!important}';
    doc.head.appendChild(s);
    doc.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
    await new Promise(r => setTimeout(r, 300));
    const skip = new Set(['STYLE', 'SCRIPT', 'LINK', 'META', 'TITLE', 'NOSCRIPT', 'HEAD']);
    const els = [...doc.querySelectorAll('body *')].filter(e => !skip.has(e.tagName) && !e.closest('ymaps'));
    const sig = cs => { let o = ''; for (let i = 0; i < cs.length; i++) o += cs.getPropertyValue(cs[i]) + ';'; return o; };
    const out = els.map(e => {
      let t = e.tagName + sig(win.getComputedStyle(e));
      for (const ps of ['::before', '::after']) { const c = win.getComputedStyle(e, ps); if (c.content !== 'none' && c.content !== 'normal') t += ps + sig(c); }
      return h(t);
    });
    const key = 'cmp:' + page + ':' + w;
    if (mode === 'b') { localStorage.setItem(key, out.join(',')); res.push(key + ' ' + out.length); }
    else {
      const before = (localStorage.getItem(key) || '').split(',');
      if (before.length !== out.length) res.push(key + ' COUNT ' + before.length + '→' + out.length);
      else {
        const diffs = [];
        out.forEach((v, i) => { if (v !== before[i]) { const e = els[i]; diffs.push(i + ' ' + e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/).join('.') : '')); } });
        res.push(key + ' n=' + out.length + ' diffs=' + diffs.length + (diffs.length ? ' :: ' + diffs.slice(0, 12).join(' | ') : ''));
      }
    }
    fr.remove();
  }
  return res;
}

() => {
  const W = document.documentElement.clientWidth;
  const res = { sw: document.documentElement.scrollWidth, W, off: [], clip: [], btn: [], photo: [], tiny: [] };
  const vis = el => { const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const hidden = el => { for (let p = el; p && p !== document.body; p = p.parentElement) { const cs = getComputedStyle(p); if (cs.display === 'none' || cs.visibility === 'hidden' || p.hidden) return true; } return false; };
  const scroller = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const cs = getComputedStyle(p); if (/(auto|scroll|hidden|clip)/.test(cs.overflowX)) return p; } return null; };
  const nm = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '');
  const path = el => { const s = el.closest('section,header,footer,nav,aside,dialog'); return (s ? nm(s) + ' > ' : '') + nm(el); };
  const txt = el => (el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 40);
  const seen = new Set();
  const push = (arr, item, key) => { if (seen.has(key) || arr.length >= 12) return; seen.add(key); arr.push(item); };
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('dialog:not([open]), .modal:not(.open), [aria-hidden="true"], .hdr nav, .gl-menu, script, style, svg, noscript')) continue;
    if (!vis(el) || hidden(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > W + 1 || r.left < -1) {
      const sc = scroller(el);
      if (!sc) push(res.off, [path(el), Math.round(r.left), Math.round(r.right), txt(el)], 'o' + path(el));
    }
    const tag = el.tagName;
    if (/^(H1|H2|H3|H4|P|LI|A|BUTTON|SPAN|B|SMALL|LABEL|STRONG|EM|I|DT|DD|TD|TH)$/.test(tag) && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).display !== 'inline') {
      const ox = getComputedStyle(el).overflowX;
      if (!/(auto|scroll)/.test(ox)) push(res.clip, [path(el), el.clientWidth, el.scrollWidth, txt(el)], 'c' + path(el));
    }
    if ((tag === 'BUTTON' || tag === 'A') && /btn|cta|pf-more|vf-cta/.test(el.className) ) {
      const range = document.createRange(); range.selectNodeContents(el);
      const tops = new Set([...range.getClientRects()].filter(q => q.width > 2 && q.height > 4).map(q => Math.round(q.top / 4)));
      if (tops.size > 2) push(res.btn, [path(el), tops.size, Math.round(r.width), txt(el)], 'b' + path(el) + txt(el));
    }
    const cs = getComputedStyle(el);
    const isPhoto = (el.matches('.photo,[data-bg],.ph-img') && cs.backgroundImage !== 'none') || ((tag === 'IMG' || tag === 'VIDEO') && cs.objectFit === 'cover');
    if (isPhoto && r.width > 140 && r.height > 140) {
      const k = r.height / r.width;
      if (k > 1.6 || k < 0.3) push(res.photo, [path(el), Math.round(r.width), Math.round(r.height), +k.toFixed(2)], 'p' + path(el));
    }
    if (/^(P|LI|A|BUTTON|SPAN|SMALL|LABEL|B|STRONG)$/.test(tag) && el.childElementCount === 0 && txt(el).length > 2) {
      const fs = parseFloat(cs.fontSize);
      if (fs < 11) push(res.tiny, [path(el), fs, txt(el)], 't' + path(el));
    }
  }
  return res;
}

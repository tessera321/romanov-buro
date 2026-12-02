async (idx, props) => {
  if (!document.getElementById('__stab')) {
    const s = document.createElement('style'); s.id = '__stab';
    s.textContent = '*,*::before,*::after{animation:none!important;transition:none!important}';
    document.head.appendChild(s);
    document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
  }
  window.scrollTo(0, 0);
  await new Promise(r => setTimeout(r, 300));
  const skip = new Set(['STYLE', 'SCRIPT', 'LINK', 'META', 'TITLE', 'NOSCRIPT', 'HEAD']);
  const els = [...document.querySelectorAll('body *')].filter(e => !skip.has(e.tagName) && !e.closest('ymaps') && e.id !== '__stab');
  return idx.map(i => { const e = els[i], cs = getComputedStyle(e), b = getComputedStyle(e, '::before'); return i + ' ' + e.className + ' :: ' + props.map(p => p.startsWith('::') ? p + '=' + b.getPropertyValue(p.slice(2)) : p + '=' + cs.getPropertyValue(p)).join(' ; '); });
}

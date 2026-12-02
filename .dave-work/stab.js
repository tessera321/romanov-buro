async () => {
  const st = document.createElement('style');
  st.textContent = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important} html{scrollbar-width:none!important} ymaps,[class*="ymaps"],iframe,video{visibility:hidden!important}';
  document.head.appendChild(st);
  document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
  document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  for (let y = 0; y < document.documentElement.scrollHeight; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 25)); }
  window.scrollTo(0, 0);
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 5000); })));
  await new Promise(r => setTimeout(r, 600));
  return [innerWidth, document.documentElement.scrollHeight, document.documentElement.scrollWidth];
}

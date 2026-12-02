async (page, cfg) => {
  // cfg: {url, label, sels:[...]}
  const dir = 'C:/Users/user/DAVE/projects/Бюро Романовъ/04 Сайт/romanov-buro/.dave-work/shots/';
  await page.goto('http://127.0.0.1:8765/' + cfg.url + '?v=' + Date.now(), {waitUntil: 'load'});
  await page.waitForTimeout(500);
  await page.evaluate(() => {
    document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible'));
    document.querySelectorAll('[data-bg]').forEach(e => { e.style.backgroundImage = 'url(' + e.dataset.bg + ')'; });
    document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
    document.querySelectorAll('video').forEach(v => { try { v.pause(); } catch (e) {} });
    document.querySelectorAll('.mobile-bar').forEach(h => { h.style.visibility = 'hidden'; });
  });
  await page.waitForTimeout(600);
  const out = [];
  for (const s of cfg.sels) {
    try {
      await page.locator(s).first().screenshot({path: dir + cfg.label + '-' + s.replace(/[^a-z0-9]+/gi, '_') + '.jpeg', type: 'jpeg', quality: 80, timeout: 8000, animations: 'disabled'});
      out.push('ok ' + s);
    } catch (e) { out.push('FAIL ' + s); }
  }
  return out.join(', ');
}

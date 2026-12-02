"""Ленивая загрузка всего, что ниже первого экрана.
- inline background-image:url(...) после первой секции <main> → data-bg (грузит скрипт lazy-media);
- <img> без loading после первой секции → loading="lazy" decoding="async" (кроме картинок квиза).
Повторный запуск безопасен.
"""
import re, sys, os, glob

root = sys.argv[1]
SCRIPT = ('<script id="lazy-media">(function(){var els=[].slice.call(document.querySelectorAll("[data-bg]"));if(!els.length)return;'
          'function load(e){var u=e.getAttribute("data-bg");if(!u)return;e.style.backgroundImage="url("+u+")";e.removeAttribute("data-bg");}'
          'if(!("IntersectionObserver" in window)){els.forEach(load);return;}'
          'var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){load(x.target);io.unobserve(x.target);}});},{rootMargin:"900px"});'
          'els.forEach(function(e){io.observe(e);});})();</script>\n')

for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    m = s.find('<main')
    first_end = s.find('</section>', m) if m >= 0 else -1
    if first_end < 0:
        first_end = s.find('</header>')
    # участки <script>…</script> не трогаем
    scripts = [(a.start(), a.end()) for a in re.finditer(r'<script\b[\s\S]*?</script>', s)]
    in_script = lambda i: any(a < i < b for a, b in scripts)
    nbg = nimg = 0


    out, last = [], 0
    for mt in re.finditer(r'<(?!/)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*>', s):
        i, t = mt.start(), mt.group(0)
        if i < first_end or in_script(i):
            continue
        new = t
        bg = re.search(r'background-image:\s*url\((["\']?)([^)"\']+)\1\)\s*;?\s*', t)
        if bg and not bg.group(2).startswith('data:') and 'apt/ally' not in bg.group(2) and 'data-bg=' not in t:
            new = new.replace(bg.group(0), '')
            new = re.sub(r'\sstyle="\s*"', '', new)
            new = new[:-1].rstrip('/').rstrip() + ' data-bg="%s"' % bg.group(2) + ('/>' if t.endswith('/>') else '>')
            nbg += 1
        if mt.group(1).lower() == 'img' and 'loading=' not in t and '/img/quiz/type-' not in t:
            new = new[:-1].rstrip('/').rstrip() + ' loading="lazy" decoding="async"' + ('/>' if t.endswith('/>') else '>')
            nimg += 1
        if new != t:
            out.append(s[last:i] + new)
            last = mt.end()
    out.append(s[last:])
    s = ''.join(out)
    if nbg and 'id="lazy-media"' not in s:
        s = s.replace('<script src="/js/lead.js', SCRIPT + '<script src="/js/lead.js', 1)
        assert 'id="lazy-media"' in s, p
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.basename(p).ljust(22), 'bg', nbg, 'img', nimg)

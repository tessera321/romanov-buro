import re, sys, os, glob
root = sys.argv[1]
SCRIPT = ('<script id="lazy-media">(function(){'
          'function load(e){var u=e.getAttribute("data-bg");if(u){e.style.backgroundImage="url("+u+")";e.removeAttribute("data-bg");}'
          'if(e.classList.contains("r9")){[].forEach.call(e.querySelectorAll("img[loading=lazy]"),function(i){i.loading="eager";});}}'
          'var els=[].slice.call(document.querySelectorAll("[data-bg],.r9"));if(!els.length)return;'
          'if(!("IntersectionObserver" in window)){els.forEach(load);return;}'
          'var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){load(x.target);io.unobserve(x.target);}});},{rootMargin:"900px"});'
          'els.forEach(function(e){io.observe(e);});})();</script>\n')
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    n = 0
    def fix(m):
        global n
        t = m.group(0)
        if 'hero-doma' in t or '/img/quiz/type-' in t:
            return t
        return t.replace('loading="eager"', 'loading="lazy"')
    s2 = re.sub(r'<img [^>]*loading="eager"[^>]*>', fix, s)
    n = sum(1 for _ in re.finditer('loading="eager"', s)) - sum(1 for _ in re.finditer('loading="eager"', s2))
    s = s2
    s = re.sub(r'<script id="lazy-media">[\s\S]*?</script>\n?', '', s)
    if 'data-bg=' in s or 'class="r9' in s or "class='r9" in s:
        s = s.replace('<script src="/js/lead.js', SCRIPT + '<script src="/js/lead.js', 1)
        assert 'id="lazy-media"' in s, p
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.basename(p).ljust(22), 'eager→lazy', n, 'script', 'id="lazy-media"' in s)

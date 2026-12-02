import re, sys, os, glob
root = sys.argv[1]
SCRIPT = ('<script id="lazy-media">(function(){'
          'var groups=[];'
          '[].forEach.call(document.querySelectorAll("[data-bg],.r9"),function(e){var g=e.closest("section")||e;if(groups.indexOf(g)<0)groups.push(g);});'
          'if(!groups.length)return;'
          'function load(g){[].forEach.call(g.querySelectorAll("[data-bg]"),function(e){e.style.backgroundImage="url("+e.getAttribute("data-bg")+")";e.removeAttribute("data-bg");});'
          'if(g.hasAttribute&&g.hasAttribute("data-bg")){g.style.backgroundImage="url("+g.getAttribute("data-bg")+")";g.removeAttribute("data-bg");}'
          '[].forEach.call(g.querySelectorAll(".r9 img[loading=lazy]"),function(i){i.loading="eager";});}'
          'if(!("IntersectionObserver" in window)){groups.forEach(load);return;}'
          'var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){load(x.target);io.unobserve(x.target);}});},{rootMargin:"900px 0px"});'
          'groups.forEach(function(g){io.observe(g);});})();</script>\n')
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    had = 'id="lazy-media"' in s
    s = re.sub(r'<script id="lazy-media">[\s\S]*?</script>\n?', '', s)
    if had:
        s = s.replace('<script src="/js/lead.js', SCRIPT + '<script src="/js/lead.js', 1)
        assert 'id="lazy-media"' in s, p
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')

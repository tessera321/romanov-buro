import re, sys, os, glob
root = sys.argv[1]
CSS = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css'
JS = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js'
HEAD = ("(function(){\n"
        "  var box = document.getElementById('geoMap'); if (!box) return;\n"
        "  var go = function(){ if (go.done) return; go.done = 1; var n = 2, ready = function(){ if (--n === 0) init(); };\n"
        "    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '" + CSS + "'; l.onload = l.onerror = ready; document.head.appendChild(l);\n"
        "    var s = document.createElement('script'); s.src = '" + JS + "'; s.onload = s.onerror = ready; document.head.appendChild(s); };\n"
        "  if ('IntersectionObserver' in window){ var io = new IntersectionObserver(function(es){ if (es[0].isIntersecting){ io.disconnect(); go(); } }, {rootMargin: '600px'}); io.observe(box); } else go();\n"
        "  function init(){ if (!window.L) return;\n")
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    if JS not in s:
        continue
    s = re.sub(r'<link rel="stylesheet" href="' + re.escape(CSS) + r'">\r?\n?', '', s)
    s = re.sub(r'<script src="' + re.escape(JS) + r'"></script>\r?\n?', '', s)
    m = re.search(r"\(function\(\)\{\r?\n  var box = document\.getElementById\('geoMap'\); if \(!box \|\| !window\.L\) return;\r?\n", s)
    assert m, p
    end = s.find('</script>', m.end())
    body = s[m.end():end]
    k = body.rstrip().rfind('})();')
    assert k > 0, p
    body = body[:k] + '}\n' + body[k:]
    s = s[:m.start()] + HEAD + body + s[end:]
    assert JS in s and s.count(JS) == 1
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.basename(p), 'ok')

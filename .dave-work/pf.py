import re, sys, os, glob
root = sys.argv[1]
A = "pm.style.backgroundImage = 'url(' + pu + ')';"
A2 = "if (window.__lmReady){ pm.style.backgroundImage = 'url(' + pu + ')'; pm.removeAttribute('data-bg'); } else pm.setAttribute('data-bg', pu);"
B = "t.style.backgroundImage = 'url(' + tu + ')';"
B2 = "if (window.__lmReady) t.style.backgroundImage = 'url(' + tu + ')'; else t.setAttribute('data-bg', tu);"
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    has_pf = 'id="pfMain"' in s
    if has_pf:
        assert s.count(A) == 1 and s.count(B) == 1, (p, s.count(A), s.count(B))
        s = s.replace(A, A2).replace(B, B2)
        assert 'id="lazy-media"' in s, p
    s = s.replace('<script id="lazy-media">(function(){var groups=[];', '<script id="lazy-media">(function(){window.__lmReady=1;var groups=[];', 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(os.path.basename(p), 'pf' if has_pf else '-', '__lmReady' in s)

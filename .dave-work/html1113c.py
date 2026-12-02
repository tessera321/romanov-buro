import re, glob
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8', newline='').read(); o = s
    def strip_svg(m): return re.sub(r'<svg\b.*?</svg>', '', m.group(0), flags=re.S)
    s, n = re.subn(r'<div class="gl-dsoc">.*?</div>', strip_svg, s, count=1, flags=re.S)
    if f == 'index-inter.html':
        a = "c.term[0] + ', идёт';"
        assert s.count(a) == 1
        s = s.replace(a, "c.term[0];")
        b = '<p class="fp-cap reveal">Что вы получите</p><ul class="fp-list reveal">'
        assert s.count(b) == 1
        i = s.index(b); j = s.index('</ul>', i) + 5
        blk = s[i:j].replace(' reveal"', '"')
        s = s[:i] + '<div class="fp-card reveal">' + blk + '</div>' + s[j:]
    if s != o:
        open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f, 'dsoc', n)

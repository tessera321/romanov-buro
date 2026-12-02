import re
f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()
m = re.search(r'<h1>(Ремонт коммерческих)(\s)(помещений под ключ)(\s)(за 2\s?месяца — )<span class="tone">(за каждый)(\s)(день просрочки платим неустойку)</span></h1>', s)
assert m, 'h1'
g = m.groups()
new = '<h1>' + g[0] + '<br class="hb"> ' + g[2] + '<br class="hb"> ' + g[4] + '<span class="tone">' + g[5] + '<br class="hb"> ' + g[7] + '</span></h1>'
s = s.replace(m.group(0), new)
if 'br.hb' not in s:
    s = s.replace('/*/ix1109*/', '@media (max-width: 980px){.hero7 h1 br.hb{display: none}}\n/*/ix1109*/', 1)
open(f, 'w', encoding='utf-8', newline='').write(s)
print(new)

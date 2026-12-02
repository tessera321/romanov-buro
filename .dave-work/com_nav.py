import re
f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()
i = s.index('<nav class="ft-col" aria-label="Разделы страницы">')
j = s.index('</nav>', i)
nav = s[i:j]
links = re.findall(r'<a href="#[^"]+"[^>]*>[^<]*</a>', nav)
order = ['portfolio', 'video', 'route', 'honest-price', 'team', 'engineering', 'faq']
by = {re.search(r'href="#([^"]+)"', l).group(1): l for l in links}
assert set(by) == set(order), by.keys()
head = nav[:nav.index(links[0])]
tail = nav[nav.index(links[-1]) + len(links[-1]):]
sep = nav[nav.index(links[0]) + len(links[0]):nav.index(links[1])]
new = head + sep.join(by[k] for k in order) + tail
s = s[:i] + new + s[j:]
open(f, 'w', encoding='utf-8', newline='').write(s)
print(re.findall(r'>([^<]+)</a>', new))

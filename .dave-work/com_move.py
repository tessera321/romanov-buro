f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()
a = s.index('<section class="route8" id="route">')
b = s.index('</section>', a) + len('</section>')
blk = s[a:b]
s = s[:a].rstrip() + '\n\n' + s[b:].lstrip()
q = s.index('<section class="quiz" id="quiz">')
s = s[:q] + blk + '\n\n' + s[q:]
open(f, 'w', encoding='utf-8', newline='').write(s)
import re
print([m.group(1) for m in re.finditer(r'<section class="([^"]+)"', s)])

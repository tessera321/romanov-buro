"""Перенос правок «Ремонта квартир» / «Коммерции» на «Дома» (22.11)."""
import re
f = 'doma-inter.html'
s = open(f, encoding='utf-8', newline='').read()
idx = open('index-inter.html', encoding='utf-8').read()
com = open('commerce-inter.html', encoding='utf-8').read()
N = ' '

def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

# 1. Этапы выше — сразу перед квизом
a = s.index('<section class="route8"'); b = s.index('</section>', a) + len('</section>')
blk = s[a:b]
s = s[:a].rstrip() + '\n\n' + s[b:].lstrip()
q = s.index('<section class="quiz"')
s = s[:q] + blk + '\n\n' + s[q:]

# 2. Ссылки в подвале — в порядке блоков
i = s.index('<nav class="ft-col" aria-label="Разделы страницы">'); j = s.index('</nav>', i)
nav = s[i:j]
links = re.findall(r'<a href="#[^"]+"[^>]*>[^<]*</a>', nav)
by = {re.search(r'href="#([^"]+)"', l).group(1): l for l in links}
order = ['portfolio', 'engineering', 'route', 'standard', 'team', 'price', 'faq']
assert set(by) == set(order), by.keys()
head = nav[:nav.index(links[0])]; tail = nav[nav.index(links[-1]) + len(links[-1]):]
s = s[:i] + head + ''.join(by[k] for k in order) + tail + s[j:]

# 3. Кейсы: статусы под названием вместо таблицы, работы списком
s, n = re.subn(r'<table class="pf-table">.*?</table>', '<div class="pf-facts" id="pfFacts"></div>', s, count=1, flags=re.S); assert n == 1
once('<p class="pf-works" id="pfWorks">', '<ul class="pf-works pf-wl" id="pfWorks">')
k = s.index('id="pfWorks">'); e = s.index('</p>', k)
assert s[k:e].count('<') == 0, s[k:e][:80]
s = s[:e] + '</ul>' + s[e + 4:]
i = s.index("var th = document.querySelector('#pfPanel thead');")
j = s.index("$('pfWorks').textContent = c.works;", i) + len("$('pfWorks').textContent = c.works;")
ci = com.index('var _f = function'); cj = com.index("(function(w,el){el.innerHTML=''", ci); cj = com.index('\n', cj)
new_js = com[ci:cj]
new_js = new_js.replace(".map(function(x){ return '<span>' + x + '</span>'; }).join('');",
                        ".map(function(x){ return '<span>' + x + '</span>'; }).join('') + (c.demo ? '<span class=\"demo\">Пример · заменить</span>' : '');", 1)
assert 'Пример · заменить' in new_js
s = s[:i] + new_js.strip() + s[j:]

# 4. «Моя роль»: заголовок сверху
i = s.index('<section class="ally">'); j = s.index('</section>', i)
blk = s[i:j]
m = re.search(r'\n(\s*)<span class="label-sm reveal">.*?<p class="lead-p reveal">.*?</p>\n', blk, flags=re.S)
head_lines = [l.strip() for l in m.group(0).strip('\n').split('\n')]
blk2 = blk.replace(m.group(0), '\n')
blk2 = blk2.replace('<div class="container">\n    <div class="ally-grid">',
                    '<div class="container">\n    <div class="sec-head">' + '\n        '.join(head_lines) + '</div>\n    <div class="ally-grid">', 1)
assert 'sec-head' in blk2
s = s[:i] + blk2 + s[j:]

# 5. «Пришлите проект»: заголовок сверху
i = s.index('<section class="final8"'); j = s.index('</section>', i)
blk = s[i:j]
m = re.search(r'\n\s*(<h2 class="reveal">.*?</h2>)\n\s*(<p class="lead-p reveal">.*?</p>)\n', blk, flags=re.S)
blk2 = blk.replace(m.group(0), '\n', 1)
blk2 = blk2.replace('<div class="container">\n    <div class="final8-grid">',
                    '<div class="container">\n    <div class="sec-head">' + m.group(1) + '\n        ' + m.group(2) + '</div>\n    <div class="final8-grid">', 1)
assert 'sec-head' in blk2
s = s[:i] + blk2 + s[j:]

# 6. Цитата Владимира и подпись — как на «Ремонте квартир»
q = re.search(r'<p class="founder-quote">«Цитата Владимира.*?</p>', s, re.S); assert q
s = s.replace(q.group(0), '<p class="founder-quote">«Честный интерьер — это когда вы' + N + 'въезжаете в' + N + 'тот дом, что видели на' + N + 'визуализации, и' + N + 'за' + N + 'ту цену, что подписали. Мне проще один раз сделать как надо, чем потом переделывать».</p>'
              + '<img class="founder-sign" src="/img/brand/signature.svg" alt="Подпись Владимира Романова" width="233" height="143" loading="lazy" decoding="async">', 1)
s, n = re.subn(r'\n\s*<span class="todo">Записать\s+цитату\s+со\s+слов\s+Романова\.</span>', '', s, count=1); assert n == 1

# 7. Карта Яндекса в FAQ — как на «Ремонте квартир» (ключ копируется из файла в файл, не печатается)
ci = com.index('<figure class="geo-map'); cj = com.index('</figure>', ci) + 9
di = s.index('<figure class="geo-map'); dj = s.index('</figure>', di) + 9
s = s[:di] + com[ci:cj] + s[dj:]
a = idx.index('<script>window.YMAPS_KEY'); b = idx.index('</script>', a) + 9
a2 = idx.index("var box = document.getElementById('geoMap'), KEY"); a2 = idx.rindex('<script>', 0, a2); b2 = idx.index('</script>', a2) + 9
c1 = s.index("var box = document.getElementById('geoMap'); if (!box) return;"); c1 = s.rindex('<script>', 0, c1); c2 = s.index('</script>', c1) + 9
assert 'YMAPS_KEY' not in s
s = s[:c1] + idx[a:b] + '\n' + idx[a2:b2] + s[c2:]

# 8. Скрипты: полоса прокрутки табов кейсов, карусель инженерии
for sid in ('pf-tabbar', 'eng-car'):
    assert 'id="%s"' % sid not in s
    a = idx.index('<script id="%s">' % sid); b = idx.index('</script>', a) + 9
    k = s.rindex('</body>'); s = s[:k] + idx[a:b] + '\n' + s[k:]

open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok', [m.group(1) for m in re.finditer(r'<section class="([^"]+)"', s)])

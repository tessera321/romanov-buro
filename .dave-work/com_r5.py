import re
f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()
N = ' '
def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)

# 1. Подзаголовок первого экрана
m = list(re.finditer(r'(class="hero-sub">)(.*?)(</p>)', s, re.S)); assert len(m) == 1
sub = ('От демонтажа до клининга перед гостями: инженерия, отделка, мебель и' + N + 'согласования с' + N + 'арендодателем — на' + N + 'нас. '
       '<span class="hl">График запуска — в' + N + 'договоре, неустойка 0,05% от' + N + 'стоимости работ за' + N + 'каждый день просрочки.</span>')
s = s[:m[0].start(2)] + sub + s[m[0].end(2):]

# 2. Фото блока «20 лет»
once('class="pp-bg" src="/img/com/club12.webp" alt="Частный клуб: большой стол у окон, бетон и трековый свет — визуализация проекта"',
     'class="pp-bg" src="/img/falmec/f05.webp" alt="Шоурум Falmec на Рублёвском шоссе после ремонта: островные кухни со встроенной техникой, шпон и трековый свет"')

# 3. Кейс «Частный клуб»: не дублировать статусы в чипах
old = "c.chips.filter(function(x){ return !(_ar && x.replace(/\\s/g,'') === (_ar + 'м²')); })"
new = ("c.chips.filter(function(x){ var _n = function(v){ return String(v).replace(/\\s+/g,' ').trim().toLowerCase(); }; "
       "return !(_ar && x.replace(/\\s/g,'') === (_ar + 'м²')) && !_fx.some(function(r){ return _n(r[0] + ' ' + r[1]) === _n(x); }); })")
once(old, new)

# 8a. Цитата как на «Ремонте квартир», в формулировке для заведения
q = re.search(r'<p class="founder-quote">«Цитата Владимира.*?</p>', s, re.S); assert q
s = s.replace(q.group(0), '<p class="founder-quote">«Честный интерьер — это когда вы' + N + 'открываете тот зал, что видели на' + N + 'визуализации, и' + N + 'за' + N + 'ту цену, что подписали. Мне проще один раз сделать как надо, чем потом переделывать».</p>', 1)
s, n = re.subn(r'\n\s*<span class="todo">Записать\s+цитату\s+со\s+слов\s+Романова\.</span>', '', s, count=1); assert n == 1

# 8b. Плашки гарантий — из блока команды в «Стандарт честного ремонта»
g = re.search(r'\n\s*<div class="guarantees-grid" id="standard">\n(.*?)\n\s*</div>(?=\n\s*</div>\n\s*</section>)', s, re.S); assert g, 'gr'
cards = g.group(1)
s = s[:g.start()] + s[g.end():]
i = s.index('<section class="standard" id="standard">'); j = s.index('</section>', i)
k = s.rindex('\n  </div>', i, j)
blk = ('\n    <div class="std-guar">\n      <span class="label-sm reveal">Если что-то пошло не' + N + 'так</span>\n'
       '      <div class="guarantees-grid">\n' + cards + '\n      </div>\n    </div>')
s = s[:k] + blk + s[k:]
assert s.count('id="standard"') == 1

# 10. Карта Яндекса как на «Ремонте квартир»
idx = open('index-inter.html', encoding='utf-8').read()
a = idx.index('<script>window.YMAPS_KEY'); b = idx.index('</script>', a) + 9
key_js = idx[a:b]
a2 = idx.index("var box = document.getElementById('geoMap'), KEY")
a2 = idx.rindex('<script>', 0, a2); b2 = idx.index('</script>', a2) + 9
geo_idx = idx[a2:b2]
c1 = s.index("var box = document.getElementById('geoMap'); if (!box) return;")
c1 = s.rindex('<script>', 0, c1); c2 = s.index('</script>', c1) + 9
assert 'YMAPS_KEY' not in s
s = s[:c1] + key_js + '\n' + geo_idx + s[c2:]

open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok', s.count('YMAPS_KEY'), s.count('guarantee-card'), s.count('founder-quote'))

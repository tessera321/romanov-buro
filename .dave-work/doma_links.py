"""«Дома» (23.11): кейс Чехова убран со страницы, у кейсов — ссылка «Посмотреть детали ремонта» на свои страницы."""
import re
f = 'doma-inter.html'
s = open(f, encoding='utf-8', newline='').read()
N = ' '


def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)


# 1. Убрать кейс «Дом в Чехове» (последний в CASES) и его картинки
i = s.index('var CASES = ['); j = s.index('];', i)
block = s[i:j]
k = block.index(",\n    {tab:'Дом в Чехове'")
s = s[:i] + block[:k] + '\n  ' + s[j:]
for arr in ('PFIMG', 'PFTHB'):
    s, n = re.subn(r",\['/img/doma/chekhov/[^\]]*\]", '', s, count=1); assert n == 1, arr
assert 'chekhov' not in s and 'Дом в Чехове' not in s

# 2. Ссылки на страницы кейсов; площадь гостевого дома — по экспликации проекта (110,1 м²)
LINKS = {'Гостевой дом со SPA': '/obekty/gostevoy-dom-so-spa/', 'Дом в «Эдеме»': '/obekty/dom-v-edeme/',
         'Гостевой дом с террасой': '/obekty/gostevoy-dom-s-terrasoy/'}
for tab, url in LINKS.items():
    once("{tab:'%s', sub:" % tab, "{tab:'%s', link:'%s', sub:" % (tab, url))
once("sub:'108,6 м² · Папушево-парк'", "sub:'110 м² · Папушево-парк'")
s, n = re.subn(r"(title:'Гостевой дом со\sSPA )108,6(\s)м²", r"\g<1>110\2м²", s, count=1); assert n == 1
s, n = re.subn(r"\['Площадь','108,6(\s)м²'\]", r"['Площадь','110\1м²']", s, count=1); assert n == 1
s, n = re.subn(r"108,6(\s)м², 14(\s)помещений'", r"110\1м², 14\2помещений'", s, count=1); assert n == 1
s, n = re.subn(r"(14\sпомещений\sна\s)108(\s)м²", r"\g<1>110\2м²", s, count=1); assert n == 1
assert '108,6' not in s, re.findall(r'.{40}108,6.{20}', s)

# 3. Кнопка «Посмотреть детали ремонта» — как на «Коммерции»
once('<button class="btn-primary pf-calc" type="button" data-scroll="quizStart">Рассчитать похожий</button>\n',
     '<button class="btn-primary pf-calc" type="button" data-scroll="quizStart">Рассчитать похожий</button><a class="btn-outline pf-more" id="pfMore" href="/obekty/gostevoy-dom-so-spa/">Посмотреть детали ремонта</a>\n')
once('    function renderCase(i){\n',
     "    function renderCase(i){ var _pc = CASES[(i + CASES.length) % CASES.length], _pm = document.getElementById('pfMore'); if (_pm){ _pm.hidden = !_pc.link; if (_pc.link) _pm.href = _pc.link; }\n")

# 4. Стили кнопки — те же правила, что на «Коммерции»; правило «расчёт на всю ширину» больше не нужно
s, n = re.subn(r'/\* кнопка «Рассчитать похожий» на всю ширину: страниц кейсов по домам пока нет \*/\n\.pf-nav \.pf-calc\{grid-column:1/-1;grid-row:1;width:100%!important;min-width:0\}\n', '', s, count=1); assert n == 1
CSS = ('/* Кейсы: кнопка «Посмотреть детали ремонта» — как на «Коммерции» */\n'
       '.pf-nav .pf-more[hidden]{display:none !important}\n'
       '.pf-nav .pf-more{text-decoration:none;display:inline-flex;align-items:center;justify-content:center}\n'
       '.pf-nav .pf-more{grid-column: 4 / 5;grid-row: 1;width: 100% !important;min-height: 52px;padding-inline: 16px;border-color: rgba(245,240,232,.22) !important;color: var(--text-secondary) !important;background: transparent !important}\n'
       '.pf-nav .pf-more:hover{border-color: var(--bronze) !important;color: var(--text-primary) !important}\n'
       '@media (max-width: 900px){.pf-nav .pf-more{grid-column: 1 / -1;grid-row: 2}}\n')
once('/*/dx1122b*/', CSS + '/*/dx1122b*/')

# 5. Пометка для клиента
s, n = re.subn(r'(<span class="todo">Кейсы собраны по материалам с Диска Владимира\.)(.*?)(</span>)',
               lambda m: m.group(1) + ' Картинки — визуализации из дизайн-проектов (беседки — студия FIVE, «Эдем» — проект застройщика); нужны фото готовых объектов. Подробные страницы — по кнопке «Посмотреть детали ремонта»; дом в Чехове — только на странице «Объекты». Год сдачи беседок и площадь «Эдема» уточнить.' + m.group(3),
               s, count=1, flags=re.S); assert n == 1
assert '<SECRET>' not in s
open(f, 'w', encoding='utf-8', newline='').write(s)
print('ok')

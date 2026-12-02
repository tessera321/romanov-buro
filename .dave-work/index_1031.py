"""Правки «Ремонт квартир» (index-inter.html) 31.10: текст под кнопкой, подзаголовок кейсов, без «приёмки»
и «отклонения», шторка «проект / факт» как раньше, кнопка цены по центру, фото «Свой человек» на телефоне.
Запуск из корня сайта."""
import re
F = 'index-inter.html'
s = open(F, encoding='utf-8', newline='').read()
old_page = open('.dave-work/index-before-1030.html', encoding='utf-8', newline='').read()


def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    assert n == cnt, (n, old[:90])
    s = s.replace(old, new)


def rre(pat, new, cnt=1):
    global s
    s2, n = re.subn(pat.replace(' ', '[  ]'), new, s, flags=re.S)
    assert n == cnt, (n, pat[:90])
    s = s2


# 1. Текст под кнопкой
rre(r'<p class="hero-cta-note">.*?</p>',
    '<p class="hero-cta-note">Ответьте на 5 вопросов и получите <span class="hl">ориентир стоимости сразу на сайте, без звонков</span>. Бонус — чек-лист «20 ошибок в дизайн-проекте».</p>')

# 3. Подзаголовок кейсов: сложные узлы (из убранного блока «Детали»)
rre(r'(<h2 class="section-heading reveal" style="max-width:22ch">115\+ квартир.*?</h2>\s*<p class="section-intro reveal">).*?</p>',
    r'\1Скрытые двери, теневой плинтус, шторы из ниши потолка, инженерия, спрятанная до отделки, — <span class="hl">сложные узлы, от которых другие бригады отговаривают, мы берём и делаем</span>. Закладываем их на черновом этапе, пока стены открыты.</p>')

# 4. Без «приёмки» в подписях, без строки «Отклонение от сметы», Вереск без детской
rep(' · приёмка"', '"', 16)
rep("""          + '<tr><td>Отклонение от сметы</td><td>—</td><td class="fact">' + (c.dev || '___ %') + '</td></tr>'\n""", '')
rre(r'<p class="pf-note">Отклонение — .*?</p>', '')
rep('"/img/veresk/gen-kids.webp",', '')
rep('"/img/veresk/gen-kids-t.webp",', '')
rep('"Детская", "Ванная", "Отопление в полу · стройка"', '"Ванная", "Отопление в полу · стройка"')

# 5. Шторка «проект / факт» — как было до 30.10
m_old = re.search(r'<div class="cmp-grid">.*?<span class="todo">.*?</span>', old_page, re.S)
assert m_old
rre(r'<div class="cmp2 reveal">.*?<span class="todo">.*?</span>', lambda _m: m_old.group(0))

CSS = ('/*ix1031*/'
 '.btn-primary.price-calc{justify-content:center !important;text-align:center;padding-left:64px !important}'
 '@media (max-width: 900px){.ally .ally-photo{aspect-ratio:4/3 !important;height:auto !important;min-height:0 !important;width:100%}}')
i = s.index('</style>'); s = s[:i] + CSS + s[i:]

open(F, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(s))

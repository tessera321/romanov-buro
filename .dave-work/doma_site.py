"""Страницы кейсов домов: «Объекты», адреса на сервере, карта сайта, llms.txt, тип заявки (23.11)."""
import json, re, glob
P = json.load(open('.dave-work/doma_pages.json', encoding='utf-8'))
ORDER = ['b1', 'edem', 'b7', 'chekhov']
DESC = {k: re.search(r'<meta name="description" content="([^"]*)"', open(P[k]['file'], encoding='utf-8').read()).group(1) for k in ORDER}
TITLE = {k: re.search(r'<title>(.*?)\s—\sБюроРОМАНОВЪ</title>', open(P[k]['file'], encoding='utf-8').read()).group(1).replace(' ', ' ') for k in ORDER}


def edit(f, fn):
    s = open(f, encoding='utf-8', newline='').read(); t = fn(s); assert t != s, f
    assert '<SECRET>' not in t
    open(f, 'w', encoding='utf-8', newline='').write(t)


# 1. «Объекты»: карточки домов между квартирами и коммерцией, счётчики вкладок
def cases(s):
    if 'data-cat="house" href' in s: return s + ' '
    cards = ''.join(
        f'<a class="ca-card" data-cat="house" href="{P[k]["url"]}"><span class="ca-img"><img src="/img/doma/{P[k]["img"]}/hero-960.webp" alt="{P[k]["crumb"]}" loading="lazy" decoding="async"></span>'
        f'<span class="ca-txt"><b>{P[k]["crumb"]}</b><small>{P[k]["card_sub"]}</small><span class="ca-chips">' + ''.join(f'<i>{c}</i>' for c in P[k]['card_chips']) +
        '</span><span class="ca-go">Детали ремонта</span></span></a>' for k in ORDER)
    i = s.index('<a class="ca-card" data-cat="com"')
    s = s[:i] + cards + s[i:]
    s, n = re.subn(r'(data-cat="all" aria-pressed="true">Все<sup>)(\d+)(</sup>)', lambda m: m.group(1) + str(int(m.group(2)) + 4) + m.group(3), s, count=1); assert n == 1
    s, n = re.subn(r'(data-cat="house" aria-pressed="false">Дома<sup>)0(</sup>)', r'\g<1>4\2', s, count=1); assert n == 1
    return s
edit('cases.html', cases)

# 2. Адреса на сервере
def ht(s):
    red = ''.join(f'RewriteCond %{{THE_REQUEST}} \\s/+{P[k]["file"].replace(".", "\\.")}[\\s?]\nRewriteRule ^ https://romanovbyuro.ru{P[k]["url"]} [R=301,L]\n' for k in ORDER)
    a = 'RewriteRule ^ https://romanovbyuro.ru/obekty/klub-na-polyarnoy/ [R=301,L]\n'
    s = s.replace(a, a + red, 1)
    rw = ''.join(f'RewriteRule ^{P[k]["url"][1:]}$ {P[k]["file"]} [L]\n' for k in ORDER)
    b = 'RewriteRule ^obekty/klub-na-polyarnoy/$ case-polar.html [L]\n'
    assert b in s
    return s.replace(b, b + rw, 1)
edit('.htaccess', ht)

# 3. Карта сайта
def sm(s):
    add = ''.join(f'  <url><loc>https://romanovbyuro.ru{P[k]["url"]}</loc><lastmod>2026-11-23</lastmod></url>\n' for k in ORDER)
    return s.replace('</urlset>', add + '</urlset>', 1)
edit('sitemap.xml', sm)

# 4. llms.txt — после последнего объекта
def llms(s):
    lines = s.split('\n'); last = max(i for i, l in enumerate(lines) if '](https://romanovbyuro.ru/obekty/' in l)
    add = [f'- [{TITLE[k]}](https://romanovbyuro.ru{P[k]["url"]}): {DESC[k]}' for k in ORDER]
    return '\n'.join(lines[:last + 1] + add + lines[last + 1:])
edit('llms.txt', llms)

# 5. Заявка со страниц кейсов домов — тип «дом» для страницы «Спасибо»
def lead(s):
    a = "var type = /domov/.test(p) ? 'house'"
    assert a in s
    return s.replace(a, "var type = /domov|gostevoy-dom|dom-v-edeme|dom-v-chehove/.test(p) ? 'house'", 1)
edit('js/lead.js', lead)
for f in glob.glob('*.html'):
    s = open(f, encoding='utf-8', newline='').read()
    if '/js/lead.js?v=3' in s:
        open(f, 'w', encoding='utf-8', newline='').write(s.replace('/js/lead.js?v=3', '/js/lead.js?v=4'))

# 6. Кейсы квартир и коммерции: кнопки «Получить смету» и «Рассчитать за 2 минуты» вели к квизу, которого на странице нет —
#    теперь открывают быстрый расчёт в окне (как на страницах домов)
fixed = []
for f in sorted(glob.glob('case-*.html')):
    s = open(f, encoding='utf-8', newline='').read()
    if 'id="fqDlg"' not in s or 'id="quizStart"' in s: continue
    t = s.replace('<button class="btn-primary" data-scroll="quizStart">', '<button class="btn-primary" type="button" data-fq="">')
    t = t.replace('<button type="button" data-scroll="quizStart">', '<button type="button" data-fq="">')
    if t != s:
        assert '<SECRET>' not in t
        open(f, 'w', encoding='utf-8', newline='').write(t); fixed.append(f)
print('fq fixed:', fixed)

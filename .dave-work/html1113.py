import re, glob
files = sorted(glob.glob('*.html'))
for f in files:
    s = open(f, encoding='utf-8', newline='').read(); o = s
    # 1) часы работы в шапке
    n_h = s.count('<span class="dot"> · </span>Пн–Сб 9:00–20:00</span></div>')
    s = s.replace('<span class="dot"> · </span>Пн–Сб 9:00–20:00</span></div>', '</span></div>')
    # 2) иконки в кнопках соцсетей шапки (только .gl-soc, не меню)
    def strip_svg(m):
        return re.sub(r'<svg\b.*?</svg>', '', m.group(0), flags=re.S)
    s, n_s = re.subn(r'<div class="gl-soc">.*?</div>', strip_svg, s, count=1, flags=re.S)
    # 3) статус «Ремонт идёт» у Бригантины
    n_b = s.count("chips:['95 м²','Дизайн-проект','Ремонт идёт']")
    s = s.replace("chips:['95 м²','Дизайн-проект','Ремонт идёт']", "chips:['95 м²','Дизайн-проект']")
    s = s.replace('<span class="ca-chips"><i>Дизайн-проект</i><i>Ремонт идёт</i></span>', '<span class="ca-chips"><i>Дизайн-проект</i></span>')
    if f == 'index-inter.html':
        a = '<span class="tone">въезжаете в ту самую квартиру с визуализации</span>'
        assert a in s
        s = s.replace(a, '<span class="tone">въезжаете в ту самую<br class="hb"> квартиру с визуализации</span>')
        b = '<small>24 часа по готовому проекту</small>'
        assert s.count(b) == 1, s.count(b)
        s = s.replace(b, '<small>за 24 часа</small>')
    if s != o:
        open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f, 'hours', n_h, 'soc', n_s, 'brig', n_b)

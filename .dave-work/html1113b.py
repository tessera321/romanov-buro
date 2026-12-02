import re, glob
NB=' '
for f in ['index-inter.html','politika.html','soglasie.html','spasibo.html']:
    s = open(f, encoding='utf-8', newline='').read(); o = s
    n_h = s.count('<span class="dot"> · </span>Пн–Сб 9:00–20:00</span></div>')
    s = s.replace('<span class="dot"> · </span>Пн–Сб 9:00–20:00</span></div>', '</span></div>')
    def strip_svg(m): return re.sub(r'<svg\b.*?</svg>', '', m.group(0), flags=re.S)
    s, n_s = re.subn(r'<div class="gl-soc">.*?</div>', strip_svg, s, count=1, flags=re.S)
    n_b = s.count("chips:['95 м²','Дизайн-проект','Ремонт идёт']")
    s = s.replace("chips:['95 м²','Дизайн-проект','Ремонт идёт']", "chips:['95 м²','Дизайн-проект']")
    if f == 'index-inter.html':
        a = '<span class="tone">въезжаете в'+NB+'ту самую квартиру с'+NB+'визуализации</span>'
        assert a in s
        s = s.replace(a, '<span class="tone">въезжаете в'+NB+'ту самую<br class="hb"> квартиру с'+NB+'визуализации</span>')
        b = '<small>24 часа по готовому проекту</small>'
        if s.count(b) != 1:
            b = '<small>24'+NB+'часа по готовому проекту</small>'
        assert s.count(b) == 1, s.count(b)
        s = s.replace(b, '<small>за'+NB+'24'+NB+'часа</small>')
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f, 'hours', n_h, 'soc', n_s, 'brig', n_b)

"""Общие правки всех страниц (30.10): логотип в подвале, шапка на мобильном, lead.js v3, поп-ап на выходе.
Повторный запуск безопасен."""
import glob
CSS = ('/*sw1030*/.ft-logo > .ft-slogan{display:none !important}'  # слоган уже внутри logo-footer.svg
       '@media (max-width: 900px){.ft-logo .lg-v2{width:280px}'
       '.hdr.compact .logo-group .lg-v2,.gl.compact .logo-group .lg-v2{height:38px !important}.hdr.gl.compact .gl-row{height:64px !important}}')
OLD_CLICK = "if(a)setTimeout(function(){h.classList.add('hdr-hide');acc=0;},60);});"
NEW_CLICK = ("if(!a||a.closest('.logo-group')||a.getAttribute('data-scroll')==='top'||a.getAttribute('href')==='#top'){h.classList.remove('hdr-hide');return;}"
             "setTimeout(function(){if(window.scrollY>80)h.classList.add('hdr-hide');acc=0;},60);});")
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8', newline='').read(); o = s
    s = s.replace('<picture><source media="(max-width: 900px)" srcset="/img/brand/logo-header.svg"><img class="lg-v2" src="/img/brand/logo-footer.svg"',
                  '<picture><img class="lg-v2" src="/img/brand/logo-footer.svg"')
    s = s.replace('<span class="ft-slogan">Бюро честных интерьеров. Отвечаем за результат своим именем</span>',
                  '<span class="ft-slogan">Отвечаем за результат своим именем</span>')
    if '/*sw1030*/' not in s:
        i = s.index('</style>'); s = s[:i] + CSS + s[i:]
    s = s.replace(OLD_CLICK, NEW_CLICK)
    s = s.replace('<script src="/js/lead.js?v=2" defer></script>', '<script src="/js/lead.js?v=3" defer></script>')
    if '/js/exit.js' not in s:
        s = s.replace('<script src="/js/lead.js?v=3" defer></script>', '<script src="/js/lead.js?v=3" defer></script><script src="/js/exit.js?v=1" defer></script>')
    checks = [NEW_CLICK in s, 'lead.js?v=3' in s, 'exit.js' in s, 'logo-header.svg"><img class="lg-v2" src="/img/brand/logo-footer' not in s]
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print(f.ljust(22), s != o, checks)

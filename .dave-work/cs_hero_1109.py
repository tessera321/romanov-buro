import sys, glob, re
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
im = Image.open('img/sokolniki/e-living.webp').convert('RGB')
for w in (640, 960):
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f'img/sokolniki/e-living-{w}.webp', 'WEBP', quality=80, method=6)
CSS = ('/*cs1109*/@media (min-width:901px){.cs-hero-shade{background:linear-gradient(90deg,rgba(14,14,14,.82) 0%,rgba(14,14,14,.66) 34%,'
       'rgba(14,14,14,.2) 58%,rgba(14,14,14,0) 72%),linear-gradient(180deg,rgba(14,14,14,.55) 0%,rgba(14,14,14,0) 26%,rgba(14,14,14,0) 45%,'
       'rgba(20,20,20,.88) 86%,var(--bg-primary) 100%)!important}}')
for f in glob.glob('case-*.html'):
    s0 = s = open(f, encoding='utf-8', newline='').read()
    if 'cs-hero-shade' in s and '/*cs1109*/' not in s:
        i = s.find('</style>'); s = s[:i] + CSS + s[i:]
    if f == 'case-sokolniki.html':
        s, n = re.subn(r'<img class="cs-hero-img" src="/img/sokolniki/s09\.webp"[^>]*>',
                       '<img class="cs-hero-img" src="/img/sokolniki/e-living.webp" srcset="/img/sokolniki/e-living-640.webp 640w, /img/sokolniki/e-living-960.webp 960w, /img/sokolniki/e-living.webp 1600w" sizes="100vw" alt="Кухня-гостиная с облицовкой под камень и подвесным светом" fetchpriority="high">', s)
        print('hero', n)
        s = s.replace('/img/sokolniki/s09.webp" as="image"', '/img/sokolniki/e-living.webp" as="image"')
    if s != s0:
        open(f, 'w', encoding='utf-8', newline='').write(s); print('upd', f)

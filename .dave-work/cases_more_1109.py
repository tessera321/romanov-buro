"""09.11: превью «Другие объекты» на страницах кейсов — чёткие 960px из утверждённых кадров; тип видео камина."""
import sys, glob, os, re
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
MAP = {
 'img/brigantina/r-living-t.webp': 'img/brigantina/e-living.webp',
 'img/holland/h09-t.webp': 'img/holland/e-living.webp',
 'img/magnum/f-living-t.webp': 'img/magnum/e-living.webp',
 'img/sadovye/q13-t.webp': 'img/sadovye/e-living.webp',
 'img/sokolniki/s09-t.webp': 'img/sokolniki/e-living.webp',
 'img/veresk/v29-t.webp': 'img/veresk/e-living.webp',
 'img/will/x12-t.webp': 'img/will/e-parquet.webp',
 'img/falmec/f05-t.webp': 'img/falmec/f05.webp',
 'img/marcelo/m02-t.webp': 'img/marcelo/m02.webp',
 'img/polar/p14-t.webp': 'img/polar/p14.webp',
}
new = {}
for old, src in MAP.items():
    dst = src.replace('.webp', '-m.webp')
    im = Image.open(src).convert('RGB')
    if im.width > 960: im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=80, method=6)
    new['/' + old] = '/' + dst
    print(dst, im.size, os.path.getsize(dst) // 1024, 'KB')
for f in glob.glob('*.html'):
    s0 = s = open(f, encoding='utf-8', newline='').read()
    for o, n in new.items():
        s = s.replace('cs-more-img"><img src="' + o + '"', 'cs-more-img"><img src="' + n + '"')
    s = s.replace('type="/video/webm"', 'type="video/webm"').replace('type="/video/mp4"', 'type="video/mp4"')
    if s != s0:
        open(f, 'w', encoding='utf-8', newline='').write(s); print('upd', f)

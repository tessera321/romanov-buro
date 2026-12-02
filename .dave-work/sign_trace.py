"""Подпись Владимира: скриншот -> SVG (бронза). python .dave-work/sign_trace.py <png>"""
import sys
from PIL import Image, ImageFilter
import numpy as np, potrace
src = Image.open(sys.argv[1]).convert('L')
S = 4  # апскейл для гладких кривых
im = src.resize((src.width * S, src.height * S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
a = np.array(im) < 150
ys, xs = np.where(a)
pad = 6 * S
y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
a = a[y0:y1, x0:x1]
bm = potrace.Bitmap(~a)
plist = bm.trace(turdsize=20, alphamax=1.0, opttolerance=0.3)
k = 1 / S
def f(v): return ('%.1f' % (v * k)).rstrip('0').rstrip('.')
d = []
for c in plist:
    p = c.start_point; d.append('M%s %s' % (f(p.x), f(p.y)))
    for s in c.segments:
        if s.is_corner:
            d.append('L%s %s L%s %s' % (f(s.c.x), f(s.c.y), f(s.end_point.x), f(s.end_point.y)))
        else:
            d.append('C%s %s %s %s %s %s' % (f(s.c1.x), f(s.c1.y), f(s.c2.x), f(s.c2.y), f(s.end_point.x), f(s.end_point.y)))
    d.append('Z')
W, H = a.shape[1] * k, a.shape[0] * k
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s">'
       '<path fill="#B5A18A" fill-rule="evenodd" d="%s"/></svg>') % (f(a.shape[1]), f(a.shape[0]), f(a.shape[1]), f(a.shape[0]), ''.join(d))
open('img/brand/signature.svg', 'w', encoding='utf-8').write(svg)
print('ok', W, H, len(svg))

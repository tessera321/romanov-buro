"""Уменьшенные копии картинок первого экрана + srcset/sizes."""
import re, sys, os, glob
from PIL import Image
root = sys.argv[1]
WIDTHS = [640, 960, 1280]
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    m = re.search(r'<img [^>]*fetchpriority="high"[^>]*>', s)
    if not m or 'srcset=' in m.group(0):
        continue
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag).group(1)
    fp = os.path.join(root, src.lstrip('/'))
    im = Image.open(fp)
    W, H = im.size
    parts = []
    for w in WIDTHS:
        if w >= W * 0.9:
            continue
        out = fp[:-5] + '-%d.webp' % w
        if not os.path.exists(out):
            im.resize((w, round(H * w / W)), Image.LANCZOS).save(out, 'WEBP', quality=78, method=6)
        parts.append('%s %dw' % (src[:-5] + '-%d.webp' % w, w))
    parts.append('%s %dw' % (src, W))
    new = tag.replace('src="%s"' % src, 'src="%s" srcset="%s" sizes="100vw" width="%d" height="%d"' % (src, ', '.join(parts), W, H) if 'width=' not in tag else 'src="%s" srcset="%s" sizes="100vw"' % (src, ', '.join(parts)), 1)
    s = s.replace(tag, new, 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    sizes = [os.path.getsize(fp[:-5] + '-%d.webp' % w) // 1024 for w in WIDTHS if w < W * 0.9]
    print(os.path.basename(p).ljust(22), src, W, 'x', H, os.path.getsize(fp) // 1024, 'KB →', sizes)

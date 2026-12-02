import sys, os
from PIL import Image, ImageDraw
root = sys.argv[1]
src = Image.open(os.path.join(root, '.dave-work/fav-512-sq.png')).convert('RGBA').resize((512, 512), Image.LANCZOS)
def rounded(im, r):
    m = Image.new('L', (im.size[0] * 4, im.size[1] * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, m.size[0] - 1, m.size[1] - 1], radius=r * 4, fill=255)
    m = m.resize(im.size, Image.LANCZOS)
    out = im.copy(); out.putalpha(m); return out
round512 = rounded(src, 92)
round512.resize((192, 192), Image.LANCZOS).save(os.path.join(root, 'icon-192.png'), optimize=True)
src.resize((512, 512), Image.LANCZOS).convert('RGB').save(os.path.join(root, 'icon-512.png'), optimize=True)
src.resize((180, 180), Image.LANCZOS).convert('RGB').save(os.path.join(root, 'apple-touch-icon.png'), optimize=True)
round512.save(os.path.join(root, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
for f in ['favicon.ico', 'favicon.svg', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png']:
    print(f, os.path.getsize(os.path.join(root, f)))

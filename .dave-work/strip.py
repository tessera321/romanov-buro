"""Склеивает снимки блоков страницы в колонки и листы. argv: префикс (shots/index-1024), [высота колонки], [колонок на лист]"""
import sys, glob
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image, ImageDraw
pre = sys.argv[1]
files = sorted(glob.glob(pre + '-[0-9][0-9].jpeg'))
ims = [Image.open(f).convert('RGB') for f in files]
W = max(i.width for i in ims)
colh = int(sys.argv[2]) if len(sys.argv) > 2 else max(2400, int(W * 2.4))
ncol = int(sys.argv[3]) if len(sys.argv) > 3 else 4
# раскладываем по колонкам, режем длинные блоки
pieces = []
for k, im in enumerate(ims):
    for y in range(0, im.height, colh):
        pieces.append((k + 1, im.crop((0, y, im.width, min(im.height, y + colh)))))
cols = [[]]; h = 0
for k, p in pieces:
    if h + p.height > colh and cols[-1]:
        cols.append([]); h = 0
    cols[-1].append((k, p)); h += p.height + 6
out = []
for s in range(0, len(cols), ncol):
    grp = cols[s:s + ncol]
    sheet = Image.new('RGB', (ncol * (W + 30), colh), (240, 0, 130))
    d = ImageDraw.Draw(sheet)
    for ci, col in enumerate(grp):
        y = 0
        for k, p in col:
            x = ci * (W + 30)
            sheet.paste(p, (x, y)); d.rectangle((x, y, x + 60, y + 34), fill=(240, 0, 130)); d.text((x + 6, y + 6), str(k), fill=(255, 255, 255))
            y += p.height + 6
    sc = min(1, 2400 / sheet.width)
    sheet = sheet.resize((int(sheet.width * sc), int(sheet.height * sc)), Image.LANCZOS)
    fn = f'{pre}-sheet{len(out)}.jpg'; sheet.save(fn, quality=82); out.append(fn)
print(len(files), 'blocks ->', out)

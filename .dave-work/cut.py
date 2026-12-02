# режет длинный скриншот на куски по 1500px и уменьшает для просмотра
import sys, os
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
d = os.path.join(os.getcwd(), '.dave-work', 'shots')
src, step, scale = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
im = Image.open(os.path.join(d, src))
n = 0
for y in range(0, im.height, step):
    c = im.crop((0, y, im.width, min(im.height, y + step)))
    if scale != 1: c = c.resize((round(c.width*scale), round(c.height*scale)))
    c.convert('RGB').save(os.path.join(d, src.replace('.png', '_%02d.jpg' % n)), quality=82); n += 1
print(im.size, n)

import sys, glob, re
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
src = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Генерации\Сайт\2026-11-13'
im = Image.open(src + r'\founder-v1-A.png').convert('RGB')
im.save('img/apt/founder-v4.webp', 'WEBP', quality=84, method=6)
im = Image.open(src + r'\final-v1-A.png').convert('RGB')
im.save('img/apt/final-v4.webp', 'WEBP', quality=84, method=6)
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8', newline='').read(); o = s
    s = s.replace('data-bg="/img/apt/founder.webp"', 'data-bg="/img/apt/founder-v4.webp"')
    s = s.replace('data-bg="/img/apt/final-v3.webp"', 'data-bg="/img/apt/final-v4.webp"')
    if s != o:
        open(f, 'w', encoding='utf-8', newline='').write(s); print('upd', f)
import os
for n in ('founder-v4.webp', 'final-v4.webp'):
    print(n, os.path.getsize('img/apt/' + n), Image.open('img/apt/' + n).size)

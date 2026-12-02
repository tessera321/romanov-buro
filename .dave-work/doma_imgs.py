import sys, os
sys.path.insert(0, os.path.expandvars(r'%APPDATA%\DAVE\pypkgs'))
from PIL import Image
SRC = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Объекты Дома (с Диска)'
X = SRC + r'\.dave-work'
def ed(p, box):  # box in 1400-wide rotated page coords
    im = Image.open(X + rf'\x_ed\{p}_0.jpg').rotate(90, expand=True)
    s = im.width / 1400; return im.crop(tuple(int(v * s) for v in box))
def f(path): return Image.open(path)
jobs = {
 'b1': [f(X+r'\x_b1\p03_1.jpg'), f(X+r'\x_b1\p05_1.jpg'), f(X+r'\x_b1\p06_0.jpg'), f(X+r'\x_b1\p09_0.jpg'), f(X+r'\x_b1\p09_1.jpg')],
 'b7': [f(X+r'\x_b7\p03_0.jpg'), f(X+r'\x_b7\p04_0.jpg'), f(X+r'\x_b7\p05_1.jpg'), f(X+r'\x_b7\p07_0.jpg'), f(X+r'\x_b7\p08_0.jpg')],
 'edem': [ed('p01', (575, 345, 1385, 965)), ed('p56', (170, 570, 409, 930)), ed('p69', (1026, 116, 1320, 742)), ed('p52', (935, 98, 1154, 540)), ed('p62', (212, 498, 436, 933))],
 'chekhov': [f(SRC+r'\03 Дом Чехов (Беляево)\Документы для сметы\Проект.Разрез фасада по линии А-Г_ 3-5-5-3.JPG'),
             f(SRC+r'\03 Дом Чехов (Беляево)\Документы для сметы\Первый этаж. Назначения помещений.JPG'),
             f(SRC+r'\03 Дом Чехов (Беляево)\Документы для сметы\Второй этаж. Назначения помещений.JPG'),
             f(SRC+r'\03 Дом Чехов (Беляево)\Документы для сметы\Проект.Экспликация помещений.JPG')],
}
for k, ims in jobs.items():
    os.makedirs(f'img/doma/{k}', exist_ok=True)
    for i, im in enumerate(ims, 1):
        im = im.convert('RGB'); big = im.copy(); big.thumbnail((1300, 1300), Image.LANCZOS)
        big.save(f'img/doma/{k}/{i:02d}.webp', quality=80, method=6)
        t = im.copy(); t.thumbnail((360, 360), Image.LANCZOS); t.save(f'img/doma/{k}/{i:02d}-t.webp', quality=78, method=6)
        print(k, i, big.size, os.path.getsize(f'img/doma/{k}/{i:02d}.webp')//1024, 'KB')

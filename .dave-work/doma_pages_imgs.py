"""Картинки для страниц кейсов домов (23.11): галереи, чертежи, обложки, превью на «Домах»."""
import sys, os, subprocess, shutil
sys.path.insert(0, os.path.expandvars(r'%APPDATA%\DAVE\pypkgs'))
from PIL import Image
import pypdfium2 as pdfium
Image.MAX_IMAGE_PIXELS = None
SRC = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Объекты Дома (с Диска)'
X = SRC + r'\.dave-work'
RESR = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\tools\resr'
TMP = os.path.abspath('.dave-work/resr_tmp')
B1 = SRC + r'\01 Беседка уч.1 Папушево\ИР\ИР полный.pdf'
B1AR = SRC + r'\01 Беседка уч.1 Папушево\АР\20250514 АР. Беседка угловая. Изменения 1.pdf'
B7 = SRC + r'\02 Беседка уч.7 Папушево\ИР полный.pdf'
B7AR = SRC + r'\02 Беседка уч.7 Папушево\АР\20250905 Раздел АР. Беседка участок 7_Изменение 1.pdf'
ED = SRC + r'\04 Эдем дом 34 Папушево\Дизайн проект Эдем.pdf'
CH = SRC + r'\03 Дом Чехов (Беляево)\Документы для сметы'
ONLY = sys.argv[1:]


def xf(k, n): return Image.open(X + rf'\xf_{k}\{n}.jpg').convert('RGB')


def page(f, n, W=3000, box=None):
    p = pdfium.PdfDocument(f)[n - 1]; w, h = p.get_size()
    im = p.render(scale=W / max(w, h)).to_pil().convert('RGB')
    if box: im = im.crop((int(box[0] * im.width), int(box[1] * im.height), int(box[2] * im.width), int(box[3] * im.height)))
    return im


def ed(p, box):  # box в координатах повёрнутой страницы шириной 1400
    im = Image.open(X + rf'\x_ed\{p}_0.jpg').rotate(90, expand=True); s = im.width / 1400
    return im.crop(tuple(int(v * s) for v in box))


def enhance(name, im):
    """Скан распечатки → уменьшить вдвое (убрать зерно) → Real-ESRGAN ×4 → итог ×2."""
    os.makedirs(TMP, exist_ok=True)
    half = im.resize((max(1, im.width // 2), max(1, im.height // 2)), Image.LANCZOS)
    a, b = os.path.join(TMP, name + '.png'), os.path.join(TMP, name + '_x4.png')
    half.save(a)
    subprocess.run([RESR + r'\realesrgan-ncnn-vulkan.exe', '-i', a, '-o', b, '-n', 'realesrgan-x4plus', '-t', '200', '-m', RESR + r'\models'], check=True, capture_output=True)
    return Image.open(b).convert('RGB')


def save(im, path, mx, q=82):
    im = im.copy(); im.thumbnail((mx, mx), Image.LANCZOS); im.save(path, 'WEBP', quality=q, method=6); return im.size


def gallery(slug, items, drawings, hero):
    d = f'img/doma/{slug}'; os.makedirs(d, exist_ok=True)
    for name, im in items.items():
        save(im, f'{d}/r-{name}.webp', 1600); save(im, f'{d}/r-{name}-m.webp', 640, 78)
    for name, im in drawings.items():
        save(im, f'{d}/d-{name}.webp', 2200, 80)
    for w in (1920, 960, 640):
        h = hero.copy(); h.thumbnail((w, w), Image.LANCZOS)
        h.save(f'{d}/hero{"" if w == 1920 else "-" + str(w)}.webp', 'WEBP', quality=80, method=6)
    print(slug, 'ok', hero.size, {k: v.size for k, v in items.items()})


def cards(slug, ims):
    d = f'img/doma/{slug}'
    for i, im in enumerate(ims, 1):
        save(im, f'{d}/{i:02d}.webp', 1300, 82); save(im, f'{d}/{i:02d}-t.webp', 360, 78)


if not ONLY or 'b1' in ONLY:
    b1 = {'living': xf('b1', 'p03_1'), 'living2': xf('b1', 'p03_2'), 'living3': xf('b1', 'p04_0'), 'dining': xf('b1', 'p05_1'),
          'kitchen': xf('b1', 'p05_0'), 'fire': xf('b1', 'p04_2'), 'rest': xf('b1', 'p06_0'), 'rest2': xf('b1', 'p07_0'),
          'wc': xf('b1', 'p08_1'), 'sauna': xf('b1', 'p09_0'), 'hammam': xf('b1', 'p09_1')}
    b1d = {'plan': page(B1, 10, 3600, (0, 0, .66, .93)), 'walls': page(B1, 11, 3600, (0, 0, .66, .93)),
           'roof': page(B1AR, 12, 3600, (0, 0, .62, .97)), 'wc': page(B1, 60, 3600, (0, 0, .87, .82)),
           'views': page(B1AR, 7, 3600, (0, 0, .66, .97))}
    gallery('b1', b1, b1d, b1['dining'].crop((0, 700, 2500, 2200)))
    cards('b1', [b1['living'], b1['dining'], b1['rest'], b1['sauna'], b1['hammam']])

if not ONLY or 'b7' in ONLY:
    b7 = {'terrace': xf('b7', 'p03_0'), 'fire': xf('b7', 'p03_1').crop((0, 330, 1679, 2400)), 'dining': xf('b7', 'p04_0'), 'dining2': xf('b7', 'p04_1'),
          'kitchen': xf('b7', 'p05_0'), 'lounge': xf('b7', 'p05_1'), 'lounge2': xf('b7', 'p05_2'), 'wc': xf('b7', 'p07_0'),
          'sink': xf('b7', 'p07_1'), 'bedroom': xf('b7', 'p08_0'), 'staff': xf('b7', 'p08_1')}
    b7d = {'plan': page(B7AR, 3, 4400, (.12, .0, .66, .5)), 'roof': page(B7AR, 3, 4400, (.12, .5, .66, .97)),
           'furn': page(B7, 9, 3600, (0, .1, .66, .85)), 'walls': page(B7, 10, 3600, (0, .1, .66, .85)),
           'wc': page(B7, 41, 3600, (0, 0, .9, .9))}
    gallery('b7', b7, b7d, b7['terrace'].crop((0, 250, 2400, 1700)))
    cards('b7', [b7['terrace'], b7['dining'], b7['lounge'], b7['wc'], b7['bedroom']])

if not ONLY or 'edem' in ONLY:
    ed_jobs = {
        'facade': lambda: page(ED, 1, 3200).crop((1300, 770, 3176, 2236)),
        'hall1': lambda: ed('p56', (167, 566, 410, 933)), 'hall2': lambda: ed('p56', (423, 566, 665, 933)),
        'stairs': lambda: ed('p69', (1026, 116, 1320, 742)), 'bath1': lambda: ed('p52', (935, 98, 1154, 540)),
        'bath2': lambda: ed('p65', (1063, 100, 1338, 458)), 'wardrobe1': lambda: ed('p58', (130, 510, 415, 928)),
        'wardrobe2': lambda: ed('p58', (430, 510, 720, 928)), 'wardrobe3': lambda: ed('p62', (212, 498, 436, 933)),
    }
    EDI = {k: enhance(k, f()) for k, f in ed_jobs.items()}
    shutil.rmtree(TMP, ignore_errors=True)
    edd = {'plan1': page(ED, 35, 3600), 'plan2': page(ED, 36, 3600), 'warm': page(ED, 39, 3600),
           'hall': page(ED, 56, 3600, (.1, .03, .97, .56)), 'kitchen': page(ED, 70, 3600, (.13, .08, .8, .87))}
    gallery('edem', EDI, edd, EDI['facade'])
    cards('edem', [EDI['facade'], EDI['hall1'], EDI['stairs'], EDI['bath1'], EDI['wardrobe3']])

if not ONLY or 'chekhov' in ONLY:
    ch = {'section': Image.open(CH + r'\Проект.Разрез фасада по линии А-Г_ 3-5-5-3.JPG').convert('RGB'),
          'plan1': Image.open(CH + r'\Первый этаж. Назначения помещений.JPG').convert('RGB'),
          'plan2': Image.open(CH + r'\Второй этаж. Назначения помещений.JPG').convert('RGB'),
          'expl': Image.open(CH + r'\Проект.Экспликация помещений.JPG').convert('RGB')}
    ch['section'] = ch['section'].crop((0, 0, ch['section'].width, int(ch['section'].height * .95)))
    gallery('chekhov', {}, ch, ch['section'])

"""Кейсы на главной (index-inter.html) 08.11: утверждённые кадры edit-* → webp, новый порядок кейсов
(от самого красивого к слабому), новые подписи. Запуск из корня сайта."""
import json, re, sys, os
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image

SRC = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Генерации\Кейсы'

# (ключ в CASES по tab, папка, [(файл, подпись)])
ORDER = [
    ('Садовые кварталы', 'sadovye', [('living', 'Гостиная'), ('kitchen', 'Кухня-гостиная'), ('study', 'Кабинет'),
                                     ('kids', 'Детская'), ('bath', 'Санузел в камне'), ('corridor', 'Коридор')]),
    ('Клубный дом «Magnum»', 'magnum', [('living', 'Гостиная'), ('kitchen', 'Кухня с островом'),
                                        ('bedroom', 'Спальня'), ('bath', 'Мастер-ванная')]),
    ('Дом в Сокольниках', 'sokolniki', [('living', 'Гостиная · паркет ёлочкой'), ('bedroom', 'Спальня'),
                                        ('kids', 'Детская'), ('bath', 'Санузел в камне · ниши с подсветкой')]),
    ('ЖК «Вереск»', 'veresk', [('living', 'Гостиная'), ('bedroom', 'Спальня родителей'),
                              ('kids', 'Детская'), ('bath', 'Ванная')]),
    ('Холланд Парк', 'holland', [('living', 'Гостиная · балки и кирпич'), ('kitchen', 'Кухня в шпоне'),
                                 ('bedroom', 'Спальня'), ('hallway', 'Прихожая · световые линии')]),
    ('Бригантина', 'brigantina', [('living', 'Гостиная'), ('kitchen', 'Кухня'),
                                  ('bedroom', 'Спальня'), ('bath', 'Ванная')]),
    ('Will Towers', 'will', [('parquet', 'Паркет ёлочкой у панорамного окна'), ('engineering', 'Коллекторный узел')]),
]

def to_webp(src, dst, w, q):
    im = Image.open(src).convert('RGB')
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=q, method=6)

F = 'index-inter.html'
s = open(F, encoding='utf-8', newline='').read()

# 1. Картинки
imgs, thbs = [], []
for tab, folder, frames in ORDER:
    a, b = [], []
    for name, _ in frames:
        src = os.path.join(SRC, folder, f'edit-{name}.jpg')
        assert os.path.isfile(src), src
        to_webp(src, f'img/{folder}/e-{name}.webp', 1600, 80)
        to_webp(src, f'img/{folder}/e-{name}-t.webp', 520, 74)
        a.append(f'/img/{folder}/e-{name}.webp'); b.append(f'/img/{folder}/e-{name}-t.webp')
    imgs.append(a); thbs.append(b)

# 2. Порядок и подписи в CASES
m = re.search(r'(  var CASES = \[\n)(.*?)(\n  \];)', s, re.S)
lines = m.group(2).split('\n')
assert len(lines) == 7, len(lines)
by_tab = {re.search(r"tab:'([^']*)'", l).group(1): l for l in lines}
new_lines = []
for tab, folder, frames in ORDER:
    l = by_tab[tab]
    labels = json.dumps([lab for _, lab in frames], ensure_ascii=False)
    l, n = re.subn(r'photos:\[[^\]]*\]', 'photos:' + labels, l)
    assert n == 1, tab
    new_lines.append(l)
s = s[:m.start(2)] + '\n'.join(new_lines) + s[m.end(2):]

# 3. PFIMG / PFTHB: первые 7 — наши кейсы в новом порядке, хвост (запасные) не трогаем
def repl_arr(s, var, new7):
    mm = re.search(var + r' = (\[\[.*?\]\])(?=[,;])', s)
    arr = json.loads(mm.group(1))
    arr = new7 + arr[7:]
    return s[:mm.start(1)] + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + s[mm.end(1):]
s = repl_arr(s, 'PFIMG', imgs)
s = repl_arr(s, 'PFTHB', thbs)

open(F, 'w', encoding='utf-8', newline='').write(s)
print('ok', [len(x) for x in imgs])

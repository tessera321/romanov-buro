"""10.11: утверждённые кадры Codex (тёплый пол Бригантины, две ошибки), Will Towers убран из табов на главной."""
import sys, re, json
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
G = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Генерации\Сайт\2026-11-09'
def webp(src, dst, w, q=80):
    im = Image.open(src).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=q, method=6); print(dst, im.size)
webp(G + r'\brig-warm-floor.jpg', 'img/brigantina/b05.webp', 1600)
webp(G + r'\err-sockets.jpg', 'img/apt/err-sockets.webp', 1200)
webp(G + r'\err-convector.jpg', 'img/apt/err-convector.webp', 1200)

b = open('case-brigantina.html', encoding='utf-8', newline='').read()
b = b.replace('<figcaption>Кабельный тёплый пол в санузле</figcaption>',
              '<figcaption>Кабельный тёплый пол в\u00a0санузле — реконструкция по\u00a0фото объекта</figcaption>', 1)
b = b.replace('src="/img/brigantina/b05.webp"', 'src="/img/brigantina/b05.webp?v=2"').replace('data-full="/img/brigantina/b05.webp"', 'data-full="/img/brigantina/b05.webp?v=2"')
open('case-brigantina.html', 'w', encoding='utf-8', newline='').write(b)

s = open('index-inter.html', encoding='utf-8', newline='').read()
s = re.sub(r'aria-label="Фрагмент проекта:[^"]*"([^>]*?)data-bg="[^"]*"><span class="ph-label">[^<]*',
           lambda m: 'aria-label="Иллюстрация: розетки за ТВ"' + m.group(1) + 'data-bg="/img/apt/err-sockets.webp"><span class="ph-label">Иллюстрация: розетки за ТВ', s)
s = re.sub(r'aria-label="Визуализация: конвектор[^"]*"([^>]*?)data-bg="[^"]*"><span class="ph-label">[^<]*',
           lambda m: 'aria-label="Иллюстрация: внутрипольный конвектор"' + m.group(1) + 'data-bg="/img/apt/err-convector.webp"><span class="ph-label">Иллюстрация: внутрипольный конвектор', s)
assert s.count('/img/apt/err-') == 2, s.count('/img/apt/err-')
# Will Towers — убрать из табов (страница кейса и ссылка «Подробно по объектам» остаются)
m = re.search(r'(  var CASES = \[\n)(.*?)(\n  \];)', s, re.S)
lines = m.group(2).split('\n')
idx = [i for i, l in enumerate(lines) if "tab:'Will Towers'" in l]
assert len(idx) == 1
k = idx[0]; del lines[k]
lines = [l.rstrip().rstrip(',') + ',' for l in lines]; lines[-1] = lines[-1].rstrip(',')
s = s[:m.start(2)] + '\n'.join(lines) + s[m.end(2):]
for var in ('PFIMG', 'PFTHB'):
    mm = re.search(var + r' = (\[\[.*?\]\])(?=[,;])', s)
    arr = json.loads(mm.group(1)); assert any('/will/' in u for u in arr[k]); del arr[k]
    s = s[:mm.start(1)] + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + s[mm.end(1):]
open('index-inter.html', 'w', encoding='utf-8', newline='').write(s)
print('cases', len(lines))

import sys, os
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image
src = r'C:\Users\user\DAVE\projects\Бюро Романовъ\07 Фото и медиа\Генерации\Сайт\2026-11-13\com'
# имена с «hero-v9» — чтобы работали те же правила кадрирования, что на «Ремонте квартир»
h = Image.open(src + r'\hero-com-A.png').convert('RGB').resize((1672, 941), Image.LANCZOS)
h.save('img/com/hero-v9-com.webp', 'WEBP', quality=84, method=6)
for w in (640, 960, 1280):
    h.resize((w, round(941 * w / 1672)), Image.LANCZOS).save('img/com/hero-v9-com-%d.webp' % w, 'WEBP', quality=82, method=6)
for a, b in (('ally-com-A.png', 'ally-v3.webp'), ('founder-com-A.png', 'founder-v4.webp'), ('final-com-A.png', 'final-v4.webp')):
    Image.open(src + '\\' + a).convert('RGB').save('img/com/' + b, 'WEBP', quality=84, method=6)

f = 'commerce-inter.html'
s = open(f, encoding='utf-8', newline='').read()
def once(x, y):
    global s
    assert s.count(x) == 1, (s.count(x), x[:80]); s = s.replace(x, y)
once('<div class="photo hero7-photo"><img src="/img/com/hero-office.webp" srcset="/img/com/hero-office-640.webp 640w, /img/com/hero-office-960.webp 960w, /img/com/hero-office-1280.webp 1280w, /img/com/hero-office.webp 1672w"',
     '<div class="photo hero7-photo hero-apt"><img src="/img/com/hero-v9-com.webp" srcset="/img/com/hero-v9-com-640.webp 640w, /img/com/hero-v9-com-960.webp 960w, /img/com/hero-v9-com-1280.webp 1280w, /img/com/hero-v9-com.webp 1672w"')
once('data-bg="/img/com/ally-plan.webp"', 'data-bg="/img/com/ally-v3.webp"')
once('data-bg="/img/apt/founder-v4.webp"', 'data-bg="/img/com/founder-v4.webp"')
once('data-bg="/img/apt/final-v4.webp"', 'data-bg="/img/com/final-v4.webp"')
s = s.replace('aria-label="Владимир Романов" style="background-position:50% 8%"', 'aria-label="Владимир Романов за барной стойкой готового ресторана" style="background-position:50% 8%"')
# hero-founder позиционирование по фото — тот же скрипт, что на «Ремонте квартир»
idx = open('index-inter.html', encoding='utf-8').read()
a = idx.index('<script id="hf-pos">'); b = idx.index('</script>', a) + 9
assert 'id="hf-pos"' not in s
k = s.rindex('</body>'); s = s[:k] + idx[a:b] + '\n' + s[k:]
open(f, 'w', encoding='utf-8', newline='').write(s)
for n in os.listdir('img/com'):
    if 'v9-com' in n or n in ('ally-v3.webp', 'founder-v4.webp', 'final-v4.webp'):
        print(n, os.path.getsize('img/com/' + n))

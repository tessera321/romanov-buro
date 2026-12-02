"""12.11: графитовые портреты, шапка, убрать «Подробно по объектам», скрыть отзывы, вёрстка 901–1180."""
import re, glob
files = sorted(glob.glob('*.html'))
for f in files:
    s = open(f, encoding='utf-8', newline='').read(); o = s
    s = s.replace('/img/apt/hero-v5', '/img/apt/hero-v6')
    s = re.sub(r'style="background-position:72% 30%" data-bg="/img/apt/final-v2\.webp"',
               'style="background-position:50% 18%" data-bg="/img/apt/final-v3.webp"', s)
    assert 'final-v2' not in s, f
    s = s.replace('.hdr.gl.open{background:rgba(14,14,14,.97)!important;box-shadow:0 0 0 100vmax rgba(0,0,0,.6)}',
                  '.hdr.gl.open{background:rgba(28,28,28,.97)!important;box-shadow:0 0 0 100vmax rgba(28,28,28,.55)}')
    s = re.sub(r'\s*<nav class="pf-links"[^>]*>.*?</nav>', '', s, flags=re.S)
    if s != o:
        open(f, 'w', encoding='utf-8', newline='').write(s); print('changed', f)
s = open('index-inter.html', encoding='utf-8', newline='').read()
s = s.replace('<section class="reviews" id="reviews">', '<section class="reviews" id="reviews" hidden>', 1)
assert 'id="reviews" hidden' in s
open('index-inter.html', 'w', encoding='utf-8', newline='').write(s)

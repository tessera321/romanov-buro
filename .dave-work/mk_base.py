import sys, importlib.util, re
spec = importlib.util.spec_from_file_location('cd', '.dave-work/css_diff.py')
src = open('.dave-work/css_diff.py', encoding='utf-8').read()
src = src[:src.index('a, b = rules')]
ns = {}; exec(src, ns)
a = ns['rules']('commerce-inter.html'); b = set(ns['rules']('doma-inter.html'))
INC = [
 r'^\.eng-main \.eng-grid$', r'^\.founder-sec$', r'^\.eng \.eng-grid$', r'^\.route8 > \.container > h2$',
 r'^\.acc ', r'^\.acc\.open', r'^\.ally-grid$', r'^\.standard \.standard-(aside|grid)', r'^\.pf-panel', r'^\.pf-info',
 r'^\.pf-nav', r'^html body \.eng ', r'^html body \.price-truth', r'^\.err-card', r'^\.hero7 h1$',
 r'^\.geo-map', r'^\.lm-card \.lm-', r'^html body \.lm-card\.wide:has\(\.lm-chkimg\), html body \.price-truth \.pt-check$',
 r'^\[class\*="ground-pane"\]$', r'^\.pf-wl', r'^html body \.pt-check$', r'^html body \.hero7-scrim$',
 r'^\.errors \.err-cost', r'^html body \.hero7 \.hero7-inner h1$', r'^#quizForm \.quiz-form-title', r'^\.quiz-form\.active$',
]
out = []
for m, sel, body in a:
    if (m, sel, body) in b: continue
    if any(re.search(p, sel) for p in INC):
        if 'pf-more' in sel or 'lm-chkimg' in sel and 'pt-check' not in sel: continue
        out.append((m, sel, body))
lines = ['/*dx1122b*/', '/* «Дома»: базовая раскладка блоков как на «Коммерции» и «Ремонте квартир» */']
for m, sel, body in out:
    r = sel + '{' + body + '}'
    if m:
        r = r
        for mm in reversed(m.split(' @')):
            mm = mm if mm.startswith('@') else '@' + mm
            r = mm + '{' + r + '}'
    lines.append(r)
lines += ['/* кнопка «Рассчитать похожий» на всю ширину: страниц кейсов по домам пока нет */',
          '.pf-nav .pf-calc{grid-column:1/-1;grid-row:1;width:100%!important;min-width:0}', '/*/dx1122b*/']
open('.dave-work/dx1122b.css', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(len(out))

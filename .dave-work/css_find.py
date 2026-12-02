"""Печатает CSS-правила страницы, где селектор содержит подстроку, с контекстом @media."""
import sys, re
f, pats = sys.argv[1], sys.argv[2:]
s = open(f, encoding='utf-8').read()
css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
# простой парсер
i = 0; stack = []; out = []
tok = re.compile(r'([^{}]+)\{|\}')
pos = 0
while True:
    m = re.search(r'[{}]', css[pos:])
    if not m: break
    j = pos + m.start()
    if css[j] == '{':
        sel = css[pos:j].strip()
        if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container'):
            stack.append(sel); pos = j + 1; continue
        # read body
        k = css.find('}', j)
        body = css[j+1:k]
        if sel.startswith('@keyframes') or sel.startswith('@font-face'):
            # skip nested keyframes
            depth=1; q=j+1
            while depth:
                c=css[q]
                if c=='{': depth+=1
                elif c=='}': depth-=1
                q+=1
            pos=q; continue
        if any(p in sel for p in pats):
            out.append((' | '.join(stack) or '-') + '  ' + sel + '{' + body.strip() + '}')
        pos = k + 1
    else:
        if stack: stack.pop()
        pos = j + 1
print('\n'.join(out))

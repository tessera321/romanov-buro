"""Правила CSS, которые есть в A и нет в B (по паре @media + селектор + тело)."""
import re, sys

def rules(path):
    s = open(path, encoding='utf-8').read()
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []
    i, n = 0, len(css)
    def parse(i, media, depth):
        buf = ''
        while i < n:
            c = css[i]
            if c == '{':
                sel = buf.strip(); buf = ''
                if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container'):
                    i = parse(i + 1, (media + ' ' + sel).strip(), depth + 1)
                    continue
                j = i + 1; d = 1
                while d:
                    if css[j] == '{': d += 1
                    elif css[j] == '}': d -= 1
                    j += 1
                body = css[i + 1:j - 1].strip()
                out.append((re.sub(r'\s+', ' ', media), re.sub(r'\s+', ' ', sel), re.sub(r'\s+', ' ', body)))
                i = j; continue
            if c == '}':
                return i + 1
            if c == ';' and buf.strip().startswith('@'):
                buf = ''; i += 1; continue
            buf += c; i += 1
        return i
    parse(0, '', 0)
    return out

a, b = rules(sys.argv[1]), rules(sys.argv[2])
bs = set(b)
flt = sys.argv[3:]
for r in a:
    if r not in bs and (not flt or any(f in r[1] or f in r[2] for f in flt)):
        print((r[0] + '  ' if r[0] else '') + r[1] + '{' + r[2][:180] + '}')

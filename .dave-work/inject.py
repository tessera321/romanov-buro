"""Вставляет/обновляет блок CSS с маркерами в конец <style> страниц. argv: css-файл, страницы..."""
import sys
css = open(sys.argv[1], encoding='utf-8').read().strip()
start = css.split('\n', 1)[0]
end = css.rsplit('\n', 1)[1]
for f in sys.argv[2:]:
    s = open(f, encoding='utf-8', newline='').read()
    if start in s:
        i = s.find(start)
        j = s.find(end, i) + len(end)
        s = s[:i] + css + s[j:]
    else:
        k = s.find('</style>')
        s = s[:k] + '\n' + css + '\n' + s[k:]
    open(f, 'w', encoding='utf-8', newline='').write(s)
    print('ok', f)

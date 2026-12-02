import re, sys, os, glob
root = sys.argv[1]
fcss = open(os.path.join(root, '.dave-work/fonts.css'), encoding='utf-8').read()
fcss = re.sub(r'\s*([{};:,])\s*', r'\1', fcss).replace(';}', '}')
pre = ('<link rel="preload" href="/fonts/wix-display-cyrillic.woff2" as="font" type="font/woff2" crossorigin>\n'
       '<link rel="preload" href="/fonts/wix-text-400-cyrillic.woff2" as="font" type="font/woff2" crossorigin>')
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    s, a = re.subn(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\r?\n?', '', s)
    s, b = re.subn(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\r?\n?', '', s)
    s, c = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', lambda m: pre, s)
    s, d = re.subn(r'<style>', lambda m: '<style>' + fcss, s, count=1)
    assert (a, b, c, d) == (1, 1, 1, 1), (p, a, b, c, d)
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')

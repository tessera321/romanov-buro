import sys, os, glob
root = sys.argv[1]
TAGS = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
        '<link rel="manifest" href="/site.webmanifest">\n'
        '<meta name="theme-color" content="#181817">\n')
for p in sorted(glob.glob(os.path.join(root, '*.html'))):
    s = open(p, encoding='utf-8', newline='').read()
    if 'href="/favicon.svg"' in s:
        continue
    i = s.find('<link rel="preload" href="/fonts/')
    assert i > 0, p
    s = s[:i] + TAGS + s[i:]
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')

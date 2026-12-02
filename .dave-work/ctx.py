import sys, re
f, pat = sys.argv[1], sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 200; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 10
s = open(f, encoding='utf-8').read()
for i, m in enumerate(re.finditer(pat, s)):
    if i >= mx: break
    print('--', m.start(), repr(s[max(0, m.start()-w):m.end()+w]))

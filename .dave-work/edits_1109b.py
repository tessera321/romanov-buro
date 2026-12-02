import re
f='index-inter.html'; s=open(f,encoding='utf-8',newline='').read()
W=r'[\s ]+'
def ph(t): return W.join(re.escape(w) for w in t.split(' '))
n=0
s,k=re.subn(r'(<h2 class="reveal">)('+ph('Я знаю слабые места вашего застройщика')+r')'+W+'('+ph('до того, как вскрою стены')+r')(</h2>)', r'\1\2 <span class="tone">\3</span>\4', s); n+=k
s,k=re.subn(r'style="max-width:26ch">('+ph('Две ошибки из моего чек-листа,')+r')'+W+'('+ph('которые сэкономили клиентам 300 000 ₽ ещё до старта работ')+r')</h2>', r'style="max-width:30ch">\1 <span class="tone">\2</span></h2>', s); n+=k
m=re.search(r'(<section class="ally">\s*<div class="container">\s*)(<div class="ally-grid">.*?</div>\s*<div>\s*)(<span class="label-sm reveal">Моя роль.*?</span>\s*<h2 class="reveal">.*?</h2>\s*<p class="lead-p reveal">.*?</p>\s*)', s, re.S)
if m:
    s=s[:m.start()]+m.group(1)+'<div class="sec-head">'+m.group(3).strip()+'</div>\n    '+m.group(2)+s[m.end():]; n+=1
s=s.replace('/*ix1109*/','/*ix1109*/\n.r9v .r9-tabs{align-items:start!important}',1) if '.r9v .r9-tabs{align-items:start' not in s else s
open(f,'w',encoding='utf-8',newline='').write(s); print(n)

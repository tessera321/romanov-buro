p = '.dave-work/lt1113.css'
s = open(p, encoding='utf-8').read()
s = s.replace('top:-90px!important;bottom:auto!important;height:calc(100% + 90px)!important', 'top:-56px!important;bottom:auto!important;height:calc(100% + 56px)!important')
old = """.portfolio .pf-tabs{scrollbar-width:thin;scrollbar-color:rgba(181,161,138,.6) rgba(245,240,232,.08);padding-bottom:12px!important}
.portfolio .pf-tabs::-webkit-scrollbar{display:block!important;height:4px}
.portfolio .pf-tabs::-webkit-scrollbar-thumb{background:rgba(181,161,138,.6);border-radius:4px}
"""
new = """.portfolio .pf-tabs{margin-bottom:12px!important;cursor:grab}
.portfolio .pf-tabs.pf-more-r{-webkit-mask-image:linear-gradient(90deg,#000 84%,transparent);mask-image:linear-gradient(90deg,#000 84%,transparent)}
.portfolio .pf-tabs.pf-more-l.pf-more-r{-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 84%,transparent);mask-image:linear-gradient(90deg,transparent,#000 10%,#000 84%,transparent)}
.portfolio .pf-tabs.pf-more-l:not(.pf-more-r){-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%);mask-image:linear-gradient(90deg,transparent,#000 10%)}
.pf-tabbar{display:block;position:relative;height:3px;border-radius:3px;background:rgba(245,240,232,.12);margin:0 0 clamp(24px,3vw,36px);cursor:pointer;touch-action:none}
.pf-tabbar::before{content:"";position:absolute;left:0;right:0;top:-8px;bottom:-8px}
.pf-tabbar[hidden]{display:none}
.pf-tabbar i{position:absolute;top:0;bottom:0;border-radius:3px;background:var(--bronze)}
"""
assert old in s
s = s.replace(old, new)
a = ".standard .standard-grid>div>.todo{grid-column:1/-1}\n"
assert a in s
s = s.replace(a, a + ".standard .standard-grid .rules>li{border-bottom:0!important}\n")
s = s.replace("/*lt1113*/\n", "/*lt1113*/\n.pf-tabbar{display:none}\n", 1)
open(p, 'w', encoding='utf-8').write(s)

js = open('.dave-work/pftabs.js', encoding='utf-8').read().strip()
f = 'index-inter.html'
h = open(f, encoding='utf-8', newline='').read()
assert 'id="pf-tabbar"' not in h
k = h.rfind('</body>')
h = h[:k] + js + '\n' + h[k:]
open(f, 'w', encoding='utf-8', newline='').write(h)
print('ok')

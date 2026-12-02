p = '.dave-work/lt1113.css'
s = open(p, encoding='utf-8').read()

def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b)

# цифры кейса — статусы
rep("/*lt1113*/\n.pf-tabbar{display:none}\n",
    "/*lt1113*/\n.pf-tabbar{display:none}\n.pf-facts[hidden]{display:none!important}\n"
    ".pf-chips .pf-st{color:var(--text-muted)}\n.pf-chips .pf-st b{color:var(--text-primary);font-weight:600}\n")

# подсказка шторки — по нижнему краю фото
rep(".compare .cmp-hint{grid-column:1;grid-row:3;justify-content:flex-start;text-align:left;margin:22px 0 0;align-items:flex-start}",
    ".compare .cmp-hint{grid-column:1;grid-row:3;justify-content:flex-start;text-align:left;margin:22px 0 0!important;align-items:flex-start;align-self:end}")
rep(".compare .cmp-grid{grid-column:2;grid-row:1/4;display:block;margin-top:0;align-self:center}",
    ".compare .cmp-grid{grid-column:2;grid-row:1/4;display:block;margin-top:0;align-self:end}")

# итог квиза: 1920 — снова 2 колонки, одна колонка только на 1024
rep("@media (min-width:901px) and (max-width:1180px),(min-width:1681px) and (max-width:2199px){\n#quizForm",
    "@media (min-width:901px) and (max-width:1180px){\n#quizForm")

# стандарт на 1024: слева договор, кнопка, ИП; справа пункты 2×3
old_std = s[s.index("@media (min-width:901px) and (max-width:1180px){\n.standard .standard-grid{"):]
old_std = old_std[:old_std.index("}\n}\n") + 4]
new_std = """@media (min-width:901px) and (max-width:1180px){
.standard .standard-grid{grid-template-columns:minmax(0,5fr) minmax(0,7fr)!important;grid-template-rows:auto auto auto 1fr;column-gap:clamp(28px,3.4vw,44px)!important;row-gap:0!important;align-items:start!important}
.standard .standard-grid>div:nth-child(2),.standard .standard-grid .standard-aside{display:contents!important}
.standard .standard-grid .ctr{grid-column:1;grid-row:1;margin:0!important;padding:0!important;width:100%}
.standard .standard-grid .contract-btn{grid-column:1;grid-row:2;margin:28px 0 0!important;justify-self:start}
.standard .standard-grid .ip-note{grid-column:1;grid-row:3;margin:24px 0 0!important}
.standard .standard-grid .rules{grid-column:2;grid-row:1/5;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:28px;margin:0}
.standard .standard-grid .rules>li{grid-template-columns:minmax(0,1fr)!important;row-gap:6px!important;column-gap:0!important;padding-block:20px!important;border-bottom:0!important}
.standard .standard-grid .rules>li:nth-child(-n+2){border-top:0!important;padding-top:0!important}
.standard .standard-grid .rule::before{padding-top:0!important;font-size:.82rem!important;line-height:1.2}
.standard .standard-grid .rule h3{font-size:1.08rem!important}
.standard .standard-grid>div>.todo{grid-column:1/-1}
}
"""
s = s.replace(old_std, new_std)

# цена на 1024: пункты по строкам парами
rep(".price-sec .price-split ul{grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-auto-flow:column;column-gap:28px;grid-template-rows:repeat(5,auto)}\n.price-sec .price-split .extra ul{grid-template-rows:repeat(2,auto)}",
    ".price-sec .price-split ul{grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-auto-flow:row;column-gap:28px;align-items:start}")
open(p, 'w', encoding='utf-8').write(s)
print('ok')

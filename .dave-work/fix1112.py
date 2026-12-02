p = '.dave-work/lt1112.css'
s = open(p, encoding='utf-8').read()
rm = [
".team-founder{grid-template-columns:minmax(0,5fr) minmax(0,7fr)!important;column-gap:var(--cg,28px)!important;row-gap:0!important;align-items:start!important}\n",
".team-founder>.founder-video{grid-column:1!important;grid-row:1/7!important;min-height:380px!important;height:100%!important;align-self:stretch!important}\n",
".team-founder>.founder-info{display:contents!important}\n",
".team-founder>.founder-info>:not(.founder-facts){grid-column:2!important}\n",
".team-founder>.founder-info>.founder-facts{grid-column:1/-1!important;grid-row:7!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;margin:28px 0 0!important;padding-top:0!important}\n",
".founder-info .founder-facts>div{grid-template-columns:1fr!important;row-gap:10px!important;align-items:start!important;align-content:start!important}\n",
".founder-info .founder-facts>div p{grid-column:auto!important}\n",
"@media (min-width:981px){\n.hero-apt .hero-founder{left:auto!important;right:clamp(16px,2.2vw,48px)!important;max-width:340px!important}\n}\n",
]
for r in rm:
    assert r in s, r[:70]
    s = s.replace(r, '')
open(p, 'w', encoding='utf-8').write(s)
print('lt1112 updated')

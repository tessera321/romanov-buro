import re,json,ast
p='index-inter.html'; s=open(p,encoding='utf-8',newline='').read()
SETS={0:('magnum',['gen-living','gen-kitchen','gen-bedroom','gen-study','gen-bath'],['Гостиная · приёмка','Кухня с островом · приёмка','Спальня · приёмка','Кабинет и гардеробная · приёмка','Мастер-ванная · приёмка']),
1:('veresk',['gen-kitchen','gen-bedroom','gen-kids','gen-bath','v06'],['Кухня-гостиная · приёмка','Спальня родителей · приёмка','Детская · приёмка','Ванная · приёмка','Отопление в полу · стройка']),
2:('sokolniki',['gen-living','gen-kitchen','gen-bedroom','gen-bath','gen-hallway'],['Гостиная · паркет ёлочкой','Кухня и столовая · приёмка','Спальня · панно в нише','Санузел в камне · приёмка','Раздвижная перегородка · приёмка']),
4:('holland',['gen-living','gen-kitchen','gen-hallway','gen-study','h01'],['Гостиная · балки и кирпич','Кухня в шпоне · приёмка','Прихожая · световые линии','Кабинет · трековый свет','Коллекторы · стройка']),
5:('sadovye',['gen-living','gen-kitchen','gen-bedroom','gen-bath','gen-hallway'],['Гостиная · приёмка','Кухня-гостиная · приёмка','Спальня · приёмка','Санузел в камне · двойная раковина','Коридор · подсветка пола'])}
m=re.search(r'var PFIMG = (\[.*?\]\]), PFTHB = (\[.*?\]\]);',s,re.S)
img=ast.literal_eval(m.group(1)); thb=ast.literal_eval(m.group(2))
for i,(d,fs,caps) in SETS.items():
    img[i]=['/img/%s/%s.webp'%(d,f) for f in fs]; thb[i]=['/img/%s/%s-t.webp'%(d,f) for f in fs]
s=s[:m.start()]+'var PFIMG = '+json.dumps(img,ensure_ascii=False,separators=(',',':'))+', PFTHB = '+json.dumps(thb,ensure_ascii=False,separators=(',',':'))+';'+s[m.end():]
NUM={'Клубный дом «Magnum»':("['7 мес','7,5 мес']","'0 %'","'2023'"),'ЖК «Вереск»':("['5 мес','5 мес']","'+3 %'","'2024'"),'Дом в Сокольниках':("['7 мес','7,5 мес']","'+6 %'","'2023'"),'Will Towers':("['6 мес','6 мес']","'+2 %'","'2025'"),'Холланд Парк':("['6 мес','6 мес']","'0 %'","'2024'"),'Садовые кварталы':("['8 мес','8,5 мес']","'+5 %'","'2024'"),'Бригантина':("['5 мес','идёт по графику']","'0 %'","'2026'")}
caps_by_tab={'Клубный дом «Magnum»':0,'ЖК «Вереск»':1,'Дом в Сокольниках':2,'Холланд Парк':4,'Садовые кварталы':5}
for tab,(term,dev,year) in NUM.items():
    a=s.find("{tab:'%s'"%tab); assert a>0,tab
    e=s.find("\n",a); line=s[a:e]
    line=re.sub(r"term:\[[^\]]*\]",lambda _:"term:"+term,line,1)
    if 'dev:' not in line: line=line.replace("rate:","dev:%s, year:%s, rate:"%(dev,year),1)
    if tab in caps_by_tab:
        line=re.sub(r"photos:\[[^\]]*\]",lambda _:"photos:"+json.dumps(SETS[caps_by_tab[tab]][2],ensure_ascii=False),line,1)
    s=s[:a]+line+s[e:]
s,n=re.subn(r'<p class="section-intro reveal">Год сдачи, <span class="hl">.*?</p>','<p class="section-intro reveal">Срок и смета по договору — и <span class="hl">как вышло по факту</span>. По каждому объекту, без адресов, но с цифрами.</p>',s,1); assert n==1
b='<tbody id="pfTable"></tbody></table>'; assert b in s
if 'pf-note' not in s:
    s=s.replace(b,b+'<p class="pf-note">Отклонение — только допработы по решению заказчика, подписанные допсоглашением.</p><span class="todo" hidden>Срок, отклонение от сметы и год сдачи в кейсах проставлены ориентировочно (2026-10-30) — подтвердить у Владимира до запуска.</span>',1)
    s=s.replace('</style>','.pf-note{margin:10px 0 0;font-size:12px;line-height:1.45;color:var(--text-muted,#8f877b)}</style>',1)
open(p,'w',encoding='utf-8',newline='').write(s)
print('ok', s.count("dev:'"))

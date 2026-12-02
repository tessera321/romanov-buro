import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F=r'C:\Users\user\DAVE\projects\Бюро Романовъ\02 Бренд\Шаблоны и печать\Fonts'
def font(w,s): return ImageFont.truetype(os.path.join(F,'Manrope-%d.ttf'%w),s)
CREAM=(244,239,230,255); INK=(40,38,35,255); MUTE=(130,122,110,255); BRONZE=(181,161,138,255); BAND=(226,214,196,255); GRID=(214,205,190,255)
W,H=1400,960
def head(d,title,sub):
    d.text((70,58),'БЮРОРОМАНОВЪ',font=font(600,30),fill=INK)
    d.line((330,76,W-260,76),fill=BRONZE,width=3)
    d.text((W-230,62),'Образец документа',font=font(400,20),fill=MUTE)
    d.text((70,118),title,font=font(400,74),fill=INK)
    d.text((72,206),sub,font=font(400,28),fill=MUTE)
def smeta():
    im=Image.new('RGBA',(W,H),CREAM); d=ImageDraw.Draw(im); head(d,'СМЕТА','Перечень и стоимость работ · квартира 84 м²')
    cols=[70,140,760,880,1020,1160,W-70]; y=270
    d.rectangle((70,y,W-70,y+46),fill=BAND)
    for x,t in zip(cols[1:],['Наименование работ','Ед.','Объём','Цена','Сумма']): d.text((x+12,y+11),t,font=font(600,22),fill=INK)
    rows=[('Демонтажные работы',),('Демонтаж стяжки','м²','84','455','38 220'),('Вынос и утилизация мусора','т','6','2 900','17 400'),('Черновые работы',),('Возведение перегородок','м²','62','1 950','120 900'),('Штукатурка стен по маякам','м²','248','980','243 040'),('Стяжка пола полусухая','м²','84','1 150','96 600'),('Инженерные системы',),('Электромонтаж, точки','шт.','146','1 850','270 100'),('Разводка водоснабжения','точ.','18','4 600','82 800'),('Чистовая отделка',),('Облицовка керамогранитом','м²','56','3 900','218 400'),('Покраска стен в 2 слоя','м²','248','1 020','252 960')]
    y+=46; n=1
    for r in rows:
        if len(r)==1:
            d.rectangle((70,y,W-70,y+40),fill=(236,227,212,255)); d.text((82,y+8),r[0],font=font(600,22),fill=(120,100,75,255)); y+=40; continue
        d.text((cols[0]+16,y+9),str(n),font=font(400,21),fill=MUTE)
        for x,t in zip(cols[1:],r): d.text((x+12,y+9),t,font=font(400,22),fill=INK)
        d.line((70,y+42,W-70,y+42),fill=GRID,width=1); y+=42; n+=1
    d.rectangle((70,y+14,W-70,y+64),fill=(48,46,43,255)); d.text((86,y+25),'Итого по смете работ',font=font(600,24),fill=CREAM); d.text((W-260,y+25),'3 249 740 ₽',font=font(600,24),fill=(205,190,170,255))
    return im
def grafik():
    im=Image.new('RGBA',(W,H),CREAM); d=ImageDraw.Draw(im); head(d,'ГРАФИК РАБОТ','Этапы ремонта и сроки по неделям')
    x0,y0=430,270; cw=(W-70-x0)/16
    d.rectangle((70,y0,W-70,y0+46),fill=BAND); d.text((82,y0+11),'Этап',font=font(600,22),fill=INK)
    for i in range(16): d.text((x0+i*cw+cw/2-8,y0+11),str(i+1),font=font(600,20),fill=INK)
    tasks=[('Демонтаж',0,1),('Перегородки',1,2),('Электрика черновая',2,3),('Сантехника черновая',2,3),('Штукатурка',4,3),('Стяжка пола',6,2),('Плитка и керамогранит',8,3),('Шпаклёвка и покраска',9,3),('Напольные покрытия',11,2),('Двери и плинтусы',12,2),('Чистовая электрика',13,2),('Клининг и сдача',15,1)]
    y=y0+46
    for t,s,l in tasks:
        d.text((82,y+11),t,font=font(400,22),fill=INK)
        for i in range(17): d.line((x0+i*cw,y,x0+i*cw,y+46),fill=GRID,width=1)
        d.rounded_rectangle((x0+s*cw+4,y+14,x0+(s+l)*cw-4,y+32),radius=4,fill=BRONZE)
        d.line((70,y+46,W-70,y+46),fill=GRID,width=1); y+=46
    d.text((82,y+22),'Платёж по акту — раз в 7–10 дней после фотоотчёта',font=font(400,22),fill=MUTE)
    return im
def place(canvas,sheet,angle,xy,scale):
    s=sheet.resize((int(W*scale),int(H*scale)),Image.LANCZOS).rotate(angle,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',s.size,(0,0,0,0)); a=s.split()[3].point(lambda v:int(v*0.55))
    shadow=Image.new('RGBA',s.size,(0,0,0,255)); shadow.putalpha(a); shadow=shadow.filter(ImageFilter.GaussianBlur(22))
    canvas.alpha_composite(shadow,(xy[0]+10,xy[1]+26)); canvas.alpha_composite(s,xy)
C=Image.new('RGBA',(1600,1180),(0,0,0,0))
place(C,smeta(),2,(40,40),0.78)
place(C,grafik(),-0.6,(470,300),0.78)
bb=C.getbbox(); C=C.crop((max(bb[0]-30,0),max(bb[1]-20,0),min(bb[2]+30,C.width),min(bb[3]+50,C.height)))
C.resize((900,int(C.height*900/C.width)),Image.LANCZOS).save('img/quiz/docs-mock3.webp','WEBP',quality=88,method=6)
C.resize((300,int(C.height*300/C.width)),Image.LANCZOS).save('img/quiz/gift-smeta2.webp','WEBP',quality=88,method=6)
C.convert('RGB').save('.dave-work/docs-mock3-preview.jpg')
print(C.size)

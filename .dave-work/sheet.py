import sys, glob, os
sys.path.insert(0, os.path.expandvars(r'%APPDATA%\DAVE\pypkgs'))
from PIL import Image, ImageDraw
files=sorted(glob.glob(sys.argv[1]))
out=sys.argv[2]; W=int(sys.argv[3]) if len(sys.argv)>3 else 360
cols=4; th=[]
for f in files:
    im=Image.open(f).convert('RGB'); im.thumbnail((W,W)); th.append((f,im))
rows=(len(th)+cols-1)//cols
S=Image.new('RGB',(cols*(W+10),rows*(W+30)),'white'); d=ImageDraw.Draw(S)
for k,(f,im) in enumerate(th):
    x=(k%cols)*(W+10); y=(k//cols)*(W+30); S.paste(im,(x,y)); d.text((x+2,y+W+4),f'{k+1}: {os.path.basename(f)[-24:]} {Image.open(f).size}',fill='black')
S.save(out,quality=85); print(out,len(th))

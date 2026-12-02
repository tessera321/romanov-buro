import sys, os, glob
sys.path.insert(0, r'C:\Users\user\AppData\Roaming\DAVE\pypkgs')
from PIL import Image, ImageDraw
fs = [f for d in ('marcelo','falmec','polar') for f in sorted(glob.glob('img/%s/[mfp][0-9][0-9].webp' % d))]
W, H = 300, 200
cols = 6
S = Image.new('RGB', (cols*W, ((len(fs)+cols-1)//cols)*(H+18)), 'black')
dr = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); sz = im.size; im.thumbnail((W, H))
    x, y = (i % cols)*W, (i//cols)*(H+18)
    S.paste(im, (x, y)); dr.text((x+4, y+H+2), os.path.basename(f) + ' %dx%d' % sz, fill='white')
S.save(os.path.join(os.getcwd(), '.dave-work', 'shots', 'cand.jpg'), quality=80)
print(len(fs))

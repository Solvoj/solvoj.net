"""Scenes for the website's label screenshots: a tray label, a pallet placard and an S10 registered label.
Same geometry as scenes.package_label: the barcode spans 78% of the strip, centred, where fakeLabel's outline goes."""
import os,sys
sys.path.insert(0,os.path.join(os.environ.get('IMB_REPO','../imb-reader-android'),'tools','emulator'))
sys.path.insert(0,os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from scenes import CANVAS, STRIP, K, strip_centre, downscale
from code128 import encode

def font(size):
    for f in ['/System/Library/Fonts/Supplemental/Arial Bold.ttf','/System/Library/Fonts/Helvetica.ttc']:
        if os.path.exists(f): return ImageFont.truetype(f, size*K)
    return ImageFont.load_default(size=size*K)

def label(bg, card, lines_above, text, human, lines_below=(), badge=None):
    img=Image.new('RGB',(CANVAS[0]*K,CANVAS[1]*K),bg); d=ImageDraw.Draw(img)
    cx,cy,_=strip_centre(); strip=STRIP[1]-STRIP[0]; ink=(25,25,25)
    left,right=cx-strip*0.46,cx+strip*0.46
    d.rectangle([left*K,(cy-250)*K,right*K,(cy+170)*K],fill=card)
    for x,y,s,size in lines_above: d.text((x(left,right,cx)*K,(cy+y)*K),s,font=font(size),fill=ink)
    if badge: badge(d,left,right,cy,ink)
    bars=encode(text); modules=sum(int(n) for n in bars); module=strip*0.78/modules; x=cx-strip*0.39
    for i,n in enumerate(bars):
        if i%2==0: d.rectangle([x*K,(cy-38)*K,(x+int(n)*module)*K-1,(cy+38)*K],fill=ink)
        x+=int(n)*module
    f=font(15); w=d.textlength(human,font=f)/K
    d.text(((cx-w/2)*K,(cy+48)*K),human,font=f,fill=ink)
    for x,y,s,size in lines_below: d.text((x(left,right,cx)*K,(cy+y)*K),s,font=font(size),fill=ink)
    return downscale(img)

L=lambda off: (lambda l,r,c: l+off)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
label((190,196,200),(250,250,247),
  [(L(20),-235,'WASHINGTON DC 20260',22),(L(20),-200,'FCM LTR 5D AUTO',22),(L(20),-150,'IMB SCANNER  TESTVILLE NJ 07070',11)],
  '202602421123456000000451','2026 0242 1123 4560 0000 0451').save(f'{out}/15_tray_label.png')
label((176,150,110),(250,250,247),
  [(L(20),-238,'PALLET',30),(L(20),-196,'MXD WASHINGTON DC 202',20),(L(20),-160,'FCM LTR  AUTO  1 OF 12',14)],
  '99M123456ABC123456789','99M 123456 ABC123456789',
  [(L(20),90,'IMB SCANNER  1 SAMPLE WAY  TESTVILLE NJ 07070',10)]).save(f'{out}/16_pallet_placard.png')
def rbadge(d,left,right,cy,ink):
    d.rectangle([(left+18)*K,(cy-232)*K,(left+78)*K,(cy-172)*K],outline=ink,width=3*K)
    d.text(((left+34)*K,(cy-230)*K),'R',font=font(44),fill=ink)
label((236,234,228),(250,250,247),
  [(L(96),-228,'REGISTERED',22),(L(96),-198,'RECOMMANDÉ',14),(L(20),-140,'FROM: UNITED STATES',12)],
  'RR123456785US','RR 123 456 785 US',badge=rbadge).save(f'{out}/17_s10_registered.png')
print('ok')

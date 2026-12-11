from pathlib import Path
import math
import fitz
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/pdfs/first-sound-word-search.pdf'
W, H = A4
INK = HexColor('#202722')
MID = HexColor('#49534d')
LIGHT = HexColor('#c8cec9')
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
FONT = 'HeiseiKakuGo-W5'
DESC = '絵を見て、言葉の最初の音と文字を考え、指定の音で始まる絵を選ぶ10ページのプリントです。'
RIGHTS = '大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。'
# Each page has exactly one correct answer; labels disambiguate picture names.
PAGES = [
 ('あ', [('あめ','rain'),('いぬ','dog'),('うし','cow')]),
 ('い', [('いちご','strawberry'),('ねこ','cat'),('かさ','umbrella'),('あめ','rain')]),
 ('う', [('うさぎ','rabbit'),('くつ','shoes'),('りんご','apple'),('ほし','star')]),
 ('え', [('えんぴつ','pencil'),('かめ','turtle'),('くま','bear'),('さかな','fish'),('いちご','strawberry')]),
 ('お', [('おにぎり','riceball'),('ねこ','cat'),('くつ','shoes'),('りんご','apple'),('ふね','boat')]),
 ('か', [('かさ','umbrella'),('たこ','octopus'),('りんご','apple'),('いぬ','dog'),('ほし','star'),('うさぎ','rabbit')]),
 ('さ', [('さかな','fish'),('ねこ','cat'),('ふね','boat'),('くつ','shoes'),('まくら','pillow'),('りんご','apple')]),
 ('と', [('とけい','clock'),('かさ','umbrella'),('くま','bear'),('ひこうき','airplane'),('りんご','apple'),('ねこ','cat')]),
 ('は', [('はな','flower'),('さかな','fish'),('とけい','clock'),('りんご','apple'),('くつ','shoes'),('まくら','pillow')]),
 ('ほ', [('ほし','star'),('えんぴつ','pencil'),('かさ','umbrella'),('ねこ','cat'),('ふね','boat'),('まくら','pillow')]),
]

def txt(c,x,y,s,size=10,color=INK,align='left'):
    c.setFillColor(color); c.setFont(FONT,size)
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)
def line(c,x1,y1,x2,y2,w=1.5):
    c.setStrokeColor(INK); c.setLineWidth(w); c.setLineCap(1); c.setLineJoin(1); c.line(x1,y1,x2,y2)
def path(c,pts,close=False,w=1.7):
    c.setStrokeColor(INK); c.setLineWidth(w); c.setLineCap(1); c.setLineJoin(1)
    p=c.beginPath(); p.moveTo(*pts[0])
    for xy in pts[1:]: p.lineTo(*xy)
    if close: p.close()
    c.drawPath(p,stroke=1,fill=0)
def ellipse(c,x,y,rx,ry=None,w=1.6):
    if ry is None: ry=rx
    c.setStrokeColor(INK); c.setLineWidth(w); c.ellipse(x-rx,y-ry,x+rx,y+ry,stroke=1,fill=0)
def circle(c,x,y,r,w=1.5): ellipse(c,x,y,r,r,w)
def draw_icon(c,kind,cx,cy,s=42):
    if kind=='pillow':
        image=ImageReader(str(ROOT/'assets/illustrations/pillow-v2.png')); iw,ih=image.getSize();
        factor=min(58/iw,48/ih); c.drawImage(image,cx-iw*factor/2,cy-ih*factor/2,iw*factor,ih*factor,mask='auto'); return
    c.saveState(); c.translate(cx,cy); c.scale(s/42,s/42)
    # Original, monochrome vector drawings authored for this worksheet.
    if kind=='rain':
        path(c,[(-14,7),(-11,12),(-5,14),(0,13),(6,15),(12,12),(15,8),(12,3),(6,2),(-7,2),(-13,4)],True)
        for x in [-9,0,9]: path(c,[(x+2,-2),(x,-5),(x-2,-10)])
    elif kind in ('dog','bear','cat','rabbit','cow'):
        circle(c,0,1,13)
        if kind=='dog': ellipse(c,-12,5,5,8); ellipse(c,12,5,5,8); ellipse(c,0,-4,7,5); circle(c,0,-2,1.2)
        elif kind=='bear': circle(c,-9,12,4); circle(c,9,12,4); ellipse(c,0,-5,7,5); circle(c,0,-2,1.2)
        elif kind=='cat': path(c,[(-12,8),(-13,17),(-4,12)]); path(c,[(12,8),(13,17),(4,12)]); path(c,[(-5,-2),(-2,-3),(0,-2),(2,-3),(5,-2)])
        elif kind=='rabbit': ellipse(c,-6,18,3,10); ellipse(c,6,18,3,10); ellipse(c,0,-5,7,5)
        else: ellipse(c,-8,14,5,4); ellipse(c,8,14,5,4); path(c,[(-12,8),(-16,14),(-11,13)]); path(c,[(12,8),(16,14),(11,13)])
        circle(c,-5,3,1); circle(c,5,3,1); path(c,[(-3,-7),(0,-9),(3,-7)])
    elif kind=='strawberry':
        path(c,[(-13,9),(-8,13),(-3,11),(0,15),(4,11),(10,13),(13,8),(10,-3),(5,-13),(0,-16),(-6,-12),(-11,-3)],True)
        path(c,[(-11,10),(-5,16),(0,11),(5,16),(11,10)])
        for x,y in [(-7,3),(2,4),(8,2),(-4,-4),(4,-6),(0,-11)]: line(c,x,y,x+1,y-2,1)
    elif kind=='shoes':
        path(c,[(-16,-3),(-12,1),(-8,12),(-3,12),(-1,0),(5,-4),(13,-5),(16,-10),(12,-13),(-12,-12),(-16,-9)],True)
        line(c,-11,-5,7,-6); line(c,-8,-1,1,-1)
    elif kind=='apple':
        path(c,[(0,11),(-5,14),(-12,8),(-14,0),(-11,-10),(-5,-15),(0,-12),(6,-15),(12,-10),(14,0),(11,9),(5,14),(0,11)],True)
        line(c,0,11,1,17); path(c,[(1,15),(5,19),(11,17),(7,13)])
    elif kind=='star':
        pts=[]
        for i in range(10):
            a=math.pi/2+i*math.pi/5; r=17 if i%2==0 else 7
            pts.append((math.cos(a)*r,math.sin(a)*r))
        path(c,pts,True)
    elif kind=='pencil':
        c.saveState(); c.rotate(42); path(c,[(-4,-16),(4,-16),(4,14),(-4,14)],True); path(c,[(-4,14),(0,21),(4,14)],True); line(c,-4,9,4,9); c.restoreState()
    elif kind=='turtle':
        ellipse(c,0,1,14,9); path(c,[(-12,2),(-5,9),(3,9),(12,2)],False); circle(c,16,1,4); [circle(c,x,-10,3) for x in [-8,8]]; path(c,[(-15,-2),(-19,-6),(-14,-5)])
    elif kind=='fish':
        path(c,[(-14,0),(-8,8),(2,10),(12,5),(14,0),(12,-5),(2,-10),(-8,-8)],True); path(c,[(12,0),(19,8),(19,-8)],True); circle(c,7,3,1); path(c,[(-2,0),(3,4),(3,-4),(-2,0)])
    elif kind=='riceball':
        path(c,[(-15,-10),(-12,2),(0,17),(12,2),(15,-10)],True); path(c,[(-10,-4),(-8,2),(0,11),(8,2),(10,-4)],True); [circle(c,x,y,1) for x,y in [(-5,2),(0,5),(5,2)]]
    elif kind=='boat':
        path(c,[(-17,-4),(17,-4),(10,-14),(-9,-14)],True); path(c,[(-2,-3),(-2,15),(12,2),(12,-2)],True); line(c,-6,0,-6,12)
    elif kind=='umbrella':
        path(c,[(-17,2),(-12,10),(-6,14),(0,16),(6,14),(12,10),(17,2)],True); path(c,[(-17,2),(-11,0),(-6,2),(0,0),(6,2),(11,0),(17,2)]); line(c,0,2,0,-11); path(c,[(0,-11),(2,-16),(7,-16),(9,-12)])
    elif kind=='octopus':
        ellipse(c,0,6,11,10); circle(c,-4,8,1); circle(c,4,8,1); path(c,[(-9,0),(-13,-4),(-13,-10)]); path(c,[(-4,-2),(-5,-8),(-4,-13)]); path(c,[(3,-2),(5,-8),(4,-13)]); path(c,[(9,0),(14,-4),(14,-10)])
    elif kind=='pillow':
        path(c,[(-15,-10),(-11,13),(11,13),(15,-10),(0,-14)],True); path(c,[(-10,-7),(-8,8),(8,8),(10,-7)])
    elif kind=='clock':
        circle(c,0,0,16,2); line(c,0,0,0,10,2); line(c,0,0,8,-4,2)
        for a in range(0,360,30):
            r=12; x=math.sin(math.radians(a))*r; y=math.cos(math.radians(a))*r; circle(c,x,y,.7,1)
    elif kind=='airplane':
        path(c,[(-18,-3),(-4,-3),(1,-14),(5,-14),(5,-3),(16,0),(18,3),(5,2),(5,10),(10,14),(9,16),(0,12),(-4,3),(-18,2)],True)
    elif kind=='flower':
        for a in range(0,360,72): circle(c,math.cos(math.radians(a))*7,math.sin(math.radians(a))*7,5)
        circle(c,0,0,3); line(c,0,-12,0,-20); path(c,[(0,-16),(6,-12),(10,-15),(5,-19),(0,-18)])
    c.restoreState()

def page(c,n,sound,items):
    L,R=42,W-42
    c.setFillColor(HexColor('#ffffff')); c.rect(0,0,W,H,fill=1,stroke=0)
    txt(c,L,H-31,'まなびのたね',8,MID); txt(c,R,H-31,'こくご・ひらがな',8,MID,'right')
    c.setStrokeColor(LIGHT); c.setLineWidth(.7); c.line(L,H-40,R,H-40)
    txt(c,W/2,H-71,'はじめの音でことばさがし',18,INK,'center')
    txt(c,L,H-101,'対象年齢：年中〜年長',8,MID); txt(c,W/2,H-101,'用紙：A4縦',8,MID,'center'); txt(c,R,H-101,'道具：えんぴつ',8,MID,'right')
    txt(c,L,H-120,'難易度：やさしい〜ふつう',8,MID); txt(c,R,H-120,'所要時間：約15分',8,MID,'right')
    txt(c,L,H-146,'なまえ：',9,MID); c.setStrokeColor(MID); c.setLineWidth(.65); c.line(L+48,H-149,R,H-149)
    txt(c,W/2,H-174,DESC,8,MID,'center')
    c.setStrokeColor(LIGHT); c.setLineWidth(.6); c.roundRect(L,H-220,R-L,32,7,stroke=1,fill=0)
    txt(c,W/2,H-208,f'「{sound}」から はじまる ものに ○を つけよう。',11,INK,'center')
    c.setStrokeColor(LIGHT); c.setLineWidth(1.1); c.roundRect(W/2-34,H-286,68,54,10,stroke=1,fill=0)
    txt(c,W/2,H-269,sound,31,INK,'center'); txt(c,W/2,H-303,'はじめの おと',7.5,MID,'center')
    cols=3; rows=math.ceil(len(items)/cols); xcenters=[W*.20,W*.50,W*.80]
    rowys=[H-405-r*142 for r in range(rows)]
    for i,(label,kind) in enumerate(items):
        row,col=divmod(i,cols); x=xcenters[col]; y=rowys[row]
        # spacious light card; drawing, unambiguous hiragana label, and mark area
        c.setStrokeColor(LIGHT); c.setLineWidth(.65); c.roundRect(x-67,y-55,134,120,8,stroke=1,fill=0)
        draw_icon(c,kind,x,y+27,42)
        txt(c,x,y-5,label,12,INK,'center')
        c.setStrokeColor(MID); c.setLineWidth(1.1); c.circle(x,y-34,10,stroke=1,fill=0)
    c.setStrokeColor(LIGHT); c.line(L,94,R,94)
    txt(c,L,77,'大人の方へ：絵の名前を声に出して、最初の音を一緒に確かめてもよいでしょう。',7.5,MID)
    txt(c,L,56,RIGHTS,7.3,MID)
    txt(c,R,35,f'{n} / 10',8,MID,'right')
    c.showPage()

def build():
    c=canvas.Canvas(str(OUT),pagesize=A4,pageCompression=1)
    c.setTitle('はじめの音でことばさがし'); c.setAuthor('まなびのたね'); c.setSubject('年中〜年長・国語・A4縦・10ページ・約15分・えんぴつ')
    for n,(sound,items) in enumerate(PAGES,1): page(c,n,sound,items)
    c.save()
    pdf=fitz.open(OUT); previews=ROOT/'assets/previews'
    for n,p in enumerate(pdf,1): p.get_pixmap(matrix=fitz.Matrix(150/72,150/72),alpha=False).save(previews/f'first-sound-word-search-page-{n}.png')
    return OUT
if __name__=='__main__': print(build())

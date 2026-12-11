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
ART_DIR = ROOT / 'assets/illustrations'
ART = {kind: ART_DIR / f'{file}.png' for kind,file in {
 'rain':'candy','dog':'dog','cow':'cow','strawberry':'strawberry','cat':'cat','umbrella':'umbrella','rabbit':'rabbit','shoes':'shoes','apple':'apple','star':'star','pencil':'pencil','turtle':'turtle','bear':'bear','fish':'fish','riceball':'riceball','boat':'boat','octopus':'octopus','pillow':'pillow-v2','clock':'clock','airplane':'airplane','flower':'spring-flower'
}.items()}
def draw_icon(c,kind,cx,cy,s=42):
    if kind not in ART or not ART[kind].exists(): raise FileNotFoundError(f'Missing illustration for {kind}: {ART.get(kind)}')
    image=ImageReader(str(ART[kind])); iw,ih=image.getSize()
    factor=min(62/iw,52/ih); w,h=iw*factor,ih*factor
    c.drawImage(image,cx-w/2,cy-h/2,w,h,mask='auto')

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

from pathlib import Path
import random

import fitz
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / 'assets/pdfs'
PRE = ROOT / 'assets/previews'
ART = ROOT / 'assets/illustrations'
W, H = A4
FONT = 'HeiseiKakuGo-W5'
pdfmetrics.registerFont(UnicodeCIDFont(FONT))
INK, MID, LIGHT, PALE = '#263b33', '#52645b', '#bdc9c1', '#f1f5f2'

def label(c,x,y,s,size=9,color=INK,align='left'):
    c.setFillColor(color); c.setFont(FONT,size)
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,s)

def header(c,title,meta):
    label(c,42,H-31,'まなびのたね　｜　おうちプリント',8,MID)
    c.setStrokeColor(LIGHT); c.setLineWidth(.7); c.line(42,H-41,W-42,H-41)
    label(c,42,H-78,title,20,INK)
    label(c,42,H-101,meta,8,MID)

def footer(c,page='1 / 1'):
    c.setStrokeColor(LIGHT); c.setLineWidth(.7); c.line(42,56,W-42,56)
    label(c,42,39,'大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。',7.2,MID)
    label(c,W-42,39,page,7.5,MID,'right')

def save_pdf(name,draw):
    path=PDF/f'{name}.pdf'; c=canvas.Canvas(str(path),pagesize=A4,pageCompression=1)
    c.setTitle(name); c.setAuthor('まなびのたね'); draw(c); c.save()
    doc=fitz.open(path)
    for i,p in enumerate(doc,1): p.get_pixmap(matrix=fitz.Matrix(150/72,150/72),alpha=False).save(PRE/f'{name}-page-{i}.png')

def build_winter(c):
    header(c,'ゆきの日 いくつある？','対象：年中〜小1　　用紙：A4縦　　道具：えんぴつ　　難易度：やさしい　　約7分')
    c.setFillColor(HexColor(PALE)); c.roundRect(42,H-208,W-84,30,7,stroke=0,fill=1)
    label(c,W/2,H-197,'雪だるまを一つずつ数えて、数を□に書こう。',10,INK,'center')
    label(c,54,H-232,'れい：　4',8,MID)
    c.setStrokeColor(HexColor(LIGHT)); c.roundRect(47,300,W-94,280,12,stroke=1,fill=0)
    label(c,60,558,'1　いくつあるかな？',10,INK)
    image=ImageReader(str(ART/'snowman-v2.png'))
    xs=[100,232,364,496]
    for x in xs: c.drawImage(image,x-38,370,76,142,preserveAspectRatio=True,anchor='c',mask='auto')
    label(c,455,490,'こたえ：',11,INK); c.rect(515,477,30,24,stroke=1,fill=0)
    label(c,42,73,'答え：4（雪だるま4体）',8,MID)
    footer(c)

def build_shape(c):
    header(c,'かたちの おうちをつくろう','対象：年少〜年長　　用紙：A4縦　　道具：えんぴつ　　難易度：やさしい　　約8分')
    c.setFillColor(HexColor(PALE)); c.roundRect(42,H-208,W-84,30,7,stroke=0,fill=1)
    label(c,W/2,H-197,'丸・三角・四角を使って、おうちの絵を完成させよう。',9.5,INK,'center')
    label(c,48,H-238,'見本：3つの形を組み合わせると、おうちになるよ。',9,MID)
    # clear three-part sample (triangle roof, square body, round window)
    c.setStrokeColor(HexColor(INK)); c.setLineWidth(2)
    c.line(185,515,255,595); c.line(255,595,325,515); c.line(185,515,325,515)
    c.rect(197,426,116,89,stroke=1,fill=0); c.circle(255,473,14,stroke=1,fill=0)
    c.setStrokeColor(HexColor(LIGHT)); c.line(42,392,W-42,392)
    label(c,48,365,'やってみよう：三角を屋根に、四角を家の体に、丸を窓にして描こう。',9,INK)
    c.setStrokeColor(HexColor(LIGHT)); c.roundRect(54,104,W-108,235,12,stroke=1,fill=0)
    # faint baseline only; child draws the whole house independently
    c.setDash(2,3); c.setStrokeColor(HexColor(LIGHT)); c.line(95,139,W-95,139); c.setDash()
    label(c,48,83,'丸・三角・四角を一つずつ使って、おうちを描いてみよう。',8,MID)
    footer(c)

def build_number_path(c):
    header(c,'すうじの道をすすもう','対象：年長〜小1　　用紙：A4縦　　道具：えんぴつ　　難易度：ふつう　　約8分')
    c.setFillColor(HexColor(PALE)); c.roundRect(42,H-208,W-84,30,7,stroke=0,fill=1)
    label(c,W/2,H-197,'1から6まで、数字を順番に線でつなごう。',10,INK,'center')
    pts=[(88,450),(190,505),(290,440),(394,510),(500,445),(445,345)]
    c.setStrokeColor(HexColor('#c7d3cc')); c.setLineWidth(2.2)
    for a,b in zip(pts,pts[1:]): c.line(a[0],a[1],b[0],b[1])
    for i,(x,y) in enumerate(pts,1):
        c.setFillColor(HexColor('#f1f5f2')); c.setStrokeColor(HexColor(INK)); c.setLineWidth(1.5); c.circle(x,y,20,stroke=1,fill=1)
        c.setFillColor(HexColor(INK)); c.setFont('Helvetica-Bold',14); c.drawCentredString(x,y-5,str(i))
    label(c,42,190,'大人の方へ：数字を声に出しながら順番を確かめましょう。',8,MID)
    footer(c)

def build_leaf_maze(c):
    random.seed(4102); cols,rows=10,6
    walls={(x,y):{'N':1,'E':1,'S':1,'W':1} for y in range(rows) for x in range(cols)}
    seen={(0,0)}; stack=[(0,0)]; dirs=[(0,-1,'N','S'),(1,0,'E','W'),(0,1,'S','N'),(-1,0,'W','E')]
    while stack:
        x,y=stack[-1]; opts=[(x+dx,y+dy,a,b) for dx,dy,a,b in dirs if 0<=x+dx<cols and 0<=y+dy<rows and (x+dx,y+dy) not in seen]
        if not opts: stack.pop(); continue
        nx,ny,a,b=random.choice(opts); walls[x,y][a]=0; walls[nx,ny][b]=0; seen.add((nx,ny)); stack.append((nx,ny))
    walls[0,0]['W']=0; walls[cols-1,rows-1]['E']=0
    header(c,'はっぱの小道めいろ','対象：年中〜小1　　用紙：A4縦　　道具：えんぴつ　　難易度：ふつう　　約10分')
    c.setFillColor(HexColor(PALE)); c.roundRect(42,H-208,W-84,30,7,stroke=0,fill=1)
    label(c,W/2,H-197,'葉のある道をたどって、スタートからゴールへ行こう。',9.5,INK,'center')
    label(c,48,H-238,'行き止まりもあるよ。道が分かれるところを見つけよう。',8,MID)
    cell=41; left=(W-cols*cell)/2; bottom=258; top=bottom+rows*cell
    c.setStrokeColor(HexColor(INK)); c.setLineWidth(1.4)
    for (x,y),s in walls.items():
        x0=left+x*cell; x1=x0+cell; y1=top-y*cell; y0=y1-cell
        if s['N']: c.line(x0,y1,x1,y1)
        if s['E']: c.line(x1,y0,x1,y1)
        if s['S']: c.line(x0,y0,x1,y0)
        if s['W']: c.line(x0,y0,x0,y1)
    label(c,left-3,top-8,'スタート',8,INK,'right'); label(c,left+cols*cell+4,bottom+5,'ゴール',8,INK)
    # small paired leaves decorate the outer edge without entering the route
    c.setStrokeColor(HexColor('#8aa193')); c.setLineWidth(1)
    for x in (105,160,215,270,325,380,435,490):
        c.ellipse(x,top+15,x+13,top+22,stroke=1,fill=0); c.ellipse(x+11,top+22,x+24,top+29,stroke=1,fill=0)
    label(c,42,201,'道を指でたどってから、えんぴつで進みましょう。',8,MID)
    footer(c)

def build_picnic(c):
    source=Image.open(ART/'picnic-scene.png').convert('1')
    w,h=source.size
    variant=source.copy(); d=ImageDraw.Draw(variant)
    # Exactly five additions on the copied base drawing: one each at sun, apple, thermos, sandwich, cup.
    sx,sy=w/1536,h/1024
    q=lambda x,y: (round(x*sx),round(y*sy))
    d.line((q(947,56),q(962,38)),fill=0,width=max(3,round(9*sx))) # extra sun ray
    d.ellipse((*q(237,683),*q(302,717)),outline=0,width=max(3,round(8*sx))) # second apple leaf
    d.line((q(1050,593),q(1206,593)),fill=0,width=max(3,round(9*sx))) # thermos band
    d.line((q(448,854),q(622,793)),fill=0,width=max(3,round(9*sx))) # sandwich cut
    d.line((q(1249,729),q(1237,677)),fill=0,width=max(3,round(9*sx))) # straw in cup
    a=ART/'picnic-base.png'; b=ART/'picnic-five-changes.png'; source.save(a); variant.save(b)
    header(c,'ピクニックのまちがいさがし','対象：年長〜小2　　用紙：A4縦　　道具：えんぴつ　　難易度：ふつう　　約10分')
    label(c,42,H-137,'上下の絵をくらべて、ちがうところを5つ丸でかこもう。',10,INK)
    label(c,42,H-158,'れい：片方だけにあるものを探そう。',8,MID)
    x0,x1=42,309; boxw=244; boxh=163; y=431
    for x,name,caption in ((x0,a,'え A'),(x1,b,'え B')):
        c.setStrokeColor(HexColor(INK)); c.roundRect(x,y,boxw,boxh,10,stroke=1,fill=0)
        label(c,x+12,y+boxh-18,caption,8,MID)
        c.drawImage(str(name),x+8,y+8,boxw-16,boxh-30,preserveAspectRatio=True,anchor='c')
    label(c,42,397,'ちがいを見つけたら、絵の中を丸でかこもう。',8,INK)
    c.setStrokeColor(HexColor(LIGHT)); c.roundRect(42,171,W-84,190,10,stroke=1,fill=0)
    label(c,56,338,'おとなの方へ：答え（ちがいは5つ）',9,INK)
    for i,s in enumerate(['1. 太陽の光の線が1本多い','2. りんごの葉が1枚多い','3. 水筒に横線が1本多い','4. 左のサンドイッチに切れ目がある','5. 右のコップにストローがある']):
        label(c,60,313-i*25,s,8,MID)
    footer(c)

save_pdf('winter-count',build_winter)
save_pdf('shape-match',build_shape)
save_pdf('number-path',build_number_path)
save_pdf('leaf-maze',build_leaf_maze)
save_pdf('spot-picnic',build_picnic)

from pathlib import Path
import fitz
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas
ROOT=Path(__file__).resolve().parents[1]; PDF=ROOT/'assets/pdfs/vehicle-cards.pdf'; PRE=ROOT/'assets/previews'
W,H=A4; FONT='HeiseiKakuGo-W5'; pdfmetrics.registerFont(UnicodeCIDFont(FONT))
INK=HexColor('#263b33'); MID=HexColor('#52645b'); LIGHT=HexColor('#bdc9c1'); PALE=HexColor('#f1f5f2')
def txt(c,x,y,s,size=9,color=INK): c.setFillColor(color);c.setFont(FONT,size);c.drawString(x,y,s)
def build():
 c=canvas.Canvas(str(PDF),pagesize=A4,pageCompression=1);c.setTitle('のりもの おなまえカード');c.setAuthor('まなびのたね')
 txt(c,42,H-31,'まなびのたね　｜　おうちプリント',8,MID);c.setStrokeColor(LIGHT);c.setLineWidth(.7);c.line(42,H-41,W-42,H-41)
 txt(c,42,H-78,'のりもの おなまえカード',21,INK);txt(c,42,H-101,'対象：年少〜小1　　用紙：A4縦　　道具：えんぴつ（はさみは任意）　　約10分',8,MID)
 c.setFillColor(PALE);c.roundRect(42,H-159,W-84,36,7,stroke=0,fill=1);txt(c,52,H-139,'絵を見て名前を言おう。どんな仕事をする乗りものか話そう。',9)
 txt(c,42,H-180,'れい：消防車は火を消す車',8,MID)
 entries=[('しょうぼうしゃ','fire-engine'),('バス','bus'),('じょせつしゃ','snowplow')]
 for i,(name,art) in enumerate(entries):
  y=H-345-i*138
  c.setStrokeColor(INK);c.setLineWidth(.8);c.roundRect(42,y,W-84,112,10,stroke=1,fill=0)
  img=ImageReader(str(ROOT/'assets/illustrations'/f'{art}.png'));iw,ih=img.getSize();bw,bh=(112,88) if art=='snowplow' else (92,66);s=min(bw/iw,bh/ih);ww,hh=iw*s,ih*s
  c.drawImage(img,58+(bw-ww)/2,y+(112-hh)/2,ww,hh,mask='auto')
  txt(c,181,y+62,name,13,INK);c.setStrokeColor(LIGHT);c.line(290,y+55,W-58,y+55)
 c.setStrokeColor(LIGHT);c.line(42,56,W-42,56);txt(c,42,39,'大人の方へ：切らずに指さしカードとしても使えます。再配布・転載・販売は禁止です。',7.2,MID);c.drawRightString(W-42,39,'1 / 1');c.save()
 d=fitz.open(PDF);d[0].get_pixmap(matrix=fitz.Matrix(150/72,150/72),alpha=False).save(PRE/'vehicle-cards-page-1.png')
if __name__=='__main__': build()

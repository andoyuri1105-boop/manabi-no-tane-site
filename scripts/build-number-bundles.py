from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "assets/pdfs/number-bundles-10.pdf"
W, H = A4
INK = HexColor("#222222")
MID = HexColor("#555555")
LIGHT = HexColor("#b7b7b7")
PALE = HexColor("#f4f4f4")
pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
FONT = "HeiseiKakuGo-W5"

# Each item stores one prompt, the ten-frame quantity, and its unique answer.
PAGES = [
    {"title":"あといくつで 10？", "lead":"りんごを 10こに しよう。あいている ますの かずを かこう。", "items":[("りんご",4,6)]},
    {"title":"10この でんしゃ", "lead":"でんしゃを 10りょうに しよう。あと なんりょう？", "items":[("でんしゃ",7,3)]},
    {"title":"10になる くみあわせ", "lead":"10に なるように、□に かずを かこう。", "items":[("1 + □ = 10",1,9),("3 + □ = 10",3,7),("5 + □ = 10",5,5)]},
    {"title":"あといくつかな？", "lead":"10この ますを みて、□に かずを かこう。", "items":[("2 + □ = 10",2,8),("4 + □ = 10",4,6),("6 + □ = 10",6,4),("8 + □ = 10",8,2)]},
    {"title":"10を ふたつに わけよう", "lead":"10こから、のこりの かずを みつけよう。", "items":[("10 - 1 = □",1,9),("10 - 3 = □",3,7),("10 - 5 = □",5,5)]},
    {"title":"クッキーは あとなんこ？", "lead":"クッキーは ぜんぶで 10こ。□に かずを かこう。", "items":[("8こ あるよ",8,2),("6こ あるよ",6,4),("9こ あるよ",9,1)]},
    {"title":"おさらに わけよう", "lead":"りんごは ぜんぶで 10こ。右のおさらには なんこ？", "items":[("左のおさら 2こ",2,8),("左のおさら 4こ",4,6),("左のおさら 7こ",7,3)]},
    {"title":"10の なかまを さがそう", "lead":"10になる くみあわせを みつけて、□に かこう。", "items":[("0 + □ = 10",0,10),("□ + 7 = 10",7,3),("□ + 4 = 10",4,6),("□ + 9 = 10",9,1),("□ + 2 = 10",2,8)]},
    {"title":"おはなを 10こに", "lead":"おはなは ぜんぶで 10こ。たりない かずを かこう。", "items":[("3こ さいたよ",3,7),("5こ さいたよ",5,5),("8こ さいたよ",8,2)]},
    {"title":"10の まとまり まとめ", "lead":"10になる かずを かこう。さいごまで できるかな？", "items":[("1 + □ = 10",1,9),("□ + 6 = 10",6,4),("10 - 7 = □",7,3),("9 + □ = 10",9,1),("10 + □ = 10",10,0)]},
]

def txt(c,x,y,s,size=12,color=INK,align="left"):
    c.setFillColor(color); c.setFont(FONT,size)
    if align=="center": c.drawCentredString(x,y,s)
    elif align=="right": c.drawRightString(x,y,s)
    else: c.drawString(x,y,s)

def apple(c,cx,cy,r=7):
    c.saveState(); c.setStrokeColor(MID); c.setFillColor(white); c.setLineWidth(1)
    p=c.beginPath(); p.moveTo(cx,cy-r*.8); p.curveTo(cx-r*1.3,cy-r*.2,cx-r,cy+r,cx,cy+r*.65); p.curveTo(cx+r,cy+r,cx+r*1.3,cy-r*.2,cx,cy-r*.8)
    c.drawPath(p,stroke=1,fill=1); c.line(cx,cy+r*.6,cx+2,cy+r*1.15); c.ellipse(cx+1,cy+r*.95,cx+5,cy+r*1.25,stroke=1,fill=0); c.restoreState()

def draw_frame(c,x,y,filled,cell=39,apples=False):
    for i in range(10):
        xx=x+(i%5)*cell; yy=y-(i//5)*cell
        c.setStrokeColor(MID); c.setLineWidth(.9); c.setFillColor(white)
        c.roundRect(xx,yy,cell-3,cell-3,3,stroke=1,fill=0)
        if i<filled:
            if apples: apple(c,xx+(cell-3)/2,yy+(cell-3)/2,6)
            else:
                c.setFillColor(HexColor("#333333")); c.circle(xx+(cell-3)/2,yy+(cell-3)/2,5.4,stroke=0,fill=1)

def header(c,page):
    L,R=42,W-42
    txt(c,L,H-31,"まなびのたね",8,MID); txt(c,R,H-31,"算数・10のまとまり",8,MID,"right")
    c.setStrokeColor(LIGHT); c.setLineWidth(.65); c.line(L,H-40,R,H-40)
    txt(c,L,H-61,"対象：年長〜小学校1年生",8,MID)
    txt(c,W/2,H-61,"A4縦",8,MID,"center")
    txt(c,R,H-61,"道具：えんぴつ",8,MID,"right")
    txt(c,L,H-76,"カテゴリ：数字",8,MID)
    txt(c,W/2,H-76,"難易度：やさしい〜ふつう",8,MID,"center")
    txt(c,R,H-76,"目安：約20分",8,MID,"right")
    txt(c,L,H-101,"なまえ：",9,INK); c.setStrokeColor(MID); c.line(L+43,H-103,R,H-103)
    return L,R

def footer(c,page):
    L,R=42,W-42
    c.setStrokeColor(LIGHT); c.setLineWidth(.65); c.line(L,62,R,62)
    txt(c,L,47,"保護者の方へ：10をひとつのまとまりとして、組み合わせや分け方を考える教材です。",7.4,MID)
    txt(c,L,30,"大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。",7.2,MID)
    txt(c,R,30,f"{page} / 10",8,MID,"right")

def draw_item(c,item,index,total,top,compact=False):
    label,filled,answer=item; L,R=42,W-42; width=R-L
    height=98 if compact else 126
    y=top-height
    c.setFillColor(PALE); c.setStrokeColor(HexColor("#888888")); c.setLineWidth(.65)
    c.roundRect(L,y,width,height,9,stroke=1,fill=1)
    txt(c,L+13,top-23,f"{index}.",10,MID)
    if len(label)>12 or any(ch in label for ch in "+-=□"):
        txt(c,L+40,top-23,label,12,INK)
    else:
        txt(c,L+40,top-23,label,12,INK)
    frame_cell=23 if compact else 36
    frame_x=L+43; frame_y=top-(58 if compact else 61)
    draw_frame(c,frame_x,frame_y,filled,frame_cell,apples=("りんご" in label or "おはな" in label))
    ans_x=R-66; ans_y=y+height/2-2
    txt(c,ans_x-12,ans_y+4,"こたえ",7.5,MID,"right")
    c.setStrokeColor(INK); c.setLineWidth(1); c.roundRect(ans_x,ans_y-13,47,34,4,stroke=1,fill=0)
    return y

def build():
    c=canvas.Canvas(str(PDF),pagesize=A4,pageCompression=1)
    c.setTitle("10のまとまり"); c.setAuthor("まなびのたね"); c.setSubject("年長〜小学校1年生向け・10の合成と分解")
    for pageno,page in enumerate(PAGES,1):
        c.setFillColor(white); c.rect(0,0,W,H,fill=1,stroke=0)
        L,R=header(c,pageno)
        txt(c,W/2,H-132,"10のまとまり",19,INK,"center")
        txt(c,W/2,H-155,page["title"],14,MID,"center")
        c.setFillColor(PALE); c.setStrokeColor(LIGHT); c.roundRect(L,H-197,R-L,25,6,stroke=1,fill=1)
        txt(c,W/2,H-189,page["lead"],8.8,INK,"center")
        compact=len(page["items"])>=4
        top=H-210
        available=H-210-77
        height=available/len(page["items"])
        for i,item in enumerate(page["items"],1):
            draw_item(c,item,i,len(page["items"]),top,compact=compact)
            top-=height
        footer(c,pageno); c.showPage()
    c.save(); return PDF

if __name__=="__main__": print(build())
